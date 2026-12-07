from rich.console import Console
from rich.table import Table
from waya.common.dir import *
import uuid
import time


class Window():
    def __init__(self, *args):
        super(Window, self).__init__(*args)
    
    def __showVersionInTable(self) ->list:
        dir = Directory()
        tms = dir.WalkAllPath(f'.waya{dir.slash}vts')

        table = Table(show_lines=True, expand=True)
        table.add_column("TID", style="magenta")
        table.add_column("描述")
        table.add_column("创建时间", no_wrap=True)

        tmNames = []
        for tm in tms:
            tmName = tm.split(dir.slash)[-1]
            if not os.path.exists(f'.waya/vts/{tmName}/METADATA'):
                print(f'版本 {tmName} 元数据被损坏或丢失')
                continue
                
            params = {}
            with open(f'.waya/vts/{tmName}/METADATA', 'r') as f:
                for line in f.readlines():
                    key = line.split('=')[0]
                    value = line.split('=')[1]
                    params[key] = value
            
            table.add_row(params['Tid'], params['Description'], params['CreateTime'])
            tmNames.append(tmName)

        console = Console()
        console.print(table)
        return tmNames
    
    
    def CreateVersion(self):
        console = Console()
        dir = Directory()

        console.print(f'已维护的版本如下', style='yellow')
        tmNames = self.__showVersionInTable()
        
        while True:
            ntmDescription = console.input("版本树描述：")
            if ntmDescription != '':
                break
        
        tid = uuid.uuid4().hex
        if tid in tmNames:
            console.print(f'{tid} 已存在，名称不可用！')
        else:
            dir.MakeDirectory(f'.waya/vts/{tid}')
        
        ctime = time.time()
        ctime_format = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ctime))
        
        with open(f'.waya/vts/{tid}/METADATA', 'w') as f:
            f.writelines([
                f'Tid={tid}\n',
                f'Description={ntmDescription}\n',
                f'CreateTime={ctime_format}\n'
            ])

        self.__showVersionInTable()

win = Window()
win.CreateVersion()