# Section A -- Output Guessing (25 Questions)

# Topic 1: Membership Operator (in)

# Q1. Membership in a String

# text = "python"

# print("p" in text)    #true
# print("P" in text)    #false
# print("tho" in text)   #true
# print("java" in text)   #false

# Q2. Membership in a List
 
# numbers = [10, 20, 30, 40, 50]

# print(10 in numbers)   #true
# print(25 in numbers)   #false
# print(50 in numbers)   #true
# print(10 not in numbers)    #false

# Topic 2: Concatenation (+)

# Q3. String Concatenation

# a = "Good"
# b = "Morning"

# print(a + b)  # GoodMorning
# print(a + " " + b)   #Good Morning

# Q4. List Concatenation

# first = [1, 2]
# second = [3, 4]

# result = first + second

# print(result)    #[1,2,3,4]
# print(first)     #[1,2]
# print(second)    #[3,4]

# Topic 3: append() Method

# Q5. Append Elements One by One

# numbers = []

# numbers.append(10)
# numbers.append(20)
# numbers.append(30)

# print(numbers)   #[10,20,30]
# print(len(numbers))  #3

# Q6. Append Different Data Types

# details = []

# details.append("Aarav")
# details.append(18)
# details.append(True)
# details.append(75.5)

# print(details)  # ["Arnav", 18, true, 75.5]
# print(type(details[1]))  #int
# print(type(details[2]))  #bool


# Topic 4: Assignment and Reference Behaviour

# Q7. Assigning One Integer Variable to Another

# a = 10
# b = a

# b += 1

# print(a)  #10
# print(b)  #11

# Q8. Two Variables Referencing the Same List

# first = [1, 2, 3]
# second = first

# second += [4]

# print(first)   #[1,2,3,4]
# print(second)   # [1,2,3,4]
# print(first is second)   #true

# Q9. Changing a Shared List Using append()

# first = [5, 10, 15]
# second = first

# second.append(20)

# print(first)  #[5, 10, 15]
# print(second)  #[5, 10, 15]
# print(id(first) == id(second)) #true

# Q10. Creating a Shallow Copy Using copy()

# first = [1, 2, 3]
# second = first.copy()

# second.append(4)

# print(first)     #[1,2,3]
# print(second)     #[1,2,3,4]
# print(first is second)  #false
# print(first == second)  #false

# Q11. Copying a List and Comparing Object IDs

# first = ["red", "green", "blue"]
# second = first.copy()

# print(first == second)  #true
# print(first is second)   #false
# print(id(first) == id(second))  #false

# Topic 5: insert() Method

# Q12. Insert at Different Positions

# numbers = [10, 30, 40]

# numbers.insert(1, 20)
# numbers.insert(0, 5)

# print(numbers) #[5,10,20,30,40]

# Q13. Insert Using an Index Beyond the List Length

# numbers = [0, 1]

# numbers.insert(5, 2)

# print(numbers)  #[0,1,2]
# print(numbers[2]) #2


# Topic 6: extend() Method

# Q14. Extend a List with Another List

# first = [1, 2]
# second = [3, 4]

# first.extend(second)

# print(first)  #[1,2,3,4]
# print(second)  #[3,4]

# Q15. Extend with a Nested List

# numbers = []

# numbers.extend([1, 2])
# numbers.extend([[3, 4]])

# print(numbers)  #[1,2,[3,4]]
# print(len(numbers)) #4
# print(numbers[2])  #3

# Topic 7: pop() and remove() Methods

# Q16. pop() Without an Index

# numbers = [10, 20, 30, 40]

# removed = numbers.pop() 

# print(numbers)  # [10,20,30]
# print(removed)  #40

# Q17. pop() with an Index

# numbers = [10, 20, 30, 40, 50]

# removed = numbers.pop(1)

# print(numbers) #[10,30,40,50]
# print(removed) #20

# Q18. remove() Deletes the First Matching Value

# numbers = [1, 2, 2, 3, 2, 4]

# numbers.remove(2)

# print(numbers)  # [1,2,3,2,4]
# print(numbers.count(2))  #2

# Topic 8: del and clear()

# Q19. Delete an Element Using del

# numbers = [10, 20, 30, 40, 50]

# del numbers[1]

# print(numbers)  #[10,30,40,50]

# # Q20. Delete a Slice Using del

# numbers = [10, 20, 30, 40, 50, 60]

# del numbers[1:4]  

# print(numbers)   #[10,50,60]

# Q21. Clear All Elements

# numbers = [1, 2, 3, 4]

# numbers.clear()

# print(numbers)  #[]
# print(len(numbers)) #0

#Topic 9: index() and count() Methods

# Q22. Find an Element's Index

# numbers = [10, 20, 30, 20, 40]

# print(numbers.index(20))  #1
# print(numbers.index(40))   #4

# # Q23. Count Repeated Elements

# numbers = [1, 2, 3, 3, 3, 4, 4, 5]

# print(numbers.count(3)) #3
# print(numbers.count(4))  #2
# print(numbers.count(7))  #0

# Topic 10: sort() and reverse() Methods

# Q24. Sort Numbers and Strings

# numbers = [20, 10, 5, 10, 13, 34]

# numbers.sort()     

# print(numbers)  #[20,10,5,10,13,34]

# words = ["ball", "apple", "cat"]
# words.sort()

# print(words)  #[apple, ball, cat]

# Q25. Difference Between sort() and reverse()

# first = [5, 2, 8, 1]   

# first.sort()
# print(first)  #[1,2,5,8]

# first.reverse()
# print(first)   #[8,5,2,1]

# second = [5, 2, 8, 1]
# second.reverse()
# print(second)   #[1,8,2,5]

# Section B -- Statement-Based Programming (25 Questions)

# Topic 1: Membership Operator (in)

# Q26. Search for a Character in a String

# word = input("Enter a word : ")
# char = input("Enter a character : ")
# if char in word:
#     print(char, "is present in", word)
# else:
#     print(char, "is not present in",word)

# Q27. Check Whether a Number Exists in a List

# numbers = [12, 25, 38, 45, 50, 63]

# num = int(input("enter your number: "))
# if num in numbers:
#    print(num, "is present in the list")    
# else:
#    print(num, "is not present in list")

# Topic 2: Concatenation (+)

# Q28. Join Two Strings

# name1 = input("ENter your first name: ")
# name2 = input("Enter your last name: ")
# print("Full name:", name1 + " " +name2)

# Q29. Combine Two Lists

# first = [10, 20, 30]
# second = [40, 50, 60]

# print("Combine list: ", first + second)

# Topic 3: append() Method and User Input

# Q30. Create a List of Numbers

# numbers = []
# n = int(input("Enter How many numbers do you want to enter? : "))
# for i in range(n):
#      num = int(input(f"Enter {i+1}- number: "))
#      numbers.append(num)

# print("Final list:", numbers)
# print("Total elements:", len(numbers))
