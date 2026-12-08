#Boolean Data Type
# Boolean គឺជាប្រភេទទិន្នន័យដែលមានតម្លៃតែ 2 ប៉ុណ្ណោះ៖
# - True = ពិត
# - False = មិនពិត
# is_student = True
# is_teacher = False

# print(is_student)
# print(is_teacher)

#Type Conversion to Boolean ការបំប្លែងប្រភេទទិន្នន័យផ្សេងៗទៅជា Boolean ដោយប្រើ bool()
# print(bool(1))       # True
# print(bool(0))       # False
# print(bool("Hello")) # True
# print(bool(""))      # False
# print(bool(100))     # True
# print(bool(None))    # False


# a = 10
# b = 5

# 2. Comparison Operators (ប្រៀបធៀប)
# សញ្ញា	ន័យ
# == / !=	ស្មើ / មិនស្មើ
# > / <	ធំជាង / តូចជាង
# >= / <=	ធំជាងឬស្មើ / តូចជាងឬស្មើ

# print(a > b)   # True
# print(a < b)   # False
# print(a == b)  # False
# print(a != b)  # True

# 3. Logical Operators (តក្កវិទ្យា)
# and៖ ពិត លុះត្រាតែទាំងពីរពិត
# or៖ ពិត បើយ៉ាងហោចណាស់មួយពិត
# not៖ បញ្ច្រាសតម្លៃ
#(year % 4 == 0 and year % 100 != 0) or year % 400 == 0

# 4. Identity Operator (is)
# == ពិនិត្យថា តម្លៃដូចគ្នាឬទេ
# is ពិនិត្យថា ជា object តែមួយក្នុង memory ឬទេ
# a = 100
# b = 100.0
# a == b   # True
# a is b   # False

