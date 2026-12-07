from waya.data.types import *
from waya.common.dir import *
from enum import Enum
import uuid
import time


class HISTORY_TYPE(Enum):
    TREE_BIND = auto()


class AutoName(Enum):
    @staticmethod
    def _generate_next_value_(name, start, count, last_values):
        return name


class HISTORY_OPERATION_TYPE(AutoName):
    ADDS = auto()
    DELS = auto()
    UPDATES = auto()


class Partion():
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)
    
    def __init__(self):
        self.ID = None
        self.CreateTime = None
        self.ADDS = []
        self.DELS = []
        self.UPDATES = []


class TreeBindHistory():
    def __init__(self, treeID:str):
        dir = Directory()
        self.treeID = treeID
        self.historyFilePath = f'.waya{dir.slash}vts{dir.slash}{self.treeID}{dir.slash}.history'
    
    
    def __create_meta(self):
        meta = []
        meta.append(f'[id={uuid.uuid4().hex}]\n')
        
        ctime = time.time()
        ctime_format = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ctime))
        meta.append(f'[create_time={ctime_format}]\n')
        return meta
    
    
    def parse(self) -> Partion:
        with open(self.historyFilePath, 'r') as f:
            lines = f.readlines()

            partion_list = []
            
            for line in lines:
                line = line.replace('\n', '')
                if line.startswith('[id'):
                    partion = Partion()
                    partion.ID = line[4:-1]
                    continue
                if line.startswith('[create_time'):
                    partion.CreateTime = line[13:-1]
                    continue
                if line.startswith('[end'):
                    partion_list.append(partion)
                    partion = None
                    continue
                
                log = line.split(',')
                type = log[0]
                record = log[1].replace('\n', '')
                if type == 'ADDS':
                    partion.ADDS.append(record)
                    continue
                if type == 'DELS':
                    partion.DELS.append(record)
                    continue
                if type == 'UPDATES':
                    partion.UPDATES.append(record)
                    continue
            return partion_list
    
    
    def __test_parse(self):
        partions = self.parse()
        for item in partions:
            print(f'id={item.ID}')
            print(f'create_time={item.CreateTime}')
            print(f'adds={item.ADDS}')
            print(f'dels={item.DELS}')
            print(f'updates={item.UPDATES}')
            print('-------------------------------------------')
    
    
    def AddBindHistory(self, adds:list, dels:list, updates:list):
        blockIds=[]
        
        if adds.__len__() == 0 and dels.__len__() == 0 and updates.__len__() == 0:
            return 
        
        his = self.__create_meta()
        for item in adds:
            his.append(f'{HISTORY_OPERATION_TYPE.ADDS.value},{item}\n')
        for item in dels:
            his.append(f'{HISTORY_OPERATION_TYPE.DELS.value},{item}\n')
        for item in updates:
            his.append(f'{HISTORY_OPERATION_TYPE.UPDATES.value},{item}\n')
        
        print(his)
        
        with open(self.historyFilePath, 'a') as f:
            f.writelines(his)
            f.write(f'[end]\n')