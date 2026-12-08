# ១. if-else: ជ្រើសរើសពីរផ្លូវ
# ប្រើពេលលទ្ធផលទាំងពីរមិនអាចកើតឡើងព្រមគ្នា (mutually exclusive)
# num = int(input("បញ្ចូលលេខ: "))
# if num % 2 == 0:
#     print("លេខគូ")
# else:
#     print("លេខសេស")



# ២. Nested Condition: if នៅក្នុង if
# num = int(input("Enter number : "))
# if num >= 0:
#     if num == 0:
#         print("សូន្យ")
#     else:
#         print("វិជ្ជមាន")
# else:
#     print("អវិជ្ជមាន")


# ៣. if-elif-else: ជ្រើសរើសច្រើនផ្លូវ
# Python ពិនិត្យពីលើចុះក្រោម ពេលជួបលក្ខខណ្ឌពិតដំបូង វារំលងលក្ខខណ្ឌដែលនៅសល់។
# score = int(input("Enter score: "))
# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# elif score >= 60:
#     grade = "D"
# elif score >= 50:
#     grade = "E"
# else:
#     grade = "F"
# print(grade)  


# print("1.ប៉ោម  2.ចេក  3.ក្រូច  4.ស្វាយ")
# choice = input("ជ្រើសរើសលេខ: ")
# qty = int(input("ចំនួន: "))

# if choice == "1":
#     fruit, price = "ប៉ោម", 5000
# elif choice == "2":
#     fruit, price = "ចេក", 2000
# elif choice == "3":
#     fruit, price = "ក្រូច", 3000
# else:
#     fruit, price = "ស្វាយ", 4000   # លេខក្រៅពី 1-3

# total = price * qty
# print(fruit, "សរុប:", total)
# money = int(input("បញ្ចូលប្រាក់: "))

# if money < total:
#     print("លុយមិនគ្រប់គ្រាន់")
# else:
#     print("ប្រាក់អាប់:", money - total)


# user_id = input("ID: ")
# password = input("Password: ")

# if user_id == "ilovepython" and password == "mypass1234":
#     print("Welcome")
# elif user_id != "ilovepython":
#     print("No ID found")
# else:
#     print("ពាក្យសម្ងាត់មិនត្រឹមត្រូវ")


email = input("Enter your email: ").strip()
password = input("Enter your password: ")

if not ("@" in email and email.endswith(".com")):
    print("Invalid email")
elif len(password) != 8:
    print("Password must be exactly 8 characters")
elif not (password.isascii() and password.isalnum()):
    print("Use only English letters and numbers")
elif password.isalpha():
    print("Password needs at least one number")
elif password.isdigit():
    print("Password needs at least one letter")
else:
    print("Email and password are valid")
    print("Email:", email,)
    print("password")