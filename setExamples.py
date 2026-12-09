

# # 1. Create and print a set
# numbers = {10, 20, 30, 40, 50}

# print(numbers)


# # 2. Remove duplicate values automatically
# numbers = {10, 20, 10, 30, 20, 40}

# print(numbers)


# # 3. Find the length of a set
# numbers = {10, 20, 30, 40, 50}

# print("Length:", len(numbers))


# 4. Add one element using add()
# numbers = {10, 20, 30}

# numbers.add(40)

# print(numbers)


# 5. Add a duplicate element
# numbers = {10, 20, 30}

# numbers.add(20)

# print(numbers)


# 6. Add multiple elements using update()
# numbers = {10, 20, 30}

# numbers.update([40, 50, 60])

# print(numbers)


# # 7. Remove an element using remove()
# numbers = {10, 20, 30, 40}

# numbers.remove(20)

# print(numbers)


# 8. Remove an element using discard()
# numbers = {10, 20, 30, 40}

# numbers.discard(50)

# print(numbers)


# 9. Remove an arbitrary element using pop()
# numbers = {10, 20, 30, 40}

# removed = numbers.pop()

# print("Removed element:", removed)
# print("Remaining set:", numbers)


# 10. Remove all elements using clear()
# numbers = {10, 20, 30}

# numbers.clear()

# print(numbers)


# # 11. Check whether an element exists
# numbers = {10, 20, 30, 40}

# print(20 in numbers)
# print(50 in numbers)


# # 12. Find the union of two sets
# a = {10, 20, 30}
# b = {30, 40, 50}

# print(a.union(b))


# # 13. Find the intersection of two sets
# a = {10, 20, 30, 40}
# b = {30, 40, 50, 60}

# print(a.intersection(b))


# # 14. Find the difference between two sets
# a = {10, 20, 30, 40}
# b = {30, 40, 50}

# print(a.difference(b))


# # 15. Find the symmetric difference
# a = {10, 20, 30}
# b = {30, 40, 50}

# print(a.symmetric_difference(b))


# # 16. Check whether a set is a subset
# a = {10, 20}
# b = {10, 20, 30, 40}

# print(a.issubset(b))


# # 17. Check whether a set is a superset
# a = {10, 20, 30, 40}
# b = {10, 20}

# print(a.issuperset(b))


# # 18. Check whether two sets are disjoint
# a = {10, 20, 30}
# b = {40, 50, 60}

# print(a.isdisjoint(b))


# 19. Remove common elements using difference_update()
a = {10, 20, 30, 40}
b = {30, 40}

a.difference_update(b)

print(a)


# # 20. Find unique characters in a string
# name = "banana"

# characters = set(name)

# print("Unique characters:", characters)
# print("Total unique characters:", len(characters))


# 21. Create a set from a list
# numbers = [10, 20, 10, 30, 20, 40]

# result = set(numbers)

# print("Original list:", numbers)
# print("Unique values:", result)


# 22. Convert a set into a list
# numbers = {50, 10, 30, 20, 40}

# result = list(numbers)

# print("Set:", numbers)
# print("List:", result)


# 23. Copy a set using copy()
# original = {10, 20, 30, 40}

# copied = original.copy()

# print("Original:", original)
# print("Copied:", copied)


# 24. Find elements greater than 25
# numbers = {10, 20, 30, 40, 50, 60}

# result = {n for n in numbers if n > 25}

# print("Numbers greater than 25:", result)


# 25. Find even numbers in a set
# numbers = {11, 12, 13, 14, 15, 16, 17, 18}

# result = {n for n in numbers if n % 2 == 0}

# print("Even numbers:", result)


# 26. Find odd numbers in a set
# numbers = {11, 12, 13, 14, 15, 16, 17, 18}

# result = {n for n in numbers if n % 2 != 0}

# print("Odd numbers:", result)


# 27. Square every number in a set
# numbers = {2, 3, 4, 5, 6}

# result = {n ** 2 for n in numbers}

# print("Squared numbers:", result)


# 28. Find the sum of all elements
# numbers = {10, 20, 30, 40, 50}

# print("Sum:", sum(numbers))


# 29. Find the maximum and minimum values
# numbers = {45, 12, 78, 23, 90, 34}

