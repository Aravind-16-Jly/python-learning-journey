
''' map() function applies a function to every element
in an iterable such as list
'''
'''Syntax of map()
map(function, iterable)
'''
# example program on converting into uppercase letters using lambda function

names = ["aravind", "raju", "madhavi","anusha"]

result = list(map(lambda names:names.upper(),names))

print(result)
