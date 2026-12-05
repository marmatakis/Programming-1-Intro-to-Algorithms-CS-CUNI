class Node:
    def __init__(self, val, left=None, right=None, parent=None):
        self.left = left
        self.right = right
        self.val = val
        self.parent = parent
    
class BST:
    def __init__(self, root: Node):
        self.root = root
    
    def __repr__(self):
        return str(self.root.val)
    
    def add(self, node: Node, curr=None):
        if self.root is None:
            self.root = node
            return
        if curr == None:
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
    
    def trim(self, low, high, curr):
        if curr is None:
            return None
        
        if curr.val < low:
            return self.trim(low, high, curr.right)
        if curr.val > high:
            return self.trim(low, high, curr.left)

        curr.left = self.trim(low, high, curr.left)
        curr.right = self.trim(low, high, curr.right)
        return curr
    
    def preorder(self, curr):
        if curr is None:
            return []
        return [str(curr.val)] + self.preorder(curr.left) + self.preorder(curr.right)

n = int(input())
inp = list(map(int, input().split()))
rang = list(map(int, input().split()))

tree = BST(Node(val=inp[0]))
for item in inp:
    tree.add(Node(val=item))

tree.root = tree.trim(rang[0], rang[1], tree.root)
res = tree.preorder(tree.root)

print(" ".join(res) if res else "EMPTY")
