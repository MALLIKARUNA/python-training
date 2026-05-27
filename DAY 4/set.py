# sets
# sets are unordered collections of unique elements
# sets are mutable, but the elements must be immutable
# sets are defined using curly braces {} or the set() constructor
# sets do not allow duplicate elements
# sets are useful for performing mathematical operations like union, intersection, difference, etc.
# sets are not indexed, so you cannot access elements by their position
# sets are implemented as hash tables, so they have a fast lookup time for checking if an element is in the set
# sets are commonly used for membership testing, removing duplicates from a list, and performing mathematical operations on collections of data
# creating a set
my_set={1,2,3,4,5}
print(my_set)
# adding elements to a set
my_set.add(5)
print(my_set) # it will not add 5 because 5 is already present in the set
my_set.add(6)
print(my_set)
# removing elements from a set
my_set.remove(3)
print(len(my_set))
print(hash(1))
my_set.discard(3) # it will not raise an error because 3 is already removed from the set
print(my_set)
my_set.update({7,8,9,10}) # it will add 7,8,9,10 to the set   

print(my_set)
# my_set.clear( ) # it will remove all the elements from the set
# print(my_set)
my_set.pop() # it will remove a random element from the set
print(my_set)
print(dir(set)) # it will show all the methods available for sets
# ----------------------operations on sets----------------------
set1={1,2,3,4,5,8}
set2={4,5,6,7,8}
# # union of sets
# union_set=set1.union(set2)
# print(union_set)

# # intersection of sets
# intersection_set=set1.intersection(set2)
# print(intersection_set)
# # difference of sets
# difference_set=set1.difference(set2)
# print(difference_set)
# # symmetric difference of sets
# symmetric_difference_set=set1.symmetric_difference(set2)
# print(symmetric_difference_set)
# # subset and superset
print(set1.issubset(set2)) # it will return False because set1 is not a subset of set2
print(set1.issuperset(set2)) # it will return False because set1 is not a superset of set2
s3={}
print(type(s3)) # it will return <class 'dict'> because {} is used to create an empty dictionary, not an empty set
s4=set()
print(type(s4)) # it will return <class 'set'> because set() is used to create an empty set
