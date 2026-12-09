# # PYTHON TUPLE – 60 PRACTICE PROGRAMS
# # Basic to Advanced
# # Solve each question using Python.

# # --------------------------------------------------
# # BASIC LEVEL (1–15)
# # --------------------------------------------------

# # 1. Create a tuple containing five integer values and print the tuple.

# # 2. Create a tuple containing your name, age, city, and course. Print each element separately.

# # 3. Create a tuple containing 10 numbers and display the total number of elements using len().

# # 4. Create a tuple of integers and find the largest element using max().

# # 5. Create a tuple of integers and find the smallest element using min().

# # 6. Create a tuple of numbers and calculate their sum using sum().

# # 7. Create a tuple containing duplicate values and count how many times a particular value appears using count().

# # 8. Create a tuple of numbers and find the index of a particular element using index().

# # 9. Create a tuple containing five elements and print its first, third, and last elements using indexing.

# # 10. Create a tuple containing 10 numbers and print the first five elements using slicing.

# # 11. Create a tuple of numbers and display its elements in reverse order using slicing.

# # 12. Create a tuple of numbers and print every second element using slicing.

# # 13. Create a tuple containing five fruits and check whether "Mango" exists using the in operator.

# # 14. Create a tuple containing numbers and check whether 100 does not exist using the not in operator.

# # 15. Create a tuple containing integers and display the tuple's data type using type().

# 16. Create a tuple containing positive and negative integers. Display the absolute value of each element using abs().

# 17. Create a tuple containing decimal numbers and round each number to two decimal places using round().

# 18. Create a tuple of integers and sort the elements in ascending order using sorted().

# 19. Create a tuple of integers and sort the elements in descending order using sorted() and reverse=True.

# 20. Create a tuple containing numbers and check whether any element is non-zero using any().

# 21. Create a tuple containing only non-zero values and verify the result using all().

# 22. Create a tuple containing zero and non-zero values. Compare the results of any() and all().

# 23. Convert a list of integers into a tuple using tuple().

# 24. Convert a string into a tuple containing individual characters using tuple().

# 25. Convert range(1, 21) into a tuple and display the result.

# 26. Create a tuple containing numbers and use enumerate() to display each element with its index.

# 27. Create a tuple containing five numbers and display the elements in reverse order using reversed().

# 28. Create an iterator from a tuple using iter() and retrieve its first three elements using next().

# 29. Create a tuple containing numbers and convert it into a list using list(). Append a new number to the list and display both collections.

# 30. Create a tuple containing repeated numbers, convert it into a set using set(), and display the unique values.


# # --------------------------------------------------
# # TUPLE METHODS AND OPERATIONS (31–40)
# # --------------------------------------------------

# 31. Create a tuple containing repeated numbers and count the occurrences of every distinct number using count().

# 32. Create a tuple containing repeated values and find the index of the first occurrence of a given value using index().

# 33. Create a tuple containing numbers and find the index of a value only within a specified search range using index(value, start, stop).

# 34. Create two tuples and combine them using the concatenation operator (+).

# 35. Create a tuple containing three elements and repeat it four times using the repetition operator (*).

# 36. Create two tuples of numbers and compare them using ==, !=, <, and >.

# 37. Create a tuple containing numbers and use a for loop to print each element on a separate line.

# 38. Create a tuple containing 10 numbers and use a while loop to print each element using indexing.

# 39. Create a tuple of integers and count how many elements are even and how many are odd.

# 40. Create a tuple of numbers and calculate the average using sum() and len().



# 41. Create a tuple containing a student's name, age, and marks. Unpack the values into separate variables and print them.

# 42. Create a tuple of five numbers and unpack the first, middle, and last values using extended unpacking with *.

# 43. Create a nested tuple containing three students and their marks. Display each student's name and marks separately.

# 44. Create a nested tuple containing three employees. Each employee should have an ID, name, and salary. Display all employee details.

# 45. Create a tuple containing three tuples of numbers. Access and print a specific element from each inner tuple.

# # 46. Create two tuples containing student names and marks. Combine corresponding values using zip().

# # 47. Create a tuple of numbers and use zip() to combine each number with its square.

# # 48. Create a nested tuple of student names and marks. Sort the students according to their marks using sorted() and a key function.


