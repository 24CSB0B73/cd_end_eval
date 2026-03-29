#import ast

#code = '''
#def add(a, b):
 #   return a + b

#def multiply(x, y):
 #   return x * y
#'''


#tree = ast.parse(code)   #week 5 and 6

#class MyVisitor(ast.NodeVisitor):
 #   def visit_FunctionDef(self, node):
  #      print("Function found:", node.name)
   #     self.generic_visit(node)

#visitor = MyVisitor()
#visitor.visit(tree)
#updated for week 7
def multiply(a, b):
    return a * b

def find_even(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result
