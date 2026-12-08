#ទម្រង់ if
# age = 18
# if age <= 18:
#     print("Youth discount")


# Block និង Indentation
# Python ប្រើការចូលបន្ទាត់ដើម្បីកំណត់ block (មិនប្រើ { } ដូច JavaScript ទេ)
# PEP 8 ណែនាំឱ្យប្រើ 4 space ជាជាង Tab
# បន្ទាត់ក្នុង block តែមួយត្រូវចូលស្មើគ្នា បើមិនដូច្នោះទេនឹង error
# age = 19
# if age < 20:
#     print("in if")    # ដំណើរការតែពេលពិត
# print("in if")         # ដំណើរការជានិច្ច

# ឧទាហរណ៍ក្នុងមេរៀន
# ពិនិត្យអ្វី	លក្ខខណ្ឌ
# ID ត្រូវគ្នា	s == my_id
# ពហុគុណនៃ 3	n % 3 == 0
# ពហុគុណនៃ 3 និង 5	n % 3 == 0 and n % 5 == 0
# លេខគូ	n % 2 == 0
# String ខុសគ្នា	str1 != str2
# ជាប់ និងបានអាហារូបករណ៍	score >= 90
# គូទាំងពីរ	a % 2 == 0 and b % 2 == 0
# គូយ៉ាងហោចមួយ	a % 2 == 0 or b % 2 == 0
# ចំណុចត្រូវចាំ
# = គឺកំណត់តម្លៃ ចំណែក == គឺប្រៀបធៀប
# input() ផ្តល់តម្លៃជា string ជានិច្ច ដូច្នេះពេលគណនាលេខត្រូវប្រើ int()៖
# n = int(input("បញ្ចូលលេខ: "))
# if n % 2 == 0:
#     print("លេខគូ")


# if age < 20:
# print("Youth discount")

# age=22
# if age < 20:
#     print("A")
# print("B")


# 1. បញ្ចុះតម្លៃយុវជន
# age = int(input("អាយុ: "))
# if age < 20:
#     print("Youth discount")

# 2. គោលដៅជំហាន
# steps = int(input("ចំនួនជំហាន: "))
# if steps >= 1000:
#     print("Achieved the goal")

# 3. ពិនិត្យ password
# password = input("Password: ")
# if password != "python123":
#     print("Wrong password")
# else:
#     print("Wrong password")

# 4. អាហារូបករណ៍
# score = int(input("ពិន្ទុ: "))
# if score >= 90:
#     print("ជាប់")
#     print("បានអាហារូបករណ៍")


#Modulo
# 5. លេខគូ
# n = int(input("លេខ: "))
# if n % 2 == 0:
#     print("លេខគូ")

# 6. ចែកដាច់នឹង 3 និង 5
# n = int(input("Enter number: "))
# if n % 3 == 0 and n % 5 == 0:
#     print("number /  3  and  5")


#Logical
# num = int(input("enter number"))
# if num <=100:
#     print("Valid")

# day = input("enter your day :")
# if day == "satueday" or day == "sunday":
#     print("day of")

# email = input("enter your email :")

# if "@" and ".com" in email:
#     print(email)

# name = input("Enter your :")
# if not name:
#     print("enter your name")
