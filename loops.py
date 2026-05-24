# Loops in Python
# For loop, while loop

# Print values from 1 to 10
# If the value is equal to 5, don't print 
# continue, break 
# If the value is equal to 6, halt the execution 

# count = 0
# while count < 10:
#     count = count+1
#     if count == 5:
#         continue
#     if count == 7:
#         break
#     print(count)

# For loops
sample = ["server1", "server2", "server3", "server4"]
# val = 123 in sample
# print(val)
# val = "server1" in sample
# print(val)

# Use case 1: Print all elements inside a list
# for val in sample:
#     print(val)

# Use case 2: Print all elements inside a list along with its index
# enumerate, range

# print(set(enumerate(sample)))

# Please go through these concepts: Lazy execution, Generators and iterators

# print(tuple(enumerate(sample)))
# print(list(enumerate(sample)))

# for id, val in enumerate(sample):
#     print(id, val)

# print(list(range(3)))

# print(list(range(1, 10, 3))) # print all the odd numbers starting from 1 till 10 (not included)

# for id in range(len(sample)):
#     print(id, sample)
"""
output:
0 ['server1', 'server2', 'server3', 'server4']
1 ['server1', 'server2', 'server3', 'server4']
2 ['server1', 'server2', 'server3', 'server4']
3 ['server1', 'server2', 'server3', 'server4']
"""

# for id in range(len(sample)):
#     print(id, sample[id])

# Tuple unpacking
a, b = (1, 2)
print(a, b)

# List unpacking
a, b = [1, 2]
print(a, b)