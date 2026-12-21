# defination for comprehension

'''A comprehension is a short and readable way to create a collection using a loop ,
usually a single line of code
'''

# example program on comprehension

# without comprehension

num = []

for i in range(1,6):
    num.append(i)
print(num)

# with comprehension

num = [i for i in range(1,9)]
print(num)