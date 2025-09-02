#Function to read student information from a file
def read_students():
    print("Student information:")
    with open("C:\\My python programs\\Students.txt","r")as file:
        for line in file:
            name,score = line.strip().split(",")
            print("name:",name,"Score:",score)
#Function to write a new student information to the file
def write_students():
    name = input("Enter student name:")
    score = input("Enter student score:")
    with open("C:\\My python programs\\Students.txt","a")as file:
        file.write(name+","+score+"\n")
        print("Students information added successfully.")
write_students()
read_students()
