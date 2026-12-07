from prompt_toolkit import prompt
from prompt_toolkit.shortcuts import input_dialog
from prompt_toolkit.shortcuts import radiolist_dialog
from rich.console import Console
from rich.table import Table
from waya.common.dir import *
import uuid
import time


class Window():
    def __init__(self, *args):
        super(Window, self).__init__(*args)
    
    def __showProjectInTable(self) ->list:
        dir = Directory()
        pms = dir.WalkAllPath(f'.waya/pms')

        table = Table(show_lines=True, expand=True)
        table.add_column("PID", style="magenta")
        table.add_column("项目名", no_wrap=True)
        table.add_column("描述")
        table.add_column("创建时间", no_wrap=True)

        pmNames = []
        for pm in pms:
            name = pm.split(dir.slash)[-1]
            
            if not os.path.exists(f'.waya/pms/{name}/METADATA'):
                print(f'项目 {name} 元数据被损坏或丢失')
                continue
                
            params = {}
            with open(f'.waya/pms/{name}/METADATA', 'r') as f:
                for line in f.readlines():
                    key = line.split('=')[0]
                    value = line.split('=')[1]
                    params[key] = value
            
            table.add_row(params['Pid'], params['Name'], 
                          params['Description'], params['CreateTime'])
            pmNames.append(name)

        console = Console()
        console.print(table)
        return pmNames
    
    
    def CreateProject(self):
        console = Console()
        dir = Directory()
        
        console.print(f'已应用的项目如下', style='yellow')
        pmNames = self.__showProjectInTable()
        
        while True:
            npmName = console.input("新项目名：")
            if npmName in pmNames:
                console.print(f'{npmName} 已存在，名称不可用！')
            else:
                dir.MakeDirectory(f'.waya/pms/{npmName}')
                break
        
        while True:
            npmDescription = console.input("项目描述：")
            if npmDescription != '':
                break
        
        pid = uuid.uuid4().hex
        ctime = time.time()
        ctime_format = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ctime))
        
        with open(f'.waya/pms/{npmName}/METADATA', 'w') as f:
            f.writelines([
                f'Pid={pid}\n',
                f'Name={npmName}\n',
                f'Description={npmDescription}\n',
                f'CreateTime={ctime_format}\n'
            ])

        self.__showProjectInTable()
        
        
        # console.input("What is [i]your[/i] [bold red]name[/]? :smiley: ")
        # fileName = input_dialog(
        #     title=f'应用 {pname} 到哪个项目？请输入一个名称',
        #     text='项目名',
        #     default='antel.json'
        # ).run()
        
        # projectName = input_dialog(
        #     title='project name',
        #     text='input your project name:'
        # ).run()

        # targetType = radiolist_dialog(
        #     title="target type",
        #     text="select your build target:",
        #     values=[
        #         ("static", "make a static library"),
        #         ("shared", "make a shared library"),
        #         ("exe", "make a executable program")
        #     ]
        # ).run()

        # compilerType = radiolist_dialog(
        #     title="compiler type",
        #     text="select your compiler:",
        #     values=[
        #         ("gxx", "use gcc/g++ for building"),
        #         ("msvc", "use Microsoft compiler for building"),
        #         ("llvm", "use llvm compile collection for building")
        #     ]
        # ).run()
