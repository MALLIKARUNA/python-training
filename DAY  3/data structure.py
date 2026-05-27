# list and tuple set and dictionary
    #    list 
l=[1,2,3,4,5] 
print((l))
# arr=[1,2,3,4,5,"mallu bhai",True,False]
# print(arr)
# print(type(arr))
# print(arr[0])
# print(arr[5])
# print(arr[-1])
# print(len(arr))
# print(arr[0:1])
# print(arr[::]) 
# print(arr[0:5:2]) # start:stop:step
# l[0]=10
# print(l)
# l.append(6) # add the element at the end of the list
# print(l)
# l.insert(2, 20) # insert element 20 at index 2
# print(l)   
# l.extend([7,8,9]) # add multiple element at the end of the list
# print(l)
# l.remove(20) # remove the element 20 from the list
# print(l)
# l.pop(6) # remove the last  element at index 9
# print(l)
# l.index(4) # return the index of the element 4
# print(l.index(4))
# l.count(4)
# l.clear() # remove all the element from the list
# print(l)
# num=[1,2,3,4,5]
# # b=num
# b=num.copy() # create a copy of the list
# b[2]=10
# print(num) # it will NOT change the original list because b is a copy of num
# membership oprator in list
 # it will return True because 2 is present in the list

# ------------------------tuple-----------------------
# num =(1,2,3,4,5) # immutable data structure
# print(num)
# # num[0]=10 # it will give an error because tuple is immutable
# # print(num)
# print(num[0]) # it will print the first element of the tuple
# print(num[-1]) # it will print the last element of the tuple
# print(num[0:3]) # it will print the first three element of the tuple
# print(num[::]) # it will print all the element of the tuple
# print(num[0:5:2]) # it will print the element at index 0,2,4 of the tuple
# print(num.count(2)) # it will count the number of times 2 is present in the tuple
# print(min(num)) # it will return the minimum element of the tuple
# print(max(num)) # it will return the maximum element of the tuple
# print(len(num)) # it will return the length of the tuple
# t2=(1,2,3,456) # it will not create a tuple because there is no comma between the elements
# print(type(t2)) # it will print the type of t2 which is int because it is not a tuple
# T=(10,20 ,30)
# a,b,c=t # unpacking the tuple into three variables a,b,c
# print(a)
# print(b)
# print(c)
# -------------------membership operator in tuple----------------------
list=[1,2,3,4,5]
print(2 in list) # it will return True because 2 is present in the list
print(10 in list) # it will return False because 10 is not present in the list
