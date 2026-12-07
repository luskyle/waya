from enum import *


class FILETYPE(Enum):
    UNKNOWN = 0
    DLL = 1
    TXT = 2
    EXE = 3


class FileNodeType():
    def __init__(self, *args):
        super(FileNodeType, self).__init__(*args)
    
    Name = ''
    Md5 = ''
    ModifyTime = ''
    SizeBytes = 0
    Size = ''
    Type = FILETYPE.UNKNOWN
    Path = ''
    EncryptPath = ''