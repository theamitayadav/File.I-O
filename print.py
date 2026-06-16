#file = open("student.log","w")
#file.write("Hello,this is a file handling in python\n")
#file.write("Welcome to python programming\n")
#file.write("Welcome ALINA SINGH")
#file.close()


#file = open("student.log","r")
#data = file.read()
#print("File Content:")
#print(data)
#file.close()

import os

file = open("demo.txt" ,"w")
file.write("I want to learn python.123")
file.close()

file = open("demo.txt","a")
file.write("\n then next step tp fast api")
file.close()


#file = open("demo.txt", "r")
#data = file.read()
#print(data)
#file.close()

os.remove("demo.txt")
print("File deleted")



 



















    



   



