# # --------------------------------------------------
# # MAP, FILTER AND OTHER FUNCTIONS (49–55)
# # --------------------------------------------------

# # 49. Create a tuple of integers and use map() with a lambda function to generate a tuple containing the square of every number.

# # 50. Create a tuple of integers and use map() to convert every number into a string.

# # 51. Create a tuple of numbers and use filter() with a lambda function to select only even numbers.

# # 52. Create a tuple of integers and use filter() to select numbers greater than 50.

# # 53. Create a tuple of integers and use map() to multiply each number by 10, then use filter() to retain only results greater than 100.

# # 54. Create two tuples containing numbers and use zip() to calculate the sum of corresponding elements.

# # 55. Create a tuple containing numbers and use enumerate() with a starting index of 1 to display numbered elements.


# # --------------------------------------------------
# # ADVANCED AND LOGICAL PROGRAMS (56–60)
# # --------------------------------------------------

# # 56. Create a tuple of numbers and find the second-largest distinct value without using max() twice.

# # 57. Create a tuple containing integers and count the frequency of each distinct value without using a dictionary.

# # 58. Create a tuple of student marks and display the highest mark, lowest mark, total, average, and sorted marks.

# # 59. Create a nested tuple of products containing product name, price, and quantity. Calculate the total value of each product and display the product with the highest total value.

# # 60. Create a tuple containing integers and produce a new tuple containing only unique elements while preserving their original order. Do not modify the original tuple.


# # 1. Create a tuple containing five integer values and print
# #    the tuple.

# print("\n--- Program 1 ---")
# numbers = (10, 20, 30, 40, 50)
# print("Tuple:", numbers)

# # Output:
# # Tuple: (10, 20, 30, 40, 50)


# # 2. Create a tuple containing your name, age, city, and
# #    course. Print each element separately.

# print("\n--- Program 2 ---")
# student = ("Rahul", 20, "Ahmedabad", "Python")

# print("Name:", student[0])
# print("Age:", student[1])
# print("City:", student[2])
# print("Course:", student[3])

# # Output:
# # Name: Rahul
# # Age: 20
# # City: Ahmedabad
# # Course: Python


# # 3. Create a tuple containing 10 numbers and display the
# #    total number of elements using len().

# print("\n--- Program 3 ---")
# numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
# print("Total elements:", len(numbers))

# # Output:
# # Total elements: 10


# # 4. Create a tuple of integers and find the largest element
# #    using max().

# print("\n--- Program 4 ---")
# numbers = (45, 12, 89, 34, 67)
# print("Largest element:", max(numbers))

# # Output:
# # Largest element: 89


# # 5. Create a tuple of integers and find the smallest element
# #    using min().

# print("\n--- Program 5 ---")
# numbers = (45, 12, 89, 34, 67)
# print("Smallest element:", min(numbers))

# # Output:
# # Smallest element: 12


# # 6. Create a tuple of numbers and calculate their sum
# #    using sum().

# print("\n--- Program 6 ---")
# numbers = (10, 20, 30, 40, 50)
# print("Sum:", sum(numbers))

# # Output:
# # Sum: 150


# # 7. Create a tuple containing duplicate values and count
# #    how many times a particular value appears using count().

# print("\n--- Program 7 ---")
# numbers = (10, 20, 10, 30, 10, 40, 20)
# print("10 appears:", numbers.count(10), "times")

# # Output:
# # 10 appears: 3 times


# # 8. Create a tuple of numbers and find the index of a
# #    particular element using index().

# print("\n--- Program 8 ---")
# numbers = (10, 20, 30, 40, 50)
# print("Index of 30:", numbers.index(30))

# # Output:
# # Index of 30: 2


# # 9. Create a tuple containing five elements and print its
# #    first, third, and last elements using indexing.

# print("\n--- Program 9 ---")
# fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")

# print("First element:", fruits[0])
# print("Third element:", fruits[2])
# print("Last element:", fruits[-1])

# # Output:
# # First element: Apple
# # Third element: Mango
# # Last element: Grapes


# # 10. Create a tuple containing 10 numbers and print the
# #     first five elements using slicing.

# print("\n--- Program 10 ---")
# numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
# print("First five:", numbers[:5])

# # Output:
# # First five: (10, 20, 30, 40, 50)


# # 11. Create a tuple of numbers and display its elements
# #     in reverse order using slicing.

# print("\n--- Program 11 ---")
# numbers = (10, 20, 30, 40, 50)
# print("Reversed tuple:", numbers[::-1])

# # Output:
# # Reversed tuple: (50, 40, 30, 20, 10)


# # 12. Create a tuple of numbers and print every second
# #     element using slicing.

# print("\n--- Program 12 ---")
# numbers = (10, 20, 30, 40, 50, 60, 70, 80)
# print("Every second element:", numbers[::2])

# # Output:
# # Every second element: (10, 30, 50, 70)


# # 13. Create a tuple containing five fruits and check
# #     whether "Mango" exists using the in operator.

# print("\n--- Program 13 ---")
# fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")
# print("Mango exists:", "Mango" in fruits)

# # Output:
# # Mango exists: True


# # 14. Create a tuple containing numbers and check whether
# #     100 does not exist using the not in operator.

# print("\n--- Program 14 ---")
# numbers = (10, 20, 30, 40, 50)
# print("100 does not exist:", 100 not in numbers)

# # Output:
# # 100 does not exist: True


# # 15. Create a tuple containing integers and display the
# #     tuple's data type using type().

# print("\n--- Program 15 ---")
# numbers = (10, 20, 30, 40, 50)
# print("Data type:", type(numbers))

# # Output:
# # Data type: <class 'tuple'>


# # 16. Create a tuple containing positive and negative
# #     integers. Display the absolute value of each element
# #     using abs().

# print("\n--- Program 16 ---")
# numbers = (-10, 20, -30, 40, -50)

# for number in numbers:
#     print(abs(number))

# # Output:
# # 10
# # 20
# # 30
# # 40
# # 50


# # 17. Create a tuple containing decimal numbers and round
# #     each number to two decimal places using round().

# print("\n--- Program 17 ---")
# numbers = (12.3456, 23.4567, 34.5678, 45.6789)

# for number in numbers:
#     print(round(number, 2))

# # Output:
# # 12.35
# # 23.46
# # 34.57
# # 45.68


# # 18. Create a tuple of integers and sort the elements in
# #     ascending order using sorted().

# print("\n--- Program 18 ---")
# numbers = (50, 10, 40, 20, 30)
# result = sorted(numbers)

# print("Ascending order:", result)

# # Output:
# # Ascending order: [10, 20, 30, 40, 50]


# # 19. Create a tuple of integers and sort the elements in
# #     descending order using sorted() and reverse=True.

# print("\n--- Program 19 ---")
# numbers = (50, 10, 40, 20, 30)
# result = sorted(numbers, reverse=True)

# print("Descending order:", result)

# # Output:
# # Descending order: [50, 40, 30, 20, 10]


# # 20. Create a tuple containing numbers and check whether
# #     any element is non-zero using any().

# print("\n--- Program 20 ---")
numbers = (0, 0, 0, 0)

print("Any non-zero value:", any(numbers))

# Output:
# Any non-zero value: True


# # 21. Create a tuple containing only non-zero values and
# #     verify the result using all().

# print("\n--- Program 21 ---")
# numbers = (10, 20, 30, 40)

# print("All values are non-zero:", all(numbers))

# # Output:
# # All values are non-zero: True


# # 22. Create a tuple containing zero and non-zero values.
# #     Compare the results of any() and all().

# print("\n--- Program 22 ---")
# numbers = (10, 0, 30, 40)

# print("Result of any():", any(numbers))
# print("Result of all():", all(numbers))

# # Output:
# # Result of any(): True
# # Result of all(): False


# # 23. Convert a list of integers into a tuple using tuple().

# print("\n--- Program 23 ---")
# numbers_list = [10, 20, 30, 40, 50]
# numbers_tuple = tuple(numbers_list)

# print("List:", numbers_list)
# print("Tuple:", numbers_tuple)

# # Output:
# # List: [10, 20, 30, 40, 50]
# # Tuple: (10, 20, 30, 40, 50)


# # 24. Convert a string into a tuple containing individual
# #     characters using tuple().

# print("\n--- Program 24 ---")
# word = "PYTHON"
# characters = tuple(word)

# print("Character tuple:", characters)

# # Output:
# # Character tuple: ('P', 'Y', 'T', 'H', 'O', 'N')


# # 25. Convert range(1, 21) into a tuple and display
# #     the result.

# print("\n--- Program 25 ---")
# numbers = tuple(range(1, 21))

# print(numbers)

# # Output:
# # (1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
# #  11, 12, 13, 14, 15, 16, 17, 18, 19, 20)


# # 26. Create a tuple containing numbers and use enumerate()
# #     to display each element with its index.

# print("\n--- Program 26 ---")
# numbers = (10, 20, 30, 40, 50)

# for index, value in enumerate(numbers):
#     print("Index:", index, "Value:", value)

# # Output:
# # Index: 0 Value: 10
# # Index: 1 Value: 20
# # Index: 2 Value: 30
# # Index: 3 Value: 40
# # Index: 4 Value: 50


# # 27. Create a tuple containing five numbers and display
# #     the elements in reverse order using reversed().

# print("\n--- Program 27 ---")
# numbers = (10, 20, 30, 40, 50)
# result = tuple(reversed(numbers))

# print("Reversed tuple:", result)

# # Output:
# # Reversed tuple: (50, 40, 30, 20, 10)


# # 28. Create an iterator from a tuple using iter() and
# #     retrieve its first three elements using next().

# print("\n--- Program 28 ---")
numbers = (10, 20, 30, 40, 50)
iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

# # Output:
# # 10
# # 20
# # 30


# # 29. Create a tuple containing numbers and convert it into
# #     a list using list(). Append a new number and display
# #     both collections.

# print("\n--- Program 29 ---")
# numbers_tuple = (10, 20, 30, 40)
# numbers_list = list(numbers_tuple)

# numbers_list.append(50)

# print("Original tuple:", numbers_tuple)
# print("Modified list:", numbers_list)

# # Output:
# # Original tuple: (10, 20, 30, 40)
# # Modified list: [10, 20, 30, 40, 50]


# # 30. Create a tuple containing repeated numbers, convert
# #     it into a set using set(), and display unique values.

# print("\n--- Program 30 ---")
# numbers = (10, 20, 10, 30, 20, 40, 30)
# unique_numbers = set(numbers)

# print("Unique values:", sorted(unique_numbers))

# # Output:
# # Unique values: [10, 20, 30, 40]

# # 31. Create a tuple containing repeated numbers and count
# #     the occurrences of every distinct number using count().

# print("\n--- Program 31 ---")
# numbers = (10, 20, 10, 30, 20, 10, 40)

# for number in sorted(set(numbers)):
#     print(number, "appears", numbers.count(number), "times")

# # Output:
# # 10 appears 3 times
# # 20 appears 2 times
# # 30 appears 1 times
# # 40 appears 1 times


# # 32. Create a tuple containing repeated values and find
# #     the index of the first occurrence of a given value
# #     using index().

# print("\n--- Program 32 ---")
# numbers = (10, 20, 30, 20, 40, 20)

# print("First index of 20:", numbers.index(20))

# # Output:
# # First index of 20: 1


# # 33. Create a tuple containing numbers and find the index
# #     of a value only within a specified search range
# #     using index(value, start, stop).

# print("\n--- Program 33 ---")
# numbers = (10, 20, 30, 20, 40, 20, 50)

# # Search from index 2 up to, but not including, index 6.
# print("Index of 20:", numbers.index(20, 2, 6))

# # Output:
# # Index of 20: 3


# # 34. Create two tuples and combine them using +.

# print("\n--- Program 34 ---")
# tuple1 = (10, 20, 30)
# tuple2 = (40, 50, 60)

# result = tuple1 + tuple2

# print("Combined tuple:", result)

# # Output:
# # Combined tuple: (10, 20, 30, 40, 50, 60)


# # 35. Create a tuple containing three elements and repeat
# #     it four times using *.

# print("\n--- Program 35 ---")
# numbers = (10, 20, 30)
# result = numbers * 4

# print("Repeated tuple:", result)

# # Output:
# # Repeated tuple: (10, 20, 30, 10, 20, 30,
# #                  10, 20, 30, 10, 20, 30)


# # 36. Create two tuples of numbers and compare them using
# #     ==, !=, <, and >.

# print("\n--- Program 36 ---")
# tuple1 = (10, 20, 30)
# tuple2 = (10, 25, 30)

# print("Equal:", tuple1 == tuple2)
# print("Not equal:", tuple1 != tuple2)
# print("Tuple1 less than tuple2:", tuple1 < tuple2)
# print("Tuple1 greater than tuple2:", tuple1 > tuple2)

# # Output:
# # Equal: False
# # Not equal: True
# # Tuple1 less than tuple2: True
# # Tuple1 greater than tuple2: False


# # 37. Create a tuple containing numbers and use a for loop
# #     to print each element on a separate line.

# print("\n--- Program 37 ---")
# numbers = (10, 20, 30, 40, 50)

# for number in numbers:
#     print(number)

# # Output:
# # 10
# # 20
# # 30
# # 40
# # 50


# # 38. Create a tuple containing 10 numbers and use a while
# #     loop to print each element using indexing.

# print("\n--- Program 38 ---")
# numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)

# index = 0

# while index < len(numbers):
#     print(numbers[index])
#     index += 1

# # Output:
# # 10
# # 20
# # 30
# # 40
# # 50
# # 60
# # 70
# # 80
# # 90
# # 100


# # 39. Create a tuple of integers and count how many
# #     elements are even and how many are odd.

# print("\n--- Program 39 ---")
# numbers = (10, 15, 20, 25, 30, 35, 40)

# even_count = 0
# odd_count = 0

# for number in numbers:
#     if number % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1

# print("Even numbers:", even_count)
# print("Odd numbers:", odd_count)

# # Output:
# # Even numbers: 4
# # Odd numbers: 3


# # 40. Create a tuple of numbers and calculate the average
# #     using sum() and len().

# print("\n--- Program 40 ---")
# numbers = (10, 20, 30, 40, 50)

# average = sum(numbers) / len(numbers)

# print("Average:", average)

# # Output:
# # Average: 30.0

# # 41. Create a tuple containing a student's name, age,
# #     and marks. Unpack the values into separate variables.

# print("\n--- Program 41 ---")
# student = ("Amit", 18, 85)

# name, age, marks = student

# print("Name:", name)
# print("Age:", age)
# print("Marks:", marks)

# # Output:
# # Name: Amit
# # Age: 18
# # Marks: 85


# # 42. Create a tuple of five numbers and unpack the first,
# #     middle, and last values using extended unpacking
# #     with *.

# print("\n--- Program 42 ---")
# numbers = (10, 20, 30, 40, 50)

# first, *middle, last = numbers

# print("First:", first)
# print("Middle values:", middle)
# print("Middle element:", middle[len(middle) // 2])
# print("Last:", last)

# # Output:
# # First: 10
# # Middle values: [20, 30, 40]
# # Middle element: 30
# # Last: 50


# # 43. Create a nested tuple containing three students and
# #     their marks. Display each student's name and marks.

# print("\n--- Program 43 ---")
# students = (
#     ("Amit", 85),
#     ("Neha", 90),
#     ("Raj", 78)
# )

# for student in students:
#     print("Name:", student[0], "Marks:", student[1])

# # Output:
# # Name: Amit Marks: 85
# # Name: Neha Marks: 90
# # Name: Raj Marks: 78


# # 44. Create a nested tuple containing three employees.
# #     Each employee has an ID, name, and salary.
# #     Display all employee details.

# print("\n--- Program 44 ---")
# employees = (
#     (101, "Amit", 25000),
#     (102, "Neha", 30000),
#     (103, "Raj", 28000)
# )

# for employee_id, name, salary in employees:
#     print("ID:", employee_id)
#     print("Name:", name)
#     print("Salary:", salary)
#     print()

# # Output:
# # ID: 101
# # Name: Amit
# # Salary: 25000
# #
# # ID: 102
# # Name: Neha
# # Salary: 30000
# #
# # ID: 103
# # Name: Raj
# # Salary: 28000


# 45. Create a tuple containing three tuples of numbers.
#     Access and print a specific element from each inner
#     tuple.

# print("\n--- Program 45 ---")
# numbers = (
#     (10, 20, 30),
#     (40, 50, 60),
#     (70, 80, 90)
# )

# print("First inner tuple:", numbers[0][1])
# print("Second inner tuple:", numbers[1][1])
# print("Third inner tuple:", numbers[2][1])

# # Output:
# # First inner tuple: 20
# # Second inner tuple: 50
# # Third inner tuple: 80


# 46. Create two tuples containing student names and marks.
#     Combine corresponding values using zip().

# print("\n--- Program 46 ---")
# names = ("Amit", "Neha", "Raj")
# marks = (85, 90, 78)

# result = tuple(zip(names, marks))

# print("Students and marks:", result)

# # Output:
# # Students and marks: (('Amit', 85), ('Neha', 90), ('Raj', 78))


# 47. Create a tuple of numbers and use zip() to combine
#     each number with its square.

# print("\n--- Program 47 ---")
# numbers = (1, 2, 3, 4, 5)
# squares = tuple(map(lambda number: number ** 2, numbers))

# result = tuple(zip(numbers, squares))

# print("Numbers and squares:", result)

# # Output:
# # Numbers and squares:
# # ((1, 1), (2, 4), (3, 9), (4, 16), (5, 25))


# 48. Create a nested tuple of student names and marks.
#     Sort the students according to their marks using
#     sorted() and a key function.

# print("\n--- Program 48 ---")
# students = (
#     ("Amit", 85),
#     ("Neha", 95),
#     ("Raj", 70),
#     ("Priya", 88)
# ) 

# # Sort using the marks stored at index 1.
# result = tuple(sorted(students, key=lambda student: student[1]))

# print("Students sorted by marks:", result)

# # Output:
# # Students sorted by marks:
# # (('Raj', 70), ('Amit', 85), ('Priya', 88), ('Neha', 95))
# Convert tuple into a list.

# result = list(students)

# Sort  marks
# for i in range(len(result)):
#     for j in range(len(result) - 1 - i):
#         if result[j][1] > result[j + 1][1]:
#             result[j], result[j + 1] = result[j + 1], result[j]

#  sorted list into a tuple.
# result = tuple(result)

# print("Students sorted by marks:", result)

    # 49. Create a tuple of integers and use map() with a
    #     lambda function to generate a tuple of squares.

# print("\n--- Program 49 ---")
# numbers = (1, 2, 3, 4, 5)

# squares = tuple(map(lambda number: number ** 2, numbers))

# print("Squares:", squares)

# # Output:
# # Squares: (1, 4, 9, 16, 25)


# 50. Create a tuple of integers and use map() to convert
#     every number into a string.

# print("\n--- Program 50 ---")
# numbers = (10, 20, 30, 40, 50)

# result = tuple(map(str, numbers))

# print("String tuple:", result)

# # Output:
# # String tuple: ('10', '20', '30', '40', '50')


# 51. Create a tuple of numbers and use filter() with a
#     lambda function to select only even numbers.

# print("\n--- Program 51 ---")
# numbers = (10, 15, 20, 25, 30, 35, 40)

# even_numbers = tuple(
#     filter(lambda number: number % 2 == 0, numbers)
# )

# print("Even numbers:", even_numbers)

# # Output:
# # Even numbers: (10, 20, 30, 40)


# 52. Create a tuple of integers and use filter() to select
#     numbers greater than 50.

# print("\n--- Program 52 ---")
# numbers = (20, 40, 60, 80, 100, 30, 70)

# result = tuple(
#     filter(lambda number: number > 50, numbers)
# )

# print("Numbers greater than 50:", result)

# # Output:
# # Numbers greater than 50: (60, 80, 100, 70)


# 53. Create a tuple of integers and use map() to multiply
#     each number by 10. Then use filter() to retain only
#     results greater than 100.

# print("\n--- Program 53 ---")
# numbers = (5, 10, 15, 20, 25)

# multiplied = tuple(map(lambda number: number * 10, numbers))

# result = tuple(
#     filter(lambda number: number > 100, multiplied)
# )

# print("After multiplying by 10:", multiplied)
# print("Results greater than 100:", result)

# # Output:
# # After multiplying by 10: (50, 100, 150, 200, 250)
# # Results greater than 100: (150, 200, 250)


# # 54. Create two tuples containing numbers and use zip()
# #     to calculate the sum of corresponding elements.

# print("\n--- Program 54 ---")
# tuple1 = (10, 20, 30, 40)
# tuple2 = (1, 2, 3, 4)

# result = tuple(
#     first + second
#     for first, second in zip(tuple1, tuple2)
# )

# print("Corresponding sums:", result)

# # Output:
# # Corresponding sums: (11, 22, 33, 44)


# 55. Create a tuple containing numbers and use enumerate()
#     with a starting index of 1 to display numbered elements.

print("\n--- Program 55 ---")
numbers = (10, 20, 30, 40, 50)

for index, number in enumerate(numbers, start=1):
    print(index, ":", number)

# # Output:
# # 1 : 10
# # 2 : 20
# # 3 : 30
# # 4 : 40
# # 5 : 50


# 56. Create a tuple of numbers and find the second-largest
#     distinct value without using max() twice.

# print("\n--- Program 56 ---")
# numbers = (10, 50, 30, 50, 40, 20, 40)

# # set() removes duplicates; sorted() arranges values.
# unique_numbers = sorted(set(numbers))

# if len(unique_numbers) >= 2:
#     second_largest = unique_numbers[-2]
#     print("Second-largest distinct value:", second_largest)
# else:
#     print("A second-largest distinct value does not exist.")

# # Output:
# # Second-largest distinct value: 40


# 57. Create a tuple containing integers and count the
#     frequency of each distinct value without using
#     a dictionary.

# print("\n--- Program 57 ---")
# numbers = (10, 20, 10, 30, 20, 10, 40, 30)

# # Store values already counted in a separate tuple.
# counted = ()

# for number in numbers:
#     if number not in counted:
#         frequency = numbers.count(number)

#         print(number, "appears", frequency, "times")

#         # Tuples cannot be modified, so create a new tuple.
#         counted = counted + (number,)

# # Output:
# # 10 appears 3 times
# # 20 appears 2 times
# # 30 appears 2 times
# # 40 appears 1 times


# 58. Create a tuple of student marks and display the
#     highest mark, lowest mark, total, average, and
#     sorted marks.

# print("\n--- Program 58 ---")
# marks = (78, 92, 65, 88, 95, 72)

# print("Highest mark:", max(marks))
# print("Lowest mark:", min(marks))
# print("Total marks:", sum(marks))
# print("Average marks:", sum(marks) / len(marks))
# print("Sorted marks:", tuple(sorted(marks)))

# # Output:
# # Highest mark: 95
# # Lowest mark: 65
# # Total marks: 490
# # Average marks: 81.66666666666667
# # Sorted marks: (65, 72, 78, 88, 92, 95)


# 59. Create a nested tuple of products containing product
#     name, price, and quantity. Calculate the total value
#     of each product and display the product with the
#     highest total value.

print("\n--- Program 59 ---")
products = (
    ("Laptop", 50000, 2),
    ("Mouse", 500, 10),
    ("Keyboard", 1500, 5),
    ("Monitor", 12000, 3)
)

# highest_product = None
# highest_value = 0

# for name, price, quantity in products:
#     total_value = price * quantity

#     print(name, "Total value:", total_value)

#     if total_value > highest_value:
#         highest_value = total_value
#         highest_product = name

# print("Product with highest total value:", highest_product)
# print("Highest total value:", highest_value)

# # Output:
# # Laptop Total value: 100000
# # Mouse Total value: 5000
# # Keyboard Total value: 7500
# # Monitor Total value: 36000
# # Product with highest total value: Laptop
# # Highest total value: 100000


# 60. Create a tuple containing integers and produce a new
#     tuple containing only unique elements while preserving
#     their original order. Do not modify the original tuple.

# print("\n--- Program 60 ---")
# numbers = (10, 20, 10, 30, 20, 40, 30, 50, 10)

# unique_numbers = ()

# for number in numbers:
#     # Add the value only if it is not already present.
#     if number not in unique_numbers:
#         unique_numbers = unique_numbers + (number,)

# print("Original tuple:", numbers)
# print("Unique tuple:", unique_numbers)

# # Output:
# # Original tuple: (10, 20, 10, 30, 20, 40, 30, 50, 10)
# # Unique tuple: (10, 20, 30, 40, 50)

