
d=int(input("enter the number"))
try:
    print(10/d)
except ZeroDivisionError:
    print("cannot divdsion by zero")
   

    # print("it is finish the job")
d=int(input("enter the number"))
try:
    print(10/d)
except Exception as err:
    print("cannot divdsion by zero{err}")
else:
    print("not excpiotn")
finally:
    print("it is excuted ")
# print(10+"3") type eeror
# print(int("abc")) value eeor
# l=[1,2,3,4,5,6] print(l[10]) index error