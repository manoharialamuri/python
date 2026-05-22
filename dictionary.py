# A dictonary consists of key-value pairs
my_dict = {} #dict()
print(type(my_dict))

dict = {"a":1, 2:"b", 3:"true"}
print(dict)

# Keys should of immutable dataype
# mutable vs immutable
# Mutable: once defined -> can be altered, hence list can't be a key
# Immutable: Once defined -> can't be altered, hence tuples and string can be keys

# my_dict = {"a": 1, 2: "b", 3: True, ['a', 'b']: 123} # Throws an error: cannot use 'list' as a dict key (unhashable type: 'list')
# print(my_dict)

dict = {"a":1, 2:"b", 3:"true"}
print(dict["a"], dict.get(2))
# .get() returns None if the key is not present in the dictonary

dict["a"] = 20 # Original dictonary is altered
print(dict)
# Hence dictonary is a mutable dataype

#print(dir(dict))

"""
['clear', 'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']
"""

print(dict.items()) # Returns a list of tuples with key and value as each element
print(dict.keys()) # Returns keys as a list
print(dict.values()) # Returns values as a list