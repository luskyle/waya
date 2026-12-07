import sys
from waya.common.dir import *

class WayaInitor():
    def __init__(self, *args):
        super(WayaInitor, self).__init__(*args)
    
    def __make_folder(self, pname:str):
        if os.path.exists(pname):
            print(f'{pname} 名称不可用，名称已存在')
            return
        
        dir = Directory()
        dir.MakeDirectory(f'{pname}/.waya')
        dir.MakeDirectory(f'{pname}/.waya/objects')
        dir.MakeDirectory(f'{pname}/.waya/pms')
        dir.MakeDirectory(f'{pname}/.waya/vts')
    
    def Init(self, pname:str):
        self.__make_folder(pname)