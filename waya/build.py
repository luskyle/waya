import sys
import time
import pygtrie
from pathlib import Path
from waya.common.dir import *
from waya.common.md5 import *
from waya.common.encrypt import *
from waya.data.types import *
from waya.common.compress import *
from rich.progress import Progress
from waya.core.tree.compare import *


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


    def Build(self) -> object:
        if not os.path.exists(f'.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return 'ERROR'
        
        dir = Directory()
        tree = pygtrie.StringTrie(separator=dir.slash)
        
        dirPaths = dir.WalkAllFilesFullPath('.')
        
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
                            continue
                        else:
                            tree[path] = self.__get_file_infor(path)
        
        infor = {}
        for item in tree.values():
            infor[item.EncryptPath] = [item.Path, item.Md5, item.Name]
        
        # for k,v in infor.items():
        #     print(f'{k} - {v[0]} - {v[1]}')
        
        compressor = Compressor()
        compressor.Compress2(infor)
        
        return infor