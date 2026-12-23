
# example program on exception handlilng

try:

    money = 5000
    withdrawl = float(input("enter your money :"))

    if withdrawl > 5000:
        raise ValueError("enter correct number")
    else:
        print("money is debited :", withdrawl)
        
except ValueError as e:
    print("enter valid money")

finally:
    print("program is finished 😊")