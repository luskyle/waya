import sys
from pathlib import Path
from waya.common.dir import *
from waya.bind import *
from waya.common.md5 import *
from waya.common.encrypt import *
from waya.common.dictDiffer import *


class Comparer():
    def __init__(self, *args):
        super(Comparer, self).__init__(*args)
    
    
    def __parseVto(self, treeID:str):
        dir = Directory()
        vto = f'xxx/.waya{dir.slash}vts{dir.slash}{treeID}/.vto'
        dict = {}
        
        with open(vto, 'r') as f:
            for line in f.readlines():
                tmp = line.split(':')
                obj = tmp[0]
                md5 = tmp[1].replace('\n', '')
                dict[obj] = md5
        return dict


    def __calcAllMd5(self):
        result = {}
        dir = Directory()
        dirPaths = dir.WalkAllFilesFullPath('xxx')
        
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


    def Avaliable(self, treeID:str, hard:bool) -> bool:
        dir = Directory()
        if not os.path.exists(f'xxx/.waya{dir.slash}vts{dir.slash}{treeID}'):
            print('不存在指定 ID 的版本树')
            return False
        
        if os.path.exists(f'xxx/.waya{dir.slash}vts{dir.slash}{treeID}/.vto') and not hard:
            print('指定 ID 的版本树已存在一个绑定，如需强行指定到这个版本，请使用 --hard 选项')
            return False
        return True



    def Compare(self, treeID:str):
        if not os.path.exists(f'xxx/.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return 'ERROR'
        
        binder = Binder()
        if not self.Avaliable(treeID, True):
            return
        
        dictA = self.__parseVto(treeID)
        dictB = self.__calcAllMd5()
        
        # 判定 dictA、dictB 差异的依据
        #   -- A 中有 KEY 而 B 中没有 ==> 新版本中删除了这些文件
        #   -- A 中没有 KEY 而 B 中有 ==> 新版本中增加了这些文件
        #   -- A、B 中都有 KEY，但值不同 ==> 新版本中修改了这些文件
        
        d = DictDiffer(dictB, dictA)
        adds = d.added()
        dels = d.removed()
        updates = d.changed()
        
        print('----------adds-------------')
        result = ([Decrpyt(item)] for item in adds)
        for item in result:
            print(item)
        print('----------dels-------------')
        # print(dels)
        result = ([Decrpyt(item)] for item in dels)
        for item in result:
            print(item)
        print('----------updates-------------')
        result = ([Decrpyt(item)] for item in updates)
        for item in result:
            print(item)

compare=Comparer()
compare.Compare('286746d69c7942afb8f53ad41f8b0dad')