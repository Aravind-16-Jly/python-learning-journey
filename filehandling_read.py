
#file handling programs to read data

file = open("student.txt","r")
data = file.read()
print(data)

#reading line by line

file = open("student.txt","r")

print(file.readline().strip())
print(file.readline().strip())

file.close()