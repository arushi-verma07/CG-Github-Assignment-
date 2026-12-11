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
