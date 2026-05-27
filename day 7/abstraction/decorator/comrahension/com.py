# l=[1,2,3,4,5,6,7,8,9]
# for i in l:
#     if i%2==0:
#         print("even nmuber")
#     else:
#         print("odd number")
# res=[(i ,":" ,i*i )if i%2==0 else i for i in range(1,20)]
# print(res)
# ---lambda fuction---
# addtion=lambda a,b:a*b
# print(addtion(2,3))
# res=lambda a:"even " if a%2==0 else "odd"
# print(res(13))
# demo------
# l=[]
# for i in range(10):
#  items=int(input("enetr the number"))
#  l.append(items)
#  print(l)
# ---------eva---l
# l=eval(input("enter the number"))
# print(list(l))
# x=10
# a=eval("x+10")
# print(a)
# a=eval(input("enter the number"))
# print(a)
name=["aman","ningu","mallu"]
marks=[86,89,90]
res=list(zip(name,marks))
print(res)