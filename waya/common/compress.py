from pathlib import Path
from waya.common.dir import *
from waya.common.encrypt import *
from rich.progress import Progress, BarColumn, SpinnerColumn, TimeRemainingColumn, TimeElapsedColumn
from waya.core.tree.compare import *
import zstd

class Compressor():
    def __init__(self, *args):
        super(Compressor, self).__init__(*args)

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
            # compressed_data = zlib.compress(original_data, zlib.Z_BEST_COMPRESSION)
            # compressed_data = lz4.frame.compress(original_data, lz4.frame.COMPRESSIONLEVEL_MAX)
            compressed_data = zstd.compress(original_data, 10, 10)
            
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
        
        # print(objsPaths)
        # print(infor.items())
        
        # infor items data format:
        #   (eName, [path, md5, fName])
        with Progress(
                "[progress.description]{task.description}",
                SpinnerColumn(finished_text="[green]✔"),
                BarColumn(),
                "[progress.percentage]{task.percentage:>3.2f}%") as progress:
            
            task1 = progress.add_task("[green]压缩中...", total=infor.__len__())
            while not progress.finished:
                for k,v in infor.items():
                    # infor[item.EncryptPath] = [item.Path, item.Md5, item.Name]
                    eName = k
                    path = v[0]
                    md5 = v[1]
                    fName = v[2]
                    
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
                            self.__compressFileTo2([fName, path, md5], eName, targetPath)
                            progress.update(task1, advance=0.5)
