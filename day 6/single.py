
# # ---------single inhertance-------
# class animal:
   
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print("this is single boy")

          
# class animal1(animal):
#         def __init__(self,name,age):
#             super().__init__(name)
#             self.age=age
#         def show1(self):
#             print("i am ",self.name,"age is",self.age)
# a1=animal1("mallu",34)
# a1.show()
# a1.show1()
# # multilevel inhertance
# class sbi:
#     def show(self):
#         print("account has ben created")

# class hdfc(sbi):
#     def show1(self):
#         print("hdfc bank account was created")
# class postbank(hdfc):
#     def show2(self):
#         print("postbank account was created")
# h1=postbank()
# h1.show2()
# h1.show1()
# h1.show()
# # multplie inhertance
# class bank:
#       def show(self):
#          print("the bank is close")
# class bank1:
#    def show1(self):
#       print("the bank is not closed")
# class bank3(bank,bank1):
#      def show2(self):
#         print("the bank is closeing") 
# b1=bank3()
# b1.show()
# b1.show1()
# b1.show2()
# # herical
# class animal:
#     def __init__(self,name,age)
#         self.name=name
#         self.age=age
#     def a(self):
#         print("the name is",name,"age is",age )
# class dog(animal):
#     def __init__(self,salary):
#         super.__init__name
#         super.__init__age
#         self.salary=salary
#     def b(self):
#         print("the name is",name,"age is",age "salary is",salary )
# class cat(animal):
#     def __init__(self,rate):
#         super.__init__name
#         super.__init__age


















        # encapsulation
# public method
class factory:
            a="pune"
            def show(self):
                print("i have factory")
obj=factory()
obj.show()
print(obj.a)

class factory:
            __a="pune"
            def show(self):
                return self.__a
            
obj=factory()
print(obj.show())
# proected
class bank:
        _a="ningu"
        def show(self):
                print("coming")
class sbi(bank):
        def show1(self):
         return self._a 
obj=sbi()
print(obj.show1())
obj.show()

class factory:
      def __init__(self,location):
            self.__location=location
      def set_loc(self,loc):
            self.__location=loc
      def get_loc(self):
            return self.__location
obj=factory("vijaypur")
obj.set_loc("MALLU")
print(obj.get_loc())
print(obj.get_loc())
# ----------polymorphimas______
#  __overridng------
class animal:
      def show(self):
         print("this is animal")
class human(animal):
      def show(self):
            print("this is human")


class body(animal):
      def show(self):
         print("this body")

obj=animal()
obj1=human()
obj2=body()
obj.show()
obj1.show()
obj2.show()

        

        
              