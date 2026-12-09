

# # 1. Count Items: Create a dictionary of five students and their marks. Use 'len()' to count the total number of students.

# # 2. Check Data Type: Create a dictionary containing your name, age, and city. Use 'type()' to display its data type.

# # 3. Convert to String: Convert a dictionary into a string using 'str()' and display the result.

# # 4. Sort Keys: Create a dictionary of five fruits and their prices. Use 'sorted()' to display the keys in alphabetical order.

# # 5. Find Maximum and Minimum: Create a dictionary containing five products and their prices. Find the highest and lowest prices using 'max()' and 'min()' on the values.

# # 6. Calculate Total Marks: Create a dictionary of five students and their marks. Use 'sum()' to calculate the total marks.

# # 7. Check Any Value: Create 'data = {"a": 0, "b": 0, "c": 10}'. Use 'any()' to check whether any value is truthy.

# # 8. Check All Values: Create 'data = {"a": 10, "b": 20, "c": 30}'. Use 'all()' to check whether every value is truthy.

# # 9. Convert Keys to a List: Create a dictionary of five countries and their capitals. Use 'list()' to store the keys in a list.

# # 10. Reverse Key Order: Create a dictionary of four subjects and their marks. Use 'reversed()' to display the keys in reverse insertion order.

# # ## Part C: Dictionary Methods

# # 11. Display Keys and Values: Create a student dictionary and display all keys using 'keys()' and all values using 'values()'.

# # 12. Access Safely: Create a dictionary of employee details. Use 'get()' to access the employee's department. If the key is missing, return '"Not Available"'.

# # 13. Add and Update: Create a dictionary of three products. Add a fourth product and update the price of an existing product using 'update()'.

# # 14. Remove an Item: Create a dictionary of five students. Remove one student using 'pop()' and display the updated dictionary.

# # 15. Create a Dictionary from Keys: Use 'dict.fromkeys()' to create a dictionary containing the keys '"Python"', '"Java"', and '"C++"', each with the value '0'.

# # ## Part D: Logic Building

# # 16. Find the Topper: Given 'marks = {"Amit": 75, "Neha": 95, "Raj": 85}', find the student with the highest marks.

# # 17. Count Character Frequency: Given 'word = "banana"', create a dictionary that stores how many times each character appears.

# # 18. Filter Passing Students: Given 'marks = {"Amit": 35, "Neha": 80, "Raj": 28, "Priya": 65}', create a new dictionary containing only students with marks greater than or equal to 35. Use 'filter()'.

# # 19. Increase All Prices: Given 'prices = {"Pen": 10, "Book": 50, "Bag": 500}', create a new dictionary with every price increased by ₹10. Use 'map()'.

# # 20. Merge Two Dictionaries: Given 'first = {"a": 10, "b": 20}' and 'second = {"c": 30, "d": 40}', combine them into one dictionary using 'update()' or 'dict()'.

# # =====================================================
# # Python Dictionary - 20 Practice Questions with Solutions
# # =====================================================


# # Question 1: Count Items
# # Create a dictionary of five students and their marks.
# # Use len() to count the total number of students.

# students = {
#     "Amit": 75,
#     "Neha": 90,
#     "Raj": 80,
#     "Priya": 85,
#     "Jay": 70
# }

# print("Q1: Total students:", len(students))


# # Question 2: Check Data Type
# # Create a dictionary containing name, age, and city.
# # Use type() to display its data type.

# person = {
#     "name": "Amit",
#     "age": 20,
#     "city": "Ahmedabad"
# }

# print("\nQ2: Data type:", type(person))


# # Question 3: Convert Dictionary to String
# # Use str() to convert a dictionary into a string.

# student = {"name": "Neha", "marks": 95}

# result = str(student)

# print("\nQ3: String:", result)
# print("Data type:", type(result))


# # Question 4: Sort Dictionary Keys
# # Create a dictionary of fruits and prices.
# # Use sorted() to display keys alphabetically.

# fruits = {
#     "Mango": 100,
#     "Apple": 150,
#     "Banana": 40,
#     "Orange": 80,
#     "Grapes": 120
# }

# print("\nQ4: Sorted fruit names:", sorted(fruits))


# # Question 5: Find Maximum and Minimum Price
# # Use max() and min() on dictionary values.

# products = {
#     "Pen": 10,
#     "Book": 100,
#     "Bag": 500,
#     "Pencil": 5,
#     "Bottle": 150
# }

# print("\nQ5: Highest price:", max(products.values()))
# print("Lowest price:", min(products.values()))


# # Question 6: Calculate Total Marks
# # Use sum() to calculate total marks.

# marks = {
#     "Amit": 75,
#     "Neha": 90,
#     "Raj": 80,
#     "Priya": 85,
#     "Jay": 70
# }

# print("\nQ6: Total marks:", sum(marks.values()))


# # Question 7: Check Any Value
# # Use any() to check whether any value is truthy.

# data = {"a": 0, "b": 0, "c": 10}

# print("\nQ7: Any value is truthy:", any(data.values()))


# # Question 8: Check All Values
# # Use all() to check whether every value is truthy.

# data = {"a": 10, "b": 20, "c": 30}

# print("\nQ8: All values are truthy:", all(data.values()))


# # Question 9: Convert Keys to a List
# # Use list() to store dictionary keys in a list.

# countries = {
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "France": "Paris",
#     "Italy": "Rome",
#     "Nepal": "Kathmandu"
# }

# country_list = list(countries)

# print("\nQ9: Country list:", country_list)


# # Question 10: Reverse Key Order
# # Use reversed() to display keys in reverse insertion order.

# subjects = {
#     "Python": 90,
#     "Java": 85,
#     "C++": 80,
#     "SQL": 95
# }

# print("\nQ10: Reverse key order:", list(reversed(subjects)))


# # Question 11: Display Keys and Values
# # Use keys() and values().

# student = {
#     "name": "Amit",
#     "age": 20,
#     "marks": 85
# }

# print("\nQ11: Keys:", list(student.keys()))
# print("Values:", list(student.values()))


# # Question 12: Access a Value Safely
# # Use get() to return "Not Available" if the key is missing.

# employee = {
#     "name": "Rahul",
#     "salary": 25000
# }

# department = employee.get("department", "Not Available")

# print("\nQ12: Department:", department)


# # Question 13: Add and Update Items
# # Add a fourth product and update an existing price.

# products = {
#     "Pen": 10,
#     "Book": 50,
#     "Bag": 500
# }

# products["Bottle"] = 100
# products.update({"Pen": 15})

# print("\nQ13: Updated products:", products)


# # Question 14: Remove an Item
# # Use pop() to remove one student.

# students = {
#     "Amit": 75,
#     "Neha": 90,
#     "Raj": 80,
#     "Priya": 85,
#     "Jay": 70
# }

# removed_marks = students.pop("Raj")

# print("\nQ14: Removed student's marks:", removed_marks)
# print("Remaining students:", students)


# # Question 15: Create Dictionary from Keys
# # Use dict.fromkeys() to assign 0 to every key.

# languages = ["Python", "Java", "C++"]

# result = dict.fromkeys(languages, 0)

# print("\nQ15: New dictionary:", result)


# # Question 16: Find the Topper
# # Find the student with the highest marks.

# marks = {
#     "Amit": 75,
#     "Neha": 95,
#     "Raj": 85
# }

# topper = max(marks, key=marks.get)

# print("\nQ16: Topper:", topper)
# print("Highest marks:", marks[topper])


# # Question 17: Count Character Frequency
# # Count how many times each character appears.

# word = "banana"

# frequency = {}

# for character in word:
#     if character in frequency:
#         frequency[character] += 1
#     else:
#         frequency[character] = 1

# print("\nQ17: Character frequency:", frequency)


# # Question 18: Filter Passing Students
# # Use filter() to select students with marks >= 35.

# marks = {
#     "Amit": 35,
#     "Neha": 80,
#     "Raj": 28,
#     "Priya": 65
# }

# passing_students = dict(
#     filter(lambda item: item[1] >= 35, marks.items())
# )

# print("\nQ18: Passing students:", passing_students)


# # Question 19: Increase All Prices
# # Use map() to increase every price by ₹10.

# prices = {
#     "Pen": 10,
#     "Book": 50,
#     "Bag": 500
# }

# new_prices = dict(
#     map(lambda item: (item[0], item[1] + 10), prices.items())
# )

# print("\nQ19: Updated prices:", new_prices)


# # Question 20: Merge Two Dictionaries
# # Combine two dictionaries into one dictionary.

# first = {"a": 10, "b": 20}
# second = {"c": 30, "d": 40}

# merged = dict(first)
# merged.update(second)

# print("\nQ20: Merged dictionary:", merged)


#   # 21. Find a Student's Marks by name
# marks = {"Amit": 75, "Neha": 95, "Raj": 85}
# name = input("Enter student name: ")
# print(marks.get(name, "Student Not Found"))


# # 22. Count Passing Students
# marks = {"Amit": 35, "Neha": 80, "Raj": 28, "Priya": 65}
# count = 0
# for mark in marks.values():
#     if mark >= 35:
#         count += 1
# print("Passing Students:", count)


# # 23. Find Average Marks
# marks = {"Amit": 70, "Neha": 90, "Raj": 80}
# average = sum(marks.values()) / len(marks)
# print("Average:", average)


# # 24. Search for a Product
# prices = {"Pen": 10, "Book": 50, "Bag": 500}
# if "Book" in prices:
#     print("Product Found")
# else:
#     print("Product Not Found")


# # 25. Count Expensive Products
# prices = {"Pen": 10, "Book": 50, "Bag": 500, "Table": 200}
# count = 0
# for price in prices.values():
#     if price > 100:
#         count += 1
# print("Expensive Products:", count)


# # 26. Dictionary of Squares
# squares = {}
# for i in range(1, 6):
#     squares[i] = i ** 2
# print(squares)


# # 27. Dictionary of Cubes
# cubes = {}
# for i in range(1, 6):
#     cubes[i] = i ** 3
# print(cubes)


# # 28. Swap Keys and Values
# data = {"a": 1, "b": 2, "c": 3}
# result = {}
# for key, value in data.items():
#     result[value] = key
# print(result)


# # 29. Remove All Zero Values
# data = {"a": 10, "b": 0, "c": 20, "d": 0}
# result = {}
# for key, value in data.items():
#     if value != 0:
#         result[key] = value
# print(result)


# # 30. Find Duplicate Values
# data = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
# values = list(data.values())
# duplicates = []
# for value in values:
#     if values.count(value) > 1 and value not in duplicates:
#         duplicates.append(value)
# print("Duplicate Values:", duplicates)


# # 31. Count Vowels
# word = "education"
# vowels = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
# for ch in word:
#     if ch in vowels:
#         vowels[ch] += 1
# print(vowels)


# # 32. Find the Longest Word
# words = {1: "apple", 2: "watermelon", 3: "mango"}
# print("Longest Word:", max(words.values(), key=len))


# # 33. Find the Shortest Word
# words = {1: "apple", 2: "fig", 3: "mango"}
# print("Shortest Word:", min(words.values(), key=len))


# # 34. Convert Names to Uppercase
# students = {"amit": 70, "neha": 90, "raj": 80}
# result = {}
# for name, marks in students.items():
#     result[name.upper()] = marks
# print(result)


# # 35. Convert Names to Lowercase
# students = {"AMIT": 70, "NEHA": 90, "RAJ": 80}
# result = {}
# for name, marks in students.items():
#     result[name.lower()] = marks
# print(result)


# # 36. Add Bonus Marks
# marks = {"Amit": 70, "Neha": 90, "Raj": 80}
# result = {}
# for name, mark in marks.items():
#     result[name] = mark + 5
# print(result)


# # 37. Apply a 10% Discount
# prices = {"Pen": 100, "Book": 200, "Bag": 500}
# result = {}
# for name, price in prices.items():
#     result[name] = price * 0.90
# print(result)


# # 38. Separate Even and Odd Numbers
# numbers = {1: 10, 2: 15, 3: 20, 4: 25, 5: 30}
# even = {}
# odd = {}
# for key, value in numbers.items():
#     if value % 2 == 0:
#         even[key] = value
#     else:
#         odd[key] = value
# print("Even:", even)
# print("Odd:", odd)


# # 39. Group Passing and Failing Students
# marks = {"Amit": 60, "Neha": 25, "Raj": 40, "Priya": 20}
# passed = {}
# failed = {}
# for name, mark in marks.items():
#     if mark >= 35:
#         passed[name] = mark
#     else:
#         failed[name] = mark
# print("Passed:", passed)
# print("Failed:", failed)


# # 40. Calculate Total Inventory Value
# products = {
#     "Pen": {"price": 10, "quantity": 5},
#     "Book": {"price": 50, "quantity": 3},
#     "Bag": {"price": 500, "quantity": 2}
# }
# total = 0
# for item in products.values():
#     total += item["price"] * item["quantity"]
# print("Total Inventory Value:", total)


# # 41. Count Words in a Sentence
# sentence = "python is easy and python is useful"
# data = {}
# for word in sentence.split():
#     data[word] = data.get(word, 0) + 1
# print(data)


# # 42. Find Common Keys
first = {"a": 10, "b": 20, "c": 30}
second = {"b": 40, "c": 50, "d": 60}
common = {}
for key in first:
    if key in second:
        common[key] = first[key]
print(common)


# # 43. Find Unique Keys
# first = {"a": 10, "b": 20, "c": 30}
# second = {"b": 40, "d": 60}
# result = {}
# for key, value in first.items():
#     if key not in second:
#         result[key] = value
# for key, value in second.items():
#     if key not in first:
#         result[key] = value
# print(result)



# # 44. Compare Two Dictionaries
# first = {"a": 10, "b": 20}
# second = {"b": 20, "a": 10}
# print("Equal:", first == second)


# # 45. Sort Dictionary by Values Ascending
# marks = {"Amit": 75, "Neha": 95, "Raj": 60, "Priya": 85}
# result = dict(sorted(marks.items(), key=lambda item: item[1]))
# print(result)


# # 46. Sort Dictionary by Values Descending
# marks = {"Amit": 75, "Neha": 95, "Raj": 60, "Priya": 85}
# result = dict(sorted(marks.items(), key=lambda item: item[1], reverse=True))
# print(result)


# # 47. Create Dictionary from Two Lists
# names = ["Amit", "Neha", "Raj"]
# marks = [75, 95, 85]
# data = dict(zip(names, marks))
# print(data)


# # 48. Remove Students Below 40 Marks
# marks = {"Amit": 35, "Neha": 80, "Raj": 28, "Priya": 65}
# result = {name: mark for name, mark in marks.items() if mark >= 40}
# print(result)


# # 49. Calculate Student Percentages
# marks = {"Amit": 75, "Neha": 90, "Raj": 65}
# percentage = {}
# for name, mark in marks.items():
#     percentage[name] = (mark / 100) * 100
# print(percentage)


# # 50. Nested Student Dictionary and Total Marks
# students = {
#     "Amit": {"Python": 80, "Java": 70, "C": 90},
#     "Neha": {"Python": 95, "Java": 85, "C": 90},
#     "Raj": {"Python": 60, "Java": 75, "C": 80}
# }
# for name, subjects in students.items():
#     total = sum(subjects.values())
#     print(name, "Total Marks:", total)
