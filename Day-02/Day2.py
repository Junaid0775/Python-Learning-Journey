##List
my_list = [23, 34, 43.5, "Junaid", True]
print(my_list)
print(type(my_list)) #Printing data type of the list.
print(type(my_list[0])) #Printing data type of the first element of the list.
print(my_list[3][3]) #This line accesses the 4th element of list and its string at 4th position so as i have written [3][3] first will access the element and another will access the 4th position in the string, but it only works on string elements, not on an integer (that gives a TypeError)
print(my_list[3]) #Accessing 4th element of the list.
print(len(my_list)) #printing the length of the list.



#Strings can be mutable inside a list but they are immutable in nature. So we can change the string inside a list but we cant change the string itself.
#Also in list we change the values inside the list.

my_list[3] = "Ahmad" #Changing the value of 4th element of the list.
my_list[0] = 100 #Changing the value of 1st element of the list.
my_list[1] = 150.00 #Changing the value of 2nd element of the list.
my_list[2] = 200.5 #Changing the value of 3rd element of the list.
my_list[4] = False #Changing the value of 5th element of the list.
print(my_list) #Printing the list after changing the value of 4th element.



##Slicing in list
my_list = [23, 34, 43.5, "Junaid", True]
print(my_list[0:3]) #This will print the elements from index 0 to index 2. It will not include the element at index 3.
print(my_list[1:4]) #This will print the elements from index 1 to index 3. It will not include the element at index 4.
print(my_list[1:5]) #This will print the elements from index 1 to index 4. It will not include the element at index 5
print(my_list[0:len(my_list)])



##Methods in list
my_list = [4, 5, 1, 3, 6, 2, 1]
my_list.append(7) #This will add the element 7 at the end of the
print(my_list)
my_list.sort() #This will sort the list in ascending order.
                #Strings or characters can also be sorted according to their occurrence in the list and occurrence in alphabetical order.
print(my_list)
my_list.sort(reverse=True) #This will sort the list in descending order.
print(my_list)
my_list.reverse() #This will reverse the list.
print(my_list)
my_list.insert(2, 10) #This will insert the element 10 at index 2.
print(my_list)
my_list.remove(1) #This will remove the duplicate element 1 after checking its first occurrence in the list.
print(my_list)
my_list.pop(7) #This will remove the element at index 7.
print(my_list)
del my_list[1:3] #This will delete the elements from index 1 to index 2. It will not include the element at index 3.
print(my_list)


##Membership operators in list
#Membership operator returns True or false depending on the condition. It is used to check if an element is present in the list or not.

#in operator (it is used to check if an element is present in the list or not.)

fruits = ["apple", "banana", "cherry"]
print("banana" in fruits) #This will return True if the element is present in the list.

#we can also use it in if statement to check if an element is present in the list or not.
if "banana" in fruits:
    print("Yes its present in the fruits list.")
else:
    print("No its not present in the fruits list.")


#not in operator (it is used to check if an element is not present in the list.)
print("mango" not in fruits) #This will return True if the element is not present in the list.

#we can also use it in if statement to check if an element is not present in the list or not.
if "mango" not in fruits:
    print("Yes its not present in the fruits list.")
else:
    print("No its present in the fruits list.")



##Concatenation of list

#In concatenation we add up and combine two or more list into one single list.
A = [1, 2, 3]
B = [4, 5, 6]
C = A + B
print(C) # This will print the concatenated list of A and B.

##Repetition of list
#In repetition we can repeat the elements of the list for a specific number of times.

A = [1, 2, 3]
print(A * 3) #This will print the element of the list A repeating 3 times.

##List.extend() method
#The extend() method adds the elements of a list (or any iterable), to the end

listA = [1, 2, 3]
listB = [4, 5, 6]
listA.extend(listB) #This will add the elements of listB to the end of listA.
print(listA) #This will print the listA after adding the elements of listB to the end of listA.

#In this function every iterable are treated as individual elements and added to the end of the list. For example if we add a string to the list then every character of the string will be added to the end of the list as individual elements.
A = ["cd", "ef"]
A.extend("gh") #This will add the elements of the string "g" and "h" to the end of list A as individual elements.
print(A) #This will print the list A after adding the elements of the string "g" and "h" to the end of list A as individual elements.



##Slicing with step in list
# Slicing with step is used to access the elements of the list with a specific step. The syntax for slicing with step is list[start:stop:step]. The start index is inclusive and the stop index is exclusive. The step value is used to determine the number of elements to skip.

E = [10, 20, 30, 40, 50, 60, 70]
print(E[ : : 2])


##Accessing elements of list using for loop

fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit) #This will print the elements of the list one by one.


##Accessing elements of list using range() and Len() function.

fruits = ["apple", "banana", "cherry"]

for i in range(len(fruits)):
    print(fruits[i]) #This will print the elements of the list one by one using the index of the elements.



