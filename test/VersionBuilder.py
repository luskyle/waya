import sys
import time
import pygtrie
from pathlib import Path
from waya.common.dir import *
from waya.common.md5 import *
from waya.data.types import *
from waya.common.compress import *
from rich.progress import Progress



import zlib
from pathlib import Path
from waya.common.aes128 import *
from rich.progress import Progress, BarColumn, SpinnerColumn, TimeRemainingColumn, TimeElapsedColumn




import sys
from pathlib import Path
from waya.common.dir import *
from waya.bind import *
from waya.common.md5 import *
from waya.common.aes128 import *


class Comparer():
    def __init__(self, *args):
        super(Comparer, self).__init__(*args)
    
    
    def __parseVto(self, treeID:str):
        dir = Directory()
        vto = f'.waya{dir.slash}vts{dir.slash}{treeID}/.vto'
        dict = {}
        
        with open(vto, 'r') as f:
            for line in f.readlines():
                tmp = line.split(':')
                obj = tmp[0]
                md5 = tmp[1]
                dict[obj] = md5
        return dict


    def __calcAllMd5(self):
        result = {}
        dir = Directory()
        dirPaths = dir.WalkAllFilesFullPath('.')
        
        for path in dirPaths:
            if str(path).__contains__('.waya'):
                continue
            else:
                if Path(path).is_dir():
                    continue
                else:
                    eName = Encrpyt(path)
                    md5 = CalcHash().GetMd5(path)
                    result[eName] = md5
        return result


    def ListAllObects(self) ->dict:
        result = {}
        dir = Directory()
        dirPaths = dir.WalkAllPath('xxx/.waya/objects')
        
        for path in dirPaths:
            folderName = path.split(dir.slash)[-1]
            files = dir.WalkAllFiles(path)
            md5List = []
            for file in files:
                if file == 'METADATA':
                    continue
                else:
                    md5List.append(str(file)[1:])
            result[folderName] = md5List
        return result



    def Compare(self, treeID:str):
        if not os.path.exists(f'.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return 'ERROR'
        
        binder = Binder()
        if not binder.BindAvaliable(treeID):
            print('不存在指定 ID 的版本树')
            return
        
        if not binder.BondBefore(treeID):
            print('无法与指定 ID 的版本树比较，由于其未建立绑定关系')
            return
        
        dictA = self.__parseVto(treeID)
        dictB = self.__calcAllMd5()
        
        # 判定 dictA、dictB 差异的依据
        #   -- A 中有 KEY 而 B 中没有 ==> 新版本中删除了这些文件
        #   -- A 中没有 KEY 而 B 中有 ==> 新版本中增加了这些文件
        #   -- A、B 中都有 KEY，但值不同 ==> 新版本中修改了这些文件
        
        adds = set(dictA) - set(dictB)
        dels = set(dictB) - set(dictA)
        commons = set(dictA) & set(dictB)
        updates = [{k: [dictA[k], dictB[k]]} for k in commons if dictA[k] != dictB[k]]
        
        # print('----------adds-------------')
        # print(adds)
        # print('----------dels-------------')
        # print(dels)
        # print('----------updates-------------')
        # print(updates)




class Compressor():
    def __init__(self, *args):
        super(Compressor, self).__init__(*args)
    
    def __compressFileTo(self, filePath:str, outFileName:str, targetPath:str = "."):
        dir = Directory()
        objects_folder = f'{targetPath}{dir.slash}.waya{dir.slash}objects'
        if not os.path.exists(objects_folder):
            dir.MakeDirectory(objects_folder)
        
        with open(filePath, 'rb') as f:
            original_data = f.read()
            compressed_data = zlib.compress(original_data, zlib.Z_BEST_COMPRESSION)
            
            target = f'{objects_folder}{dir.slash}{outFileName}'
            if not os.path.exists(target):
                dir.MakeDirectory(target)
            
            with open(f'{target}{dir.slash}{outFileName}', 'wb') as fw:
                fw.write(compressed_data)
                fw.close()
            
            with open(f'{target}{dir.slash}METADATA', 'w') as fw:
                fw.writelines([
                    f'Path={filePath}\n'
                ])
    
    def __compressFileTo2(self, fileInfor:list, outFileName:str, targetPath:str = "."):
        dir = Directory()
        objects_folder = f'{targetPath}{dir.slash}.waya{dir.slash}objects'
        if not os.path.exists(objects_folder):
            dir.MakeDirectory(objects_folder)
        
        fname = fileInfor[0]
        fpath = fileInfor[1]
        fmd5 = fileInfor[2]
        
        with open(fpath, 'rb') as f:
            original_data = f.read()
            compressed_data = zlib.compress(original_data, zlib.Z_BEST_COMPRESSION)
            
            target = f'{objects_folder}{dir.slash}{outFileName}'
            if not os.path.exists(target):
                dir.MakeDirectory(target)
            
            with open(f'{target}{dir.slash}@{fmd5}', 'wb') as fw:
                fw.write(compressed_data)
                fw.close()
            
            with open(f'{target}{dir.slash}METADATA', 'w') as fw:
                fw.writelines([
                    f'FileName={fname}\n',
                    f'Path={fpath}\n'
                ])
    
    
    def Compress(self, targetPath:str = "."):        
        if not os.path.exists(f'{targetPath}/.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return

        dir = Directory()
        dirPaths = dir.WalkAllFilesFullPath(targetPath)

        with Progress(
                "[progress.description]{task.description}",
                SpinnerColumn(finished_text="[green]✔"),
                BarColumn(),
                "[progress.percentage]{task.percentage:>3.2f}%") as progress:
            
            task1 = progress.add_task("[green]压缩中...", total=dirPaths.__len__())
            while not progress.finished:
                for path in dirPaths:
                    description = str(path).split(dir.slash)[-1]
                    
                    if str(path).__contains__('.waya'):
                        continue
                    else:
                        if Path(path).is_dir():
                            continue
                        else:
                            eName = Encrpyt(path)
                            self.__compressFileTo(path, eName, targetPath)
                            progress.update(task1, advance=0.5)


    def Compress2(self, infor:dict, targetPath:str = "."):        
        if not os.path.exists(f'{targetPath}/.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return

        dir = Directory()
        comparer = Comparer()
        # objs data format:
        #   {eName: [md5, md5, ...]}
        objs = comparer.ListAllObects()
        objsPaths = {}
        for item in objs.keys():
            path = str(item).split(dir.slash)[-1]
            objsPaths[path] = objs[item]
        
        # infor data format:
        #   vcl120.bpl - xxx\Output\Services\OST\x86\vcl120.bpl - 066589820a4a17ea2d0a0d0c070d2e90
        #   X86OST.dll - xxx\Output\Services\OST\x86\X86OST.dll - 17298fe944febdc32ce2d7a1ce0437f4
        with Progress(
                "[progress.description]{task.description}",
                SpinnerColumn(finished_text="[green]✔"),
                BarColumn(),
                "[progress.percentage]{task.percentage:>3.2f}%") as progress:
            
            task1 = progress.add_task("[green]压缩中...", total=infor.__len__())
            while not progress.finished:
                for k,v in infor.items():
                    fname = k
                    path = v[0]
                    md5 = v[1]
                    eName = v[2]

                    
                    if eName in objsPaths.keys():
                        if md5 in objsPaths[eName]:
                            progress.update(task1, advance=0.5)
                            continue

                    
                    if str(path).__contains__('.waya'):
                        continue
                    else:
                        if Path(path).is_dir():
                            continue
                        else:
                            eName = Encrpyt(path)
                            self.__compressFileTo2([fname, path, md5], eName, targetPath)
                            progress.update(task1, advance=0.5)



class Builder():
    def __init__(self, *args):
        super(Builder, self).__init__(*args)

    def __get_file_infor(self, filePath:str)->FileNodeType:
        result = FileNodeType()
        result.Name = filePath.split(Directory().slash)[-1]
        result.Md5 = CalcHash().GetMd5(filePath)
        
        mtime = os.path.getmtime(filePath)
        mtime_format = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(mtime))

        result.ModifyTime = mtime_format
        result.SizeBytes = os.path.getsize(filePath)
        if result.SizeBytes < 1024:
            result.Size = f'{result.SizeBytes} bytes'
        elif result.SizeBytes >= 1024:
            result.Size = f'{result.SizeBytes/1024} Kb'
        
        result.Type = os.path.splitext(filePath)[1]
        result.Path = filePath
        result.EncryptPath = Encrpyt(filePath)
        return result


    def Build(self, targetPath:str = ".") -> object:
        if not os.path.exists(f'{targetPath}/.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return
        
        dir = Directory()
        tree = pygtrie.StringTrie(separator=dir.slash)
        
        dirPaths = dir.WalkAllFilesFullPath(targetPath)
        
        with Progress() as progress:
            task1 = progress.add_task("[green]搜集元数据...", total=1000)
            while not progress.finished:
                for path in dirPaths:
                    # tmp = path.split(dir.slash)[1:]
                    progress.update(task1, advance=0.5)
                    
                    if str(path).__contains__('.waya'):
                        continue
                    else:
                        if Path(path).is_dir():
                            tree[path] = ''
                        else:
                            tree[path] = self.__get_file_infor(path)
                
        infor = {}
        for item in tree.values():
            infor[item.Name] = [item.Path, item.Md5, item.EncryptPath]
            # infor.update(item.Name, [item.Size, item.Md5])
        
        for k,v in infor.items():
            print(f'{k} - {v[0]} - {v[1]}')
        
        compressor = Compressor()
        compressor.Compress2(infor, 'xxx')
        
        return tree
    
builder = Builder()
result = builder.Build('xxx')

# print(result.keys())
# for item in result.values():
#     print(f'{item.Name} - {item.Size} - {item.MD5}')