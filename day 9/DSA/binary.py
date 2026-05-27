#   --------binary search-------------
l=[]
size=int(input("enter the arry size"))
for i in range(size):
   s=int(input("enter the list elements"))
   l.append(s)
   l.sort()
   print("the sorted arry list is",l)
print(l)
def bianry_serch(l,k):
   first=0
   last=len(l)-1
   while first<=last:
      mid=(first+last)//2
      if l [mid]==k:
       return mid     
      elif  l [mid]<=k:
         first=mid+1
      else:
         last=mid-1
   return -1
res=bianry_serch(l,20)
print(res)
