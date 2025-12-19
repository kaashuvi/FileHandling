#Activity 1 and 2

#open file in read mode

file_read = open('Codingal.txt', 'r')
print("File in read mode -")
print(file_read.read())
file_read.close()

#open file in write mode

file_write= open('Codingal.txt', 'w')

#Write in the file

file_write.write("File in write mode....")
file_write.write("Hey! I am Kaashvi. I am 14yr old")
file_write.close()

#Open the file in append mode

file_append = open('Codingal.txt', 'a')

#Append in the file

file_append.write("\n File in appendd mode")
file_append.write("Hey! I am Kaashvi. I am 14yr old")
file_append.close()

#Activity 3

#Program to count no. of lines in this file
#Opening a  File

file = open("Codingal.txt", "r")
Counter = 0

#Reading from the file

Content = file.read()

#Splitting content into lines
#And storing them into a list

CoList= Content.split("\n")

for i in CoList:
    if i:
        Counter+= 1
        
print("This is the number of lines in the file")
print("Counter")

#Activity 4

#Program to append contents of line in the other file

#Entering the file names
firstfile = input("Enter the name of the first file")
secondfile = input("Enter the name of the second file")

f1= open("firstfile", "r")
f2= open("secondfile", "r")

print("Content of first file before appending -\n", f1.read())
print("Content of second file before appending -\n", f2.read())

f1.close()
f2.close()

f1= open(firstfile, 'a+')
f2= open(secondfile, 'r')

f1.write(f2.read())

f1.seek(0)
f2.seek(0)

print("Content of first file before appending - \n", f1.read())
print("Content of second file before appending - \n", f2.read())












 

