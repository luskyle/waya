import sys
from pathlib import Path
from waya.common.dir import *
from waya.bind import *
from waya.common.md5 import *
from waya.common.encrypt import *
from waya.common.dictDiffer import *
from waya.data.types import *
from waya.core.tree.tree_bind_history import *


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
                md5 = tmp[1].replace('\n', '')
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
        dirPaths = dir.WalkAllPath('.waya/objects')
        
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

    
    def __updates(self, dictNew:dict, dictPast:dict):
        result = []
        for k in dictNew.keys():
            if dictPast.keys().__contains__(k):
                if dictPast[k] != dictNew[k]:
                    result.append(k)
        return result
    

    def Compare(self, treeID:str):
        if not os.path.exists(f'.waya'):
            print('不存在 waya 项目，请在 waya 项目内执行此命令')
            return 'ERROR'
        
        binder = Binder()
        if not binder.Avaliable(treeID, True):
            return
        
        dictA = self.__parseVto(treeID)
        dictB = self.__calcAllMd5()
        
        resultA = ([Decrpyt(item)] for item in dictA.keys())
        resultB = ([Decrpyt(item)] for item in dictB.keys())
        
        # strA = ''
        # strB = ''
        # vA = (strA.join(f'{item}\n') for item in resultA)
        # vB = (strB.join(f'{item}\n') for item in resultB)
        
        # with open('dictA.txt', 'w') as f:
        #     f.writelines(vA)
        
        # with open('dictB.txt', 'w') as f:
        #     f.writelines(vB)
        
        
        # 判定 dictA、dictB 差异的依据
        #   -- A 中有 KEY 而 B 中没有 ==> 新版本中删除了这些文件
        #   -- A 中没有 KEY 而 B 中有 ==> 新版本中增加了这些文件
        #   -- A、B 中都有 KEY，但值不同 ==> 新版本中修改了这些文件
        
        d = DictDiffer(dictB, dictA)
        adds = d.added()
        dels = d.removed()
        # updates = d.changed()
        updates = self.__updates(dictB, dictA)
        
        d_adds = []
        d_dels = []
        d_updates = []
        
        print('----------adds-------------')
        result = (Decrpyt(item) for item in adds)
        for item in result:
            d_adds.append(item)
            print(item)
        print('----------dels-------------')
        # print(dels)
        result = (Decrpyt(item) for item in dels)
        for item in result:
            d_dels.append(item)
            print(item)
        print('----------updates-------------')
        result = (Decrpyt(item) for item in updates)
        for item in result:
            d_updates.append(item)
            print(item)
            
        history = TreeBindHistory(treeID)
        history.AddBindHistory(d_adds, d_dels, d_updates)