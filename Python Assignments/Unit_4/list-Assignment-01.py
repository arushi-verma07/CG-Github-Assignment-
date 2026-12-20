# Python Assignment

# Section A : List Basics and Indexing 
# Q1. Create and Display a List

# student_details = ["Aarav", 18, "B.Tech", 1]

# print("Student :", student_details)
# print("Data Type :", type(student_details))
# print("Number Of Elemnets :",len(student_details))

# Q2. Access Elements Using Positive and Negative Indexing

# languages = ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
# print("first Elemnet:", languages[0])
# print("Third Elemnet:", languages[2])
# print("Last Elemnet:", languages[-1])
# print("Second Last Elemnet:", languages[-2])
# print("Element at index -4:",[-4] )

# Q3. Modify List Elements

# cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
# cities[1]="Ahmdabas"
# cities[-1]="Chennai"
# print(cities)

# Q4. List Slicing Practice

# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# print("First four:", numbers[0:3])
# print("Index 2 to 5:", numbers[2:6])
# print("Last three:", numbers[5:8])
# print("Alternate elements:", numbers[0:8:2])
# print("Reverse:", numbers[::-1])


# Section B: Loops and List Processing

# Q5. Display Each Element with Its Index

# numbers = [8, 12, 16, 20, 24]

# i=0
# while (i<len(numbers)):
#     print("index", i,":",numbers[i] )
#     i+=1

# for j in range (0, len(numbers)):
#     print("index", i,":",  numbers[j])

# Q6. Calculate Sum and Average

# marks = [78, 85, 92, 66, 89]
# sum=0
# i=0
# while (i<len(marks)):
#     sum += marks[i]
#     i+=1
# print("Total marks: ",sum)

# print("Avarage Marks: ", sum/len(marks))

# Q7. Create a Reverse Number String

# digits = [1, 2, 3, 4, 5, 6]

# result = ""
# for i in digits[::-1]:
#     result = result + str(i)
# print("Reverse number:", result)

# Q8. Display Even Elements in Reverse Order

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# result = ""
# for i in numbers[::-1]:
#     if i%2==0:
#         result=result+str(i)
# print("Even numbers in reverse order: ", result)

# Q9. Count Positive, Negative, and Zero Values

# numbers = [10, -4, 0, 8, -2, 0, 5]
# positive_numbers = negative_numbers = zeros = 0
# for i in range(len(numbers)):
#     num = numbers[i]
#     if num > 0:
#         positive_numbers += 1
#     elif num < 0:
#         negative_numbers += 1
#     else:
#         zeros += 1
# print("Positive numbers:", positive_numbers)
# print("Negative numbers:", negative_numbers)
# print("Zeros:", zeros)


# Question 10
# numbers = [3, 8, 1, 6, 9, 4]
# even_list = []
# odd_list = []
# for num in numbers:
#     if num%2==0:
#         even_list += [num]
#     else:
#         odd_list += [num]
# print("Even list:", even_list)
# print("Odd list:", odd_list)


# Question 11
# numbers = [14, 5, 29, -3, 18, 10]
# smallest = largest = numbers[0]
# for num in numbers:
#     if num>largest:
#         largest = num
#     if num<smallest:
#         smallest = num
# print("Largest:", largest)
# print("Smallest:", smallest)


# Question 12
# first = [1, 2, 3, 2, 1]
# second = [1, 2, 2, 3]
# is_palindrome = True
# for i in range(len(first)//2):
#     if first[i] != first[len(first)-i-1]:
#         is_palindrome = False
#         break
# print("First list is a palindrome:", is_palindrome)
# is_palindrome = True
# for j in range(len(second)//2):
#     if first[j] != first[len(second)-j-1]:
#         is_palindrome = False
#         break
# print("Second list is a palindrome:", is_palindrome)


# Question 13
# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]
# print("first == second:", first == second)
# print("first == third:", first == third)
# print("second == third:", second == third)


# Question 14
# first = []
# second = []
# third = first
# print("first == second:", first == second)
# print("first is second:", first is second)
# print("first == third:", first == third)
# print("first is third:", first is third)

# == checks whether values are equal and is checks whether two variables refer to the same object


# Question 15
# numbers = [2, 4, 2, 5, 4, 6, 5, 7]
# new_numbers=[]
# for i in numbers:
#     new_numbers += [i] if i not in new_numbers else []
# print("Original list:", numbers)
# print("List without duplicates:", new_numbers)

