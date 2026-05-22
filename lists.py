# List is a heterogenous datatype
fruits = ["apple", "banana", "orange", "mango", 1, 2, 3, True]
print(fruits[0], fruits[-1])
print(fruits[0:2])
print(len(fruits))
#print(dir(fruits))

"""
['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
"""

# append: Add elements to a list "at end"
# If the output of an operation is None, then its an inplace operation

fruit = fruits.append("strawberry")
print(fruits, fruit)

# Iterable: Something you can iterate on
# 'int' object is not iterable
# fruits.extend(6) # Throws an error
fruits.extend("6")
print(fruits)

fruits.append(["apple", "banana", "orange", "mango"])
print(fruits)
fruits.extend(["apple", "banana", "orange", "mango"])
print(fruits)

# Append vs extend
# Append operation adds the entire element as-is
# Extend operation iterates over the iterable and appends the element to the original list

# count
print(fruits)
print(fruits.count("apples"))

# index
# Returns only first index of the value
index = fruits.index("banana")
print(index)
print(fruits.index("mango"))

# list Reverse
print(fruits[::-1])

# converting to list from string
sample_str = "Welcome to python session"
str_to_list = list(sample_str) # typecasting: converting one datatype to another datatype
print(str_to_list)

# converting to string
list_to_str = "".join(list(sample_str)) # typecasting: converting one datatype to another datatype
print(list_to_str)

# sort method
sample_list = [2,1,4,3,6,5]
#sample_list.sort() # inplace operation
#print(sample_list)

# sorted method

# .sort() is an inplace operation and sorted() returns the sorted list

sample_list_sorted = sorted(sample_list)
print(sample_list, sample_list_sorted)
