# single line comment 
print("Hello World") # print Hello World

"""
Multi line comment
use input function for taking input from user
we have optional parameter like sep, end, file, flush
sep is used to separate the values with a specific character
end is used to specify the end character after printing the values
file is used to specify the file to which the output is written
flush is used to flush the output buffer after printing the values
"""
print("Hello", "World", sep="-", end="!\n") # print Hello-World!

"""
variable declaration and initialization
int type variable
float type variable
string type variable
boolean type variable 

we can use type() function to check the type of variable
"""
x = 5
print(type(x)) # <class 'int'> 
y = 5.0
print(type(y)) # <class 'float'> 
z = "Hello"
print(type(z)) # <class 'str'> 
w = True
print(type(w)) # <class 'bool'> 