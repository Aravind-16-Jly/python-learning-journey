''' The filter() function select the only 
                   the elements that satisfy the condition
                   '''
''' syntax of filter ()
           filter(function, iterable)
           '''
 #Example program on filters for extracting even nubers

num = [2,3,5,6,7,8,9]

result = list(filter(lambda i: i % 2 ==0, num))

print(result)