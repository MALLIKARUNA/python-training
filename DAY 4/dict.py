# dictionary
# dictionaries are ordered collections of key-value pairs
# dictionaries are mutable, but the keys must be immutable
# dictionaries are defined using curly braces {} or the dict() constructor
# dictionaries do not allow duplicate keys, but they can have duplicate values
# dictionaries are useful for storing and retrieving data based on a unique key
# key value cannot be change but value can be change
stduent={
      "name":"mallu bhai",
      "age":20,
      "usn":"3br24cs083",
      "birth_place":"vijayapura"


}
print(stduent)
print(stduent.keys()) 
print(stduent.values())
print(stduent.items()) 
print(stduent.get("name")) # it will return "mallu bhai" because "name" is a key in the dictionary
print(stduent.get("mark")) # it will return None because "mark" is not a key in the dictionary
stduent["age"]=21 # it will change the value of age to 21
print(stduent)
stduent.update({"age":90}) # it will change the value of age to 90
print(stduent)
stduent.pop("age")
print(stduent)
for i in stduent:
    print(i) # it will print the keys of the dictionary
for i in stduent.values():
    print(i) # it will print the values of the dictionary
    # problems on the dictionary
    # write python script to marge two python dictionary
     
std={
    "name":"ningu",
    "age":20,

}
std1={
    "name1":"mallu bhai",
    "age1":25,
}
marged={**std,**std1}
print(marged)
# write a python program sum of the number in dictionary
number={"a":1,"b":2,"c":3,"d":5,"e":6}
sum=0
for i in number:
    sum+=number[i]
    print(sum)
    # write a program to commbine two dictionary by adding va;ue for common keys
    d1={"a":1,"b":2}
    d2={"a":4,"b":5}
    d3={}
    for i in d1:
        for j in d2:
            if i == j:
                d3[i] = d1[i] + d2[j]
           
print(d3)
# count the number of occurence of each character in a string using dictionary
s1={1,1,2,3,3,4,5,6,7,8,8,9,8,7,6,7,8,9,10}
count={}
for i in s1:
    if i  in count:
        count[i]=count[i]+1
    else:
        count[i]=1
print(count)
