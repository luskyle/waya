from hash_calc.HashCalc import HashCalc
import os

class CalcHash():
    def __init__(self):
        pass
    
    def GetMd5(self, filePath:str):
        hash = HashCalc(filePath)
        return hash.md5