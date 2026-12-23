
# program on array index exception
num = [10,20,30,40,50]
try:
    index = int(input("enter array index :"))

    print("the index no is :",num[index])

except IndexError:
    print("enter correct index")

except ValueError as e:
    print(e)

finally:
    print("program is finished😊")