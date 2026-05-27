# # file handling 
# # write read and append of file
# # file haaving 2 types
# # text file and binary file 
# # writeing file
# # f=open("abc.txt","w")
# # d=f.write("welcome to bjp party lets make the devlopment ")
# # print(d)
# # f.close()
# # reading file
# f=open("abc.txt","r")
# d=f.readlines()
# print(d)
# f.close()
# # it will read the all lines
# f=open("abc.txt","r")
# d=f.readlines()
# print(d)
# f.close()
# # it will read the only first line
# f=open("abc.txt","r")
# d=f.readlines()
# print(d)
# f.close()
# # append mode
# f=open("abc.txt","a")
# f.write(" hello this mallu")
# # print(d)
# f.close()
# f=open("abc.txt","rb")
# # f.write("this binary file")
# data=f.read()
# print(data)
# f.close()
# ---------input users
# f=open("abc.txt","w")
# i=input("enter the data")

# f.write(i)
# f.close()
# import models
# import csv    
# with open ("abc.csv","w") as file:
#     x=csv.writer(file)
#     # for i in write(file)
#     for i in range(1,4):
#         sr=int(input("enter sreialnno"))
#         data=input("enter name")
#         x.writerow([sr,data])
#         f.close()
import pickle 
file=open("data.dat","wb")
dic={}
for i in range(1,2)
  key=input("enter the name")
  course=input("enter the coruse")
  dic[key]=course
pickle.dump(dic,file)
file.close()

file =open("xyz.dat","rb")
dic=pickle.load(file)
print(dic)
file.close()