# print("Maximum:", max(numbers))
# print("Minimum:", min(numbers))


# 30. Find common numbers among three sets
# a = {10, 20, 30, 40, 50}
# b = {20, 30, 50, 60}
# c = {10, 20, 30, 50, 70}

# result = a & b & c

# print("Common numbers:", result)


# 31. Find elements present in either set, but not both
# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}

# result = a ^ b

# print("Non-common elements:", result)


# 32. Check whether two sets are equal
# a = {10, 20, 30, 40}
# b = {40, 30, 20, 10}

# print("Are sets equal?", a == b)


# 33. Check whether two sets are different
# a = {10, 20, 30}
# b = {10, 20, 40}

# print("Are sets different?", a != b)


# 34. Find students enrolled in both courses
# python_students = {"Amit", "Neha", "Raj", "Priya"}
# java_students = {"Neha", "Raj", "Kiran", "Meera"}

# result = python_students.intersection(java_students)

# print("Students in both courses:", result)


# 35. Find students enrolled only in Python
# python_students = {"Amit", "Neha", "Raj", "Priya"}
# java_students = {"Neha", "Raj", "Kiran", "Meera"}

# result = python_students - java_students

# print("Python only:", result)


# 36. Find all students enrolled in either course
# python_students = {"Amit", "Neha", "Raj", "Priya"}
# java_students = {"Neha", "Raj", "Kiran", "Meera"}

# result = python_students | java_students

# print("All students:", result)


# 37. Find unique words in a sentence
# sentence = "python is easy and python is useful"

# words = set(sentence.split())

# print("Unique words:", words)
# print("Number of unique words:", len(words))


# 38. Find unique vowels in a word
# word = "education"

# vowels = {"a", "e", "i", "o", "u"}

# result = set(word) & vowels

# print("Vowels found:", result)
# print("Number of unique vowels:", len(result))


# # 39. Find numbers that occur in both lists
# list1 = [10, 20, 30, 40, 50, 20]
# list2 = [30, 40, 60, 70, 30]

# result = set(list1) & set(list2)

# print("Common numbers:", result)


# # 40. Remove duplicate names from a list
# names = ["Amit", "Neha", "Amit", "Raj", "Neha", "Priya"]

# unique_names = set(names)

# print("Original names:", names)
# print("Unique names:", unique_names)
# print("Number of unique names:", len(unique_names))


# 41. Print each element of a set using a loop

# numbers = {10, 20, 30, 40, 50}

# for n in numbers:
#     print(n)


# # 42. Count elements greater than 30

# numbers = {10, 25, 35, 45, 55, 65}

# count = 0

# for n in numbers:
#     if n > 30:
#         count = count + 1

# print("Count:", count)


# # 43. Find positive numbers

# numbers = {-10, 20, -30, 40, 50, -60}

# positive = {n for n in numbers if n > 0}

# print("Positive numbers:", positive)


# 44. Find negative numbers

# numbers = {-10, 20, -30, 40, -50, 60}

# negative = {n for n in numbers if n < 0}

# print("Negative numbers:", negative)


# 45. Separate numbers into even and odd sets

# numbers = {11, 12, 13, 14, 15, 16, 17, 18}

# even = {n for n in numbers if n % 2 == 0}
# odd = {n for n in numbers if n % 2 != 0}

# print("Even:", even)
# print("Odd:", odd)


# 46. Find numbers divisible by 5

# numbers = {10, 12, 15, 20, 23, 25, 30, 33}

# result = {n for n in numbers if n % 5 == 0}

# print("Divisible by 5:", result)


# 47. Find numbers divisible by both 2 and 3

# numbers = {6, 8, 12, 15, 18, 20, 24, 30}

# result = {n for n in numbers if n % 2 == 0 and n % 3 == 0}

# print("Numbers:", result)


# 48. Multiply every element by 10

# numbers = {1, 2, 3, 4, 5}

# result = {n * 10 for n in numbers}

# print("Result:", result)


# 49. Convert numbers into strings

# numbers = {10, 20, 30, 40}

# result = {str(n) for n in numbers}

# print("String values:", result)


# 50. Find the length of each word

# words = {"apple", "banana", "kiwi", "mango"}

# result = {(word, len(word)) for word in words}

# print("Word lengths:", result)


# 51. Find words starting with a vowel

# words = {"apple", "banana", "orange", "grapes", "umbrella"}

# result = {
#     word for word in words
#     if word[0].lower() in "aeiou"
# }

# print("Words starting with vowels:", result)


# 52. Find words containing more than five characters

# words = {"apple", "banana", "orange", "kiwi", "grapes"}

# result = {word for word in words if len(word) > 5}

# print("Long words:", result)


# 53. Convert all words to uppercase

# words = {"python", "java", "html", "react"}

# result = {word.upper() for word in words}

# print("Uppercase words:", result)


# 54. Convert all words to lowercase

# words = {"PYTHON", "JAVA", "HTML", "REACT"}

# result = {word.lower() for word in words}

# print("Lowercase words:", result)


# 55. Find words that contain the letter 'a'

# words = {"apple", "banana", "kiwi", "mango", "grapes"}

# result = {word for word in words if "a" in word}

# print("Words containing a:", result)


# 56. Find common characters in two words

# word1 = "python"
# word2 = "typhoon"

# result = set(word1) & set(word2)

# print("Common characters:", result)


# 57. Find characters present only in the first word

# word1 = "computer"

# result = set(word1) - set(word2)

# print("Unique to first word:", result)


# 58. Find all unique characters in two words

# word1 = "hello"
# word2 = "world"

# result = set(word1) | set(word2)

# print("All unique characters:", result)


# 59. Find characters that are not common to both words

# word1 = "apple"
# word2 = "grapes"

# result = set(word1) ^ set(word2)

# print("Non-common characters:", result)


# 60. Check whether a word contains only unique characters

# word = "planet"

# if len(set(word)) == len(word):
#     print("All characters are unique")
# else:
#     print("Duplicate characters exist")


# # 61. Remove duplicate numbers from user input

# numbers = input("Enter numbers separated by spaces: ")

# number_list = numbers.split()
# unique_numbers = set(number_list)

# print("Unique numbers:", unique_numbers)


# # 62. Find common items in two shopping lists

# list1 = {"milk", "bread", "eggs", "butter"}
# list2 = {"bread", "eggs", "rice", "sugar"}

# result = list1 & list2

# print("Common items:", result)


# # 63. Find items missing from a shopping list

# required = {"milk", "bread", "eggs", "rice"}
# available = {"milk", "bread", "rice"}

# missing = required - available

# print("Items to buy:", missing)


# # 64. Find users who like both subjects

# python = {"Amit", "Neha", "Raj", "Priya"}
# java = {"Neha", "Priya", "Kiran"}

# result = python.intersection(java)

# print("Users who like both:", result)


# # 65. Find users who like exactly one subject

# python = {"Amit", "Neha", "Raj", "Priya"}
# java = {"Neha", "Priya", "Kiran"}

# result = python.symmetric_difference(java)

# print("Users who like one subject:", result)


# # 66. Check whether all required skills are available

# required = {"Python", "SQL", "HTML"}
# available = {"Python", "SQL", "HTML", "CSS", "JavaScript"}

# if required.issubset(available):
#     print("All required skills are available")
# else:
#     print("Some skills are missing")


# # 67. Find missing skills

# required = {"Python", "SQL", "React", "Node"}
# available = {"Python", "SQL", "HTML"}

# missing = required - available

# print("Missing skills:", missing)


# # 68. Find numbers in a range that are not in a set

# numbers = {2, 4, 6, 8, 10}

# all_numbers = set(range(1, 11))

# missing = all_numbers - numbers

# print("Missing numbers:", missing)


# # 69. Find common roll numbers between two classes

# class_a = {101, 102, 103, 104, 105}
# class_b = {103, 104, 105, 106, 107}

# result = class_a & class_b

# print("Common roll numbers:", result)


# # 70. Find students who attended at least one event

# event1 = {"Amit", "Neha", "Raj"}
# event2 = {"Neha", "Priya", "Kiran"}
# event3 = {"Raj", "Priya", "Meera"}

# attendees = event1 | event2 | event3

# print("All attendees:", attendees)
# print("Total unique attendees:", len(attendees))

