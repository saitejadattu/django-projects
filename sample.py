
# while num := int(input("enter a number:")) < 10:
#     print(f"number {num}")

# print("success")

# square = (lambda num: num * num)
# print(square(5))

# maximum = lambda *nums: max(nums)
# print(maximum(10, 20)) 

# is_even = lambda num: num % 2 == 0
# print(is_even(1))

# add_10 = lambda num: num + 10
# print(add_10(5))

# numbers = [1, 2, 3, 4, 5]
# squares = list(map(lambda num: num * num, numbers))
# print(squares) 

# numbers = [1, 2, 3, 4, 5, 6]
# evens = list(filter(lambda num: num % 2 == 0 , numbers))
# print(evens)

# names = ['alice', 'bob', 'charlie']
# upper_names = list(map(lambda string: string.upper() , names))
# print(upper_names)

# nums = [10, 55, 60, 45, 100]
# greater_50 = list(filter(lambda num: num >= 50 , nums))
# print(greater_50)

from functools import reduce

# nums = [1, 2, 3, 4]
# product = reduce(lambda num1, num2: num1 * num2, nums)
# print(product)

# nums = [10, 25, 5, 70, 40]
# # print(max(nums))
# largest = reduce(lambda num1, num2: max(num1, num2), nums)
# print(largest)

# students = [('Alice', 20), ('Bob', 18), ('Charlie', 22)]
# sorted_students = sorted(students, key=lambda std: std[1])
# print(sorted_students) 

# people = [{'name': 'Alice', 'age': 25},
#           {'name': 'Bob', 'age': 20},
#           {'name': 'Charlie', 'age': 30}]
# sorted_people = sorted(people, key=lambda std: std.get("age"))
# print(sorted_people)

# words = ['python', 'lambda', 'function']
# lengths = list(map(lambda str: len(str), words))
# print(lengths)

# words = ['apple', 'banana', 'cat']
# reversed_words = list(map(lambda str: str[::-1], words))
# print(reversed_words)

# names = ['Alice', 'Bob', 'Ankit', 'Charlie', 'Asha']
# names_a = list(filter(lambda str: "A" in str, names))
# print(names_a)
