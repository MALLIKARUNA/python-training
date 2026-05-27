l=[10,20,30,40,50]

for i in l:
    print(i)
# i=int(input("enter the element"))
l.append(i)
l.remove(50)
print(l)
---input 
l=[]
s=int(input("enter the arry size"))
for i in range(s):
    m=int(input("enter the element"))
    l.append(m)
print(l)
a=len(l)-1
for i in range(a,-1,-1):
    print(l[i])
l=[1,2,3,4]
print(l)
s=0
last=len(l)-1
while s<last:
    l[s],l[last]=l[last],l[s]
    s +=1
    last-=1
print(l)
l=[11,2,3,4,5]
min=l[0]
max=l[0]
for i in l:
    if i>max:
        max=i
    if i<min:
       min =i
print("the bigest number is",max)
print("the smallest number is ",min)
# ------pefix sum or cumulative----
l=[1,2,4,7]
q=[]
sum=0
for i in range(0,len(l)):
    sum=sum+l[i]
    q.append(sum)
print(q)

a=[0,1,0,3,12]
# output
# b=[1,3,12,0,0]

for i in range((len(a))):
     if a[i]==0:
          a.remove(a[i])
          a.append(0)
print(a)
