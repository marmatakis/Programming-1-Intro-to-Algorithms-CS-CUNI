
class Node:
    def __init__(self, val, parent=None, amount=0):
        self.val = val
        self.right = None
        self.left = None
        self.parent = parent
        self.amount = amount
    
class BST:
    def __init__(self, root=None):
        self.root = root
    
    def add(self, node: Node, curr=None):
        if self.root is None:
            self.root = node
            return
        if curr is None:
            curr = self.root
        if node.val > curr.val:
            if curr.right is None:
                curr.right = node
                node.parent = curr
            else:
                self.add(node, curr.right)
        elif node.val < curr.val:
            if curr.left is None:
                curr.left = node
                node.parent = curr
            else:
                self.add(node, curr.left)
        else:
            curr.amount += node.amount
    
    def traverse(self, curr):
        if curr == None:
            return
        self.traverse(curr.left)
        print(f'{curr.val} {curr.amount}')
        self.traverse(curr.right)

n = int(input())
tree = BST()
for i in range(n):
    inp = input().split()
    key, val = inp[0], int(inp[1])
    tree.add(Node(key, amount=val))

m = int(input())
for i in range(m):
    inp = input().split()
    key, val = inp[0], int(inp[1])
    tree.add(Node(key, amount=val))

if n == m == 0:
    print("EMPTY")
else:
    tree.traverse(tree.root)