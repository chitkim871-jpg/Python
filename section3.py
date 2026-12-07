# name = "Kimchhit"
# school = "SETEC"
# major = "Information Technology"

# print(name,school,major)


# Concatenation (+)ប្រើសម្រាប់ភ្ជាប់ String ពីរ ឬច្រើនបញ្ចូលគ្នា។
# first_name = "Kim"
# last_name = "Chhit"
# full_name = first_name + " " + last_name

# print(full_name)

# Repetition (*)ប្រើសម្រាប់ធ្វើឱ្យ String ដដែលកើតឡើងច្រើនដង។
# word = "Hello "

# print(word * 4)

# age = 20

# print("Age: " + str(age))


#String Indexing Indexing គឺជាការយកតួអក្សរតាមទីតាំងនៅក្នុង String។

# word = "hello"

# print(word[0])
# print(word[1])
# print(word[2])
# print(word[3])
# print(word[4])

#Negative Indexing គឺការរាប់ពីខាងស្តាំមកខាងឆ្វេង។
# word = "hello"

# print(word[-1])
# print(word[-2])
# print(word[-5])

#Multiline String ប្រើសម្រាប់សរសេរ String ច្រើនបន្ទាត់។
# message = """Hello
# ,My name
#  is Kimchhit.
#  I study Python."""

# print(message)

#អ្នកក៏អាចប្រើ \n បានដែរ៖
# message = "Hello\nWelcome to Python"

# print(message)

#String FormattingString Formatting គឺជាការបញ្ចូលតម្លៃអថេរទៅក្នុង String ដើម្បីឱ្យការបង្ហាញលទ្ធផលមានរបៀបរៀបរយ។
# name = "Kimchhit"
# age = 20

# message = "My name is {} and I am {} years old.".format(age,name)
# print(message)
# name = "Kimchhit"
# age = 20

# print(f"My name is {name}, I am {age} years old.")


#String FormattingString ues index
# message = "Name: {0}, Age: {1}".format("soun", 20)

# print(message)


#ការកំណត់ទទឹង និង Alignment
# សញ្ញា	អត្ថន័យ
# :10	ទទឹង 10 តួអក្សរ
# :<10	តម្រឹមឆ្វេង
# :>10	តម្រឹមស្តាំ
# :^10	តម្រឹមកណ្តាល
# :010d	បំពេញលេខសូន្យខាងមុខ
# name = "Kim"
# number = 100

# print("{:10}".format(name))
# print("{:>10}".format(name))
# print("{:<10}".format(name))
# print("{:^10}".format(name))

# print("{:010d}".format(number))

# Input Function input() ប្រើសម្រាប់ទទួលទិន្នន័យពីអ្នកប្រើប្រាស់។
# name = input("Enter your name: ")

# print("Hello", name)


#ប្រើ int() សម្រាប់ចំនួនគត់
# num1 = int(input("Enter number 1: "))
# num2 = int(input("Enter number 2: "))

# total = num1 + num2

# print("Total:", total)

#ប្រើ float() សម្រាប់លេខទសភាគ
# price = float(input("Enter price: "))

# print("Price:", price)


#ការបំបែក Input ដោយប្រើ split()  បើចង់ទទួលលេខច្រើនក្នុងបន្ទាត់តែមួយ អាចប្រើ split()។
# a, b, c = input("Enter 3 numbers: ").split()
# print(a)
# print(b)
# print(c)


#តម្លៃទាំងបីនៅតែជា String។ បើចង់គណនា
# a, b, c = map(int, input("Enter 3 numbers: ").split())

# total = a + b + c

# print("Total:", total)

# isdigit()
# isdigit() ប្រើសម្រាប់ពិនិត្យថា String មានតែតួលេខឬអត់។
# number = input("Enter a number: ")

# if number.isdigit():
#     print("This is a number")
# else:
#     print("Invalid input")


#-------------------------------------------------------------------------------------------------------#
# Built-in Functions
# Built-in Functions គឺជាមុខងារដែល Python មានស្រាប់។ អ្នកអាចហៅប្រើបានដោយមិនចាំបាច់ Import Module ជាមុន។
# Function	អត្ថន័យ	            ឧទាហរណ៍
# print()	បង្ហាញលទ្ធផល	    print("Hello")
# input()	ទទួលទិន្នន័យ	     input("Name: ")
# id()	    បង្ហាញអត្តសញ្ញាណ     Object	id(name)
# type()	ពិនិត្យប្រភេទទិន្នន័យ   type(100)
# len()	    រាប់ចំនួនធាតុ	      len("Hello")
# abs()	    រកតម្លៃដាច់ខាត	     abs(-10)
# min()	    រកតម្លៃតូចបំផុត	     min(10, 20, 5)
# max()	    រកតម្លៃធំបំផុត	      max(10, 20, 5)
# sorted()	តម្រៀបធាតុ	        sorted([3, 1, 2])
# eval()	វាយតម្លៃ Expression ពី String	eval("10+20")

# id() ប្រើសម្រាប់បង្ហាញអត្តសញ្ញាណរបស់ Object។
# name = "Python"

# print(id(name))

# type()​ប្រើសម្រាប់ពិនិត្យប្រភេទទិន្នន័យ។
# name = "Kimchhit"
# age = 20
# height = 1.70

# print(type(name))
# print(type(age))
# print(type(height))

# len()​ ប្រើសម្រាប់រាប់ចំនួនតួអក្សរ ឬចំនួនធាតុ។
# name = "Kimchhit"

# print(len(name))

#abs() ប្រើសម្រាប់រកតម្លៃដាច់ខាត ដោយមិនគិតសញ្ញាដក។
# print(abs(-10))
# print(abs(-50))
# print(abs(20))

#min() និង max() ប្រើសម្រាប់រកលេខតូចបំផុត និងធំបំផុត។
# numbers = [10, 20, 5, 40, 15]

# print("Minimum:", min(numbers))
# print("Maximum:", max(numbers))

#sorted() ប្រើសម្រាប់តម្រៀបទិន្នន័យ។
# numbers = [5, 2, 8, 1, 9]

# print(sorted(numbers))
# print(sorted(numbers, reverse=True))

#eval() eval() អាចយក String ដែលមាន Expression មកគណនា។
# result = eval("100.2 + 200 + 300")

# print(result)
#-----------------------------#
# import math

# print(math.sqrt(25))
#-----------------------------#
# import random as rd

# print(rd.randint(1, 10))
#----------------------------#
# from datetime import *

# print(date.today())

# import datetime

# start_time = datetime.datetime.now()

# new_time = start_time.replace(month=12, day=25)

# print("Current:", start_time)
# print("New:", new_time)

