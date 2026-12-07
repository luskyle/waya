import sys
from waya.common.dir import *
from waya.core.project.window import *

class ProjectCreator():
    def __init__(self, *args):
        super(ProjectCreator, self).__init__(*args)
    
    def Create(self):
        if not os.path.exists('.waya'):
            print('此路径非 waya 项目，请在 waya 项目内执行此命令')
            return
        
        win = Window()
        win.CreateProject()