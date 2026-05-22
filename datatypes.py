# Datatypes in python

# standard datatypes: integers, floating, string, boolean
# advanced datatypes: lists, tuples, dictionaries, sets

# Variable naming conventions
# camelCase
# snake_case
# pascalcase
# 
# Shouldn't start with a number
# Shouldn't have spaces between words
# Can start with _ but not with any other character such as "-:{}"etc 
# Choose a meaningful name for your varaible (recommended) 

# Comments in python
# Single line comments
# Inline comments
# Block comments

# This is my integer : Single line comment
my_int = 10 # Value 10 is stored in my_int container : Inline comment
print(my_int)

# Block comments
'''
Comments in python
Single line comments
Inline comments
Block comments
'''

"""
Comments in python
Single line comments
Inline comments
Block comments
"""

my_float = 12.0912
my_bool = "True"
print(my_bool)
my_str = "sample string"

my_str = "sample's string"
print(my_str)

my_sample_str = 'sample\'s string'
print(my_sample_str)

my_sentence = """
Comments in python
Single line comments
Inline comments
Block comments
"""

print(my_sentence)

# bool my_bool = True (Not needed in python)
# During runtime, python decides the datatype of the variable and allocates the necessary memory


# Python is case sensitive
# E.g. my_int and My_int are 2 different variables
# False and false are 2 different things in python

# Operators
# +, -, *, /

first_num = 10
second_num = 20

add = first_num + second_num
sub = first_num - second_num
div = first_num / second_num
mul = first_num * second_num

print(add, sub, div, mul, sep="\n", end="\/\/")
print(add, sub, div, mul)
print(type(add))

# // -> integer division
quoitent = second_num // first_num
print(quoitent)
print(type(quoitent))

# % -> modulo operator
remainder = second_num % first_num
print(remainder, type(remainder))
