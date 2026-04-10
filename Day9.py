# def powerOfTwo(n):
#     if n==0:
#         return 1
#     else:
#         power=powerOfTwo(n-1)
#         return power*2
    
# def poweroftwoIt(n):
#         i=0
#         power=1
#         while i<n:
#               power=power*2
#               i=i+1
#               return power

## Factorial solution
# def factorial(num):
#     if num<=1:
#         return 1
#     return num*factorial(num-1)
# print(factorial(4))

# def isPalindrom(strng):
#     if len(strng)==0:
#         return True
#     if strng[0]!=strng[len(strng)-1]:
#         return False
#     return isPalindrom(strng[1:-1])

# print(isPalindrom('awesome'))
# print(isPalindrom('foobar'))
# print(isPalindrom('tococat'))
# print(isPalindrom('amanaplanacanalpanama'))
# print(isPalindrom('manaplanacanalpanamonium'))


# def power(base,exponent):
#     if exponent==0:
#         return 1
#     return base * power(base,exponent-1)   
# print(power(2,0))
# print(power(2,2))
# print(power(2,4))

# ##Capitalizefirst
# def capitalizeFirst(arr):
#     result=[]
#     if len(arr)==0:
#         return result
#     result.append(arr[0][0].upper()+arr[0][1:])
#     return result+ capitalizeFirst(arr[1:])
# print(capitalizeFirst(['car','taco','banana']))

##product of array solution
# def productOfArray(arr):
#     if len(arr)==0:
#         return 1
#     return arr[0] * productOfArray(arr[1:])
# print(productOfArray([1,2,3]))
# print(productOfArray([1,2,3,10]))

#fib solution
# def fib(num):
#     if (num < 2):
#         return num
#     return fib(num-1)+fib(num-2)
# print(fib(4))

# class Tree:
#     def __init__(self,data):
#         self.data=data
#         self.children=[]
        
#     def addChild(self,child):
#         self.children.append(child)
        
#     def __str__(self,level=4):
#         ret="  "* level+str(self.data) + "\n"
#         for child in self.children:
#             ret += child.__str__(level+1)
#         return ret
        
# rootNode=Tree("Drinks")
# hot     =Tree("Hot")
# cold    =Tree("Cold")
# tea     =Tree("Tea")
# coffee   =Tree("Coffee")
# nonalcholic=Tree("NonAlcholic")
# alcholic=Tree("Alcholic")

# rootNode.addChild(hot)
# rootNode.addChild(cold)
# hot.addChild(tea)
# hot.addChild(coffee)
# cold.addChild(nonalcholic)
# cold.addChild(alcholic)

# print(rootNode)



# class tree:
#     def __init__(self, data):
#         self.data = data
#         self.children = []

#     def addchild(self, child):
#         self.children.append(child)

#     def __str__(self, level=0):
#         ret = "     " * level + str(self.data) + "\n"
#         for child in self.children:
#             ret += child.__str__(level + 1)
#         return ret


# # Creating nodes
# root = tree("N1")

# n2 = tree("N2")
# n3 = tree("N3")

# n4 = tree("N4")
# n5 = tree("N5")
# n6 = tree("N6")
# n7 = tree("N7")

# n8 = tree("N8")
# n10 = tree("N10")

# # Building tree (same as photo)
# root.addchild(n2)
# root.addchild(n3)

# n2.addchild(n4)
# n2.addchild(n5)

# n3.addchild(n6)
# n3.addchild(n7)

# n4.addchild(n8)
# n4.addchild(n10)

# Print tree
# print(root)


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None

# # Preorder Traversal
# def preorder(root):
#     if root:
#         print(root.data, end=" ")
#         preorder(root.left)
#         preorder(root.right)

# # Creating the tree
# root = Node("N1")

# root.left = Node("N2")
# root.right = Node("N3")

# root.left.left = Node("N4")
# root.left.right = Node("N5")

# root.right.left = Node("N6")
# root.right.right = Node("N7")

# root.left.left.left = Node("N9")
# root.left.left.right = Node("N10")

# # Calling preorder traversal
# print("Preorder Traversal:")
# preorder(root)


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self.insertNode(self.root, value)

    def insertNode(self,rootNode, value):
        if value < rootNode.value:
            if rootNode.left is None:
                rootNode.left = Node(value)
            else:
                self.insertNode(rootNode.left, value)
        else:
            if rootNode.right is None:
                rootNode.right = Node(value)
            else:
                self.insertNode(rootNode.left, value)

btObj = BinaryTree()
btObj.insert(50)
btObj.insert(30)
btObj.insert(70)

print(btObj)



        











