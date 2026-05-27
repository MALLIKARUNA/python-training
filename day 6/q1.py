# # schoool maangemnt system
class school:

    def __init__(self,name,id):
        self.name=name
        self.id=id

class techer(school):
    def __init__(self, name, id,salary):
        super().__init__(name, id)
        self.__salary=salary
    def set_sal(self,sal):
        self.__salary=sal
    def get_sal(self):
         return self.__salary
    def show(self):
        print("the name is",self.name)
        print("the id is ",self.id)
        print("the salary is",self.__salary)   
 
class std(school):
    def __init__(self, name, id, marks):
        super().__init__(name, id)
        self.__marks=marks
        def set_sal(self,marks):
         self.__marks=marks
    def get_sal(self):
         return self.__marks
    def show1(self):
        print("the name is",self.name)
        print("the id is ",self.id)
        print("the salary is",self.__marks)   

class stff(school):
    def __init__(self, name, id, dept):
        super().__init__(name, id)
        self.dept=dept
    def show3(self):
         print("the name is",self.name)
         print("the id is ",self.id)
         print("the salary is",self.dept)   
obj=techer("mallu",12,123)
obj.show()
obj1=std("mallu",12,50)
obj1.show1()
obj2=stff("mallu ",123,"cse")
obj2.show3()


#----------- employee salary clacutaion----------
# company wants to claculates salary of empoylee
# each employee has name id
# three type of salary 
# 1)full time
#2) part time

class employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

class part_time(employee):
    def __init__(self, name, id,h_rate,w_rate):
        super().__init__(name, id)
        self.h_rate=h_rate
        self.w_rate=w_rate

    def show(self):
        print("the empolyee name is",self.name,"id is",self.id,"the total slary is",(self.h_rate*self.w_rate))
    
class full_time(employee):
    def __init__(self, name, id,salary):
        super().__init__(name, id,salary)
        self.salary=salary
        def show2(self):
            print("the name is",self.name,"the id is",self.id,"the salary is",self.salary)
obj=part_time("mallu",12,3,4)
obj.show()
# Q3:- You are building a payment system for an e-commerce website.
# Different payment Methods -> CreditCard, UPI
# Sensitive details (Pin, CVV) should be hidden
class payment:
    def __init__(self,amount):
        self.amount=amount
class creditcard(payment):
    def __init__(self,amount,card_number,pin,cvv):
        super().__init__(amount)
        self.card_number=card_number
        self.__pin=pin
        self.__cvv=cvv
        print("the pin and cvv number should hiddened")
    def show(self):
        print("the amount is",self.amount,"card number is",self.card_number)
class upipayment(payment):
    def __init__(self,amount,upi_id,pin):
        super().__init__(amount)
        self.upi_id=upi_id
        self.__pin=pin
        print("the pin must be hiddened")
    def show2(self):
        print("the amount is ",self.amount,"and upi id is",self.upi_id)
obj=creditcard(899999,"123",122,333)
obj.show()
obj1=upipayment(12233,"malluupi@122",1223)
obj1.show2()