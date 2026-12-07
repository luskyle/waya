from treelib import *

class TreeOperator():
    tree = Tree()
    
    def __init__(self, *args):
        super(TreeOperator, self).__init__(*args)
    
    def CreateRoot(self):
        self.tree.create_node('root', 'root')
    
    def AppendNode(self, text:str, id:str, parentId:str):
        self.tree.create_node(text, id, parentId)
        
    def NodeExist(self, node:Node, level:int):
        result = []
        for n in self.tree.all_nodes():
            if self.tree.depth(n) == level:
                result.append(n)
        return result.__len__() > 0