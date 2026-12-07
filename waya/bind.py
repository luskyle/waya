import os
from .common.dir import *
from pathlib import Path

class Binder():
    def __init__(self, *args):
        super(Binder, self).__init__(*args)
    

    def __createMappingFile(self, infor:list, treeID:str):
        dir = Directory()
        treeID_folder = f'.waya{dir.slash}vts{dir.slash}{treeID}'
        
        with open(f'{treeID_folder}{dir.slash}.vto', 'w') as fw:
            fw.writelines(infor)
    
    
    def Avaliable(self, treeID:str, hard:bool) -> bool:
        dir = Directory()
        if not os.path.exists(f'.waya{dir.slash}vts{dir.slash}{treeID}'):
            print('不存在指定 ID 的版本树')
            return False
        
        if os.path.exists(f'.waya{dir.slash}vts{dir.slash}{treeID}/.vto') and not hard:
            print('指定 ID 的版本树已存在一个绑定，如需强行指定到这个版本，请使用 --hard 选项')
            return False
        return True
    
    
    def Bind(self, infor:dict, treeID:str, hard:bool):
        dir = Directory()
        # infor data format:
        #   {ENCRYPTPATH: [PATH, MD5, FILENAME]}
        #   不需要对数据正确性验证，由于传入的即为合理的数据
        
        vto = []
        for k,v in infor.items():
            eName = k
            path = v[0]
            md5 = v[1]
            fName = v[2]
            vto.append(f'{eName}:{md5}\n')
        
        self.__createMappingFile(vto, treeID)