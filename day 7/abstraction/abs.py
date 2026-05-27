class abc:
    def show(self,x=None,y=None):
        if x==None and y==None:
            print("this is python programing")
        elif x!=None and y==None:

          print("hello",x)
        else :
            print("addtion",x+y)
obj=abc()
obj.show()
obj.show(3)
obj.show(3,4)
# # abstaction
# from abc import ABC ,abstractmethod
# class area(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class squre:
#     def __init__(self,side):
#         self.side=side
#         print(self.side)
# class cirle(area):
#     def __init__(self,radius):
#          self.radius=radius
#          print(self.radius)
#     def start(self):
#         print("the area is printing")

            

    
# cirle1=cirle(4)
# cirle1.start()
# #abstrction
# 
from abc import ABC,abstractmethod
class bank(ABC):
    @abstractmethod
    def show(self):
        pass
class sbi(bank):
    def show(self):
        print("the sbi bank is opening")
obj=sbi()
obj.show()

