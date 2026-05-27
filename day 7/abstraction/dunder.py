# dunder method 
# this are the spical method this start and end with double uberscore
class ani:
    def __init__(self,name,age):
          self.name=name
          self.age=age
    def  __str__(self):
          return "hello this is boy"
    def __add__(self,other):
         return self.age+ other.age
    def __len__(self):
          return 7
a=ani("mallu bhiya",12)
a1=ani("mall",12)
print(a.name)
print(a+a1)
a3=ani("mmm",90)
print(len(a3))

