
#  exception is an error it occurs while program running
try:
    n = int(input("Enter a number :"))

    if n < 0:
        raise ValueError("enter correct number :")
    else:
        sum = 100 / n
        print(sum)

except ZeroDivisionError:
    print("cannot devide by zero")

except ValueError as e:
    print(e) 
finally:
    print("program is finished 😊")
