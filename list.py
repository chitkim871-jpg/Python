#(List) គឺជាប្រភេទទិន្នន័យដែលផ្ទុកតម្លៃច្រើនក្នុងអថេរតែមួយ ដោយរក្សាលំដាប់ និងអាចកែប្រែបាន។ វាសរសេរក្នុងសញ្ញា [ ]។

#Indexing (list) គឺការយកធាតុមួយតាមទីតាំង ដោយចាប់ផ្ដើមរាប់ពី 0។
# nums = [10, 20, 30, 40, 50]
# print(nums[0])    # 10  (ធាតុទី១)
# print(nums[-1])   # 50  (ធាតុចុងក្រោយ)
# #Slicing (ការកាត់យកមួយផ្នែក) មានទម្រង់ list[start:stop:step] ដោយមិនរាប់បញ្ចូល stop ទេ។
# print(nums[1:4])
# print(nums[:5])
# print(nums[::2])

# #Built-in functions
# len(nums)  # 5    ចំនួនធាតុ
# max(nums)  # 50   តម្លៃធំបំផុត
# min(nums)  # 10   តម្លៃតូចបំផុត
# sum(nums)  # 150  ផលបូក

# វិធីសាស្ត្ររបស់លីស (List methods)

# វិធីសាស្ត្រ	មុខងារ
# append(x)	បន្ថែម x នៅខាងចុង
# insert(i, x)	បញ្ចូល x នៅទីតាំង i
# remove(x)	លុបតម្លៃ x ដែលជួបមុនគេ
# pop(i)	លុប ហើយបញ្ជូនធាតុនោះមកវិញ
# sort()	តម្រៀបពីតូចទៅធំ


#ការភ្ជាប់ និងសមាជិកភាព

# python
# print([1, 2] + [3, 4])  # [1, 2, 3, 4]
# print(20 in nums)       # True
# print(99 not in nums)   # True


#Methods
# [1, 2] + [3]     # [1, 2, 3]
# 3 in [1, 2, 3]   # True

# n = [10, 20, 30]
# n.append(40)           # [10, 20, 30, 40]
# n.extend([50, 60])     # [10, 20, 30, 40, 50, 60]
# n.insert(1, 15)        # [10, 15, 20, 30, 40, 50, 60]
# n.remove(15)           # លុបតាម "តម្លៃ"
# n.pop()                # លុបធាតុចុងក្រោយ ហើយត្រឡប់ 60
# del n[3]               # លុបតាម "index" -> [10, 20, 30, 50]
# n.sort(reverse=True)   # [50, 30, 20, 10]
# n.reverse()            # [10, 20, 30, 50]
# n.index(30)            # 2  រកទីតាំង
# n.count(30)            # 1  រាប់ចំនួនដង


#append ខុសពី extend
# x = [1, 2]
# x.append([3, 4])   # [1, 2, [3, 4]]
# y = [1, 2]
# y.extend([3, 4])   # [1, 2, 3, 4]
# print(x)
# print(y)

# ១. Built-in Functions
# python
# a = [30, 10, 50, 20, 10]
# Function	មុខងារ	                លទ្ធផល
# len(a)	រាប់ចំនួនធាតុ	            5
# max(a)	តម្លៃធំបំផុត	            50
# min(a)	តម្លៃតូចបំផុត	            10
# sum(a)	ផលបូក	120
# sorted(a)	បង្កើតលីសថ្មីដែលតម្រៀបរួច	[10, 10, 20, 30, 50]
# any(a)	មានយ៉ាងតិចមួយពិត?	    True
# all(a)	ពិតទាំងអស់?	              True

# scores = [70, 85, 60, 90]
# scores.append(75)
# scores.remove(60)
# scores.sort(reverse=True)
# print(scores)






#example
fruits = ["apple", "banana", "mango"]
print(fruits)
print(fruits[0],fruits[2])
fruits.append("orange")
print(fruits)
fruits.remove("banana")
print(fruits)
print(len(fruits))

numbers = [5,2,9,1,7]
max_number = max(numbers)
print(max_number)
min_number = min(numbers)
print(min_number)
total_sum_number = sum(numbers)
print(total_sum_number)
numbers.sort(reverse=True)
print(numbers)
numbers.sort()
print(numbers)
three_num = numbers[:3]
three_num.sort(reverse=True)
print(three_num)
list_number = [1,2,3,4,5,6,7,8,9,10]
even = [n for n in list_number if n % 2 == 0]
print(even)
new_list = [80,90,75,60,95]
average = sum(new_list) / len(new_list)
print(average)
student = []
for i in range(3):
    student.append(input("enter student name : "))
print(student)