class Student: # Parent class
    def __init__(self,name,age,email,phone_number):
        self.name = name
        self.age = age
        self.email = email
        self.phone_number = phone_number

    def display_details(self):
        print(f"The student name is {self.name}, age is {self.age}, email is {self.email} and phone number is {self.phone_number}")



class Class10Admission(Student): # Child class
    def __init__(self, name, age, email, phone_number):
        super().__init__(name, age, email, phone_number)

        print("Admission successful")
        


class Class12Admission(Student): # Child class
    def __init__(self, name, age, email, phone_number):
        super().__init__(name, age, email, phone_number)

        if self.age >= 16:
            print("Admission successful")
        else:
            print("Admission failed")

print("press 1 for class 10th admission")
print("press 2 for class 12th admission")

choice = int(input("enter your choice:- "))

name = input("tell your name:- ")
age = int(input("tell your age:- "))
email = input("tell your mail:- ")
phone = input("tell your number:- ")

if choice == 1:
    student1 = Class10Admission(name,age,email,phone)
    student1.display_details()

if choice == 2:
    student1 = Class12Admission(name,age,email,phone)
    student1.display_details()
