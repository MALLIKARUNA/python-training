l=[9,8,7,7,5,4,3,2,1]
l.sort()
print(l)
l=[4,10,7,8,9]
for i in range(1,len(l)):
   
        temp=l[i]
        j=i-1
        while j>0 and l[j]>temp:
            l[j+1]=l[j]
            j=j-1
            l[j+1]=temp
print(l)     

# sort selection_sort--- 
def selection_sort(a):
      for i in range(len(a)):
            min=i
            for j in range(i+1,len(a)):
                if a[j]<a[min]:
                    min=j
            a[i],a[min]=a[min],a[j]
      return a
num=[10,30,45,69,90]
res =selection_sort(num)
print(res)
