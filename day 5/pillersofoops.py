# ------------------------inhertance---------
# single inhertance
# class animal:
#     def eat(self):
#         print("animal is eating food")
# class dog(animal):
#     def sound (self):
#         print("dog is braking")
# d1=dog()
# d1.eat()
# d1.sound()
# class bag:
#     def __init__(self,price,color):
#         self.price=price
#         self.color=color
#     def show(self):
#         print("this bag price",self.price ,"and color is",self.color)
# b=bag(12000,"black")
# b.show()        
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
# multplie inhertance
class bank:
      def show(self):
         print("the bank is close")
class bank1:
   def show1(self):
      print("the bank is not closed")
class bank3(bank,bank1):
     def show2(self):
        print("the bank is closeing") 
b1=bank3()
b1.show()
b1.show1()
b1.show2()

# class animal:
#  def __init__(self,name,age):
#   self.name=name
#   self.age=age
#  def show(self):
#     print("the dog name is ",self.name,"the age is ",self.age)
#     class god(animal):
#     def show()
# a1=animal("dog",10)
# a1.show() 
print("hello world")