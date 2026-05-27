# decorator
# it is a function that modified anothe function but it will not change the actual code
# class ani:
#     @property
#     def show(self):
#         print("hello how are you")
# obj=ani()
# obj.show()
# args &key args--------
def addtion(*a):
    sum=0
    for i in a:
        sum=sum+i
        print(sum)
addtion(1,2,3,4,5,6,7,8,9)
def stduent(**kw):
    print("stduent informtion")
    for i in kw:
        print("the stduent information",kw[i])
stduent(name="mallu",age=21,coruse="BE")
