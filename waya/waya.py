import sys
from waya.interface import *
import click


class waya:
    def __init__(self):
        pass


@click.group()
@click.version_option()
def main():
    pass


#region project

def create_project(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    
    creator = ProjectCreator()
    creator.Create()

def inherit_project(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    ProjectInheritor.Inherit()

def output_project(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    ProjectOutputor.Output(value)

@main.command(help='项目操作')
@click.option('--create', show_default=True,
            callback=create_project, expose_value=False, is_flag=True,
            help='创建一个项目')
@click.option('--inherit', show_default=True,
            callback=inherit_project, expose_value=False,
            help='继承一个已存在的项目')
@click.option('--output', show_default=True,
            callback=output_project, expose_value=False,
            type=click.Choice(['zip']),
            help='输出项目为指定的格式')
def project():
    pass

#endregion


#region version tree

def create_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    creator = VersionCreator()
    creator.Create()


def build_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    

def compare_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    VersionComparer.Compare(value)

def jumpto_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    VersionJumpter.Jumpto(value)

def revert_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    VersionReverter.Revert()

def push_version_tree(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    VersionPusher.Push()


@main.command(help='版本树操作')
@click.option('--create', show_default=True,
            callback=create_version_tree, expose_value=False, is_flag=True,
            help='创建版本树')
@click.option('--build', show_default=True,
            callback=build_version_tree, expose_value=False, is_flag=True,
            help='构建版本树')
@click.option('--compare', show_default=True,
            callback=compare_version_tree, expose_value=False,
            help='比较指定项目的版本树与当前版本树之间的差异')
@click.option('--jumpto', show_default=True,
            callback=jumpto_version_tree, expose_value=False,
            help='跳转到指定项目所在的版本树')
@click.option('--revert', show_default=True,
            callback=revert_version_tree, expose_value=False, is_flag=True,
            help='撤销当前所有改动至版本树未修改时的状态')
@click.option('--push', show_default=True,
            callback=push_version_tree, expose_value=False, is_flag=True,
            help='将当前所有改动同步至当前版本树')
def tree():
    pass

#endregion


#region relation command(Top Level Command)

@main.command(help='将当前项目映射到版本树')
@click.argument('project', nargs=1)
@click.argument('tree', nargs=1)
def mapping(project, tree):
    print(project)
    print(tree)


@main.command(help='初始化项目')
@click.argument('name', nargs=1)
def init(name):
    initor = WayaInitor()
    initor.Init(name)


# @main.command(help='构建当前项目')
# def build():
#     builder = Builder()
#     result = builder.Build()
#     # for item in result.values():
#     #     print(f'{item.Name} - {item.Size} - {item.MD5}')

def __bind_version_tree(treeID:str, hard:bool):
    dir = Directory()
    builder = Builder()
    binder = Binder()
    
    if not binder.Avaliable(treeID, hard):
        return
    
    comparer = Comparer()
    if os.path.exists(f'.waya{dir.slash}vts{dir.slash}{treeID}{dir.slash}.vto'):
        comparer.Compare(treeID)
    
    inforDict = builder.Build()
    
    if type(inforDict) is str:
        return
    else:
        binder.Bind(inforDict, treeID, hard)


@main.command(help='绑定到一个空版本树，若版本树已被绑定，则此操作失败')
@click.option('--treeID', required= True, help='版本树唯一标识')
@click.option('--hard', is_flag=True, help='强制更新绑定到指定的 tree')
def bind(treeid, hard):
    __bind_version_tree(treeid, hard)

#endregion