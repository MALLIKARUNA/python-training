#        # encapsulation
# # public method
# class factory:
#             a="pune"
#             def show(self):
#                 print("i have factory")
# obj=factory()
# obj.show()
# print(obj.a)

# class factory:
#             __a="pune"
#             def show(self):
#                 return self.__a
            
# obj=factory()
# print(obj.show())
# # proected
# class bank:
#         _a="ningu"
#         def show(self):
#                 print("coming")
# class sbi(bank):
#         def show1(self):
#          return self._a 
# obj=sbi()
# print(obj.show1())
# obj.show()
# # private method
# class factory:
#       def __init__(self,location):
#             self.__location=location
#       def set_loc(self,loc):
#             self.__location=loc
#       def get_loc(self):
#             return self.__location
# obj=factory("vijaypur")
# obj.set_loc("MALLU")
# print(obj.get_loc())
# print(obj.get_loc())





class stdeunt:
       
       def __init__(self):
              self.__marks=0
       def set_marks(self,value):
            # if 0<= value <=100:
            #        self.__marks=value
            # else:
            #        print("invalid number")
            while(0<=value <=100):
                   self.__marks=value
       def get_marks(self):
              return self.__marks
obj=stdeunt()
obj.set_marks(10)
print(obj.get_marks())