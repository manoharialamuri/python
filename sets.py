# A set consists of unique values only and is an unordered collection
# Because of this a set does not support indexing

sample_set = set()
#print(sample_set, type(sample_set))

sample = {1, 1, 2, 3}
#print(sample, type(sample))
#print(dir(sample))
#print(sample.index(2)) #'set' object has no attribute 'index'
#print(sample[2]) #'set' object is not subscriptable

"""
['add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update']
"""

sample = {1, 1, 2, 3}
sample.add("a")
#print(sample) # This proves, set is a mutable datatype

set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
diff = set1.difference(set2)
#print(diff)

set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
diff = set2.difference(set1) # Return the difference between set1 and set2
#print(diff)

set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
diff = set2.difference_update(set1)
# print(diff)
# print(set2)

set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
diff = set1.difference_update(set2) # Find the difference and update the set1
# print(diff)
# print(set1)
# print(set2)

# common things printed
set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
#print(set1.intersection(set2)) # Find the common elements between set1 and set2


set1 = {"a", "b", "c", "c", "d"}
set2 = {1, 2, 3, "a"}
print(set1.union(set2)) #prints all elements