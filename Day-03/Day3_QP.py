#WAP to ask user to enter 3 movie names and store them in a list and print the list.

movies = [] 
movies.append(input("Enter 1st movie name:")) 
movies.append(input("Enter 2st movie name:"))
movies.append(input("Enter 3st movie name:"))

print(movies)



#WAP to check if a list contains ewlement in the list is palindrome or not.

List1 = [1, 2, 3, 2, 1]

copy_list = List1.copy() #Copying the list to another list.
copy_list.reverse() #Reversing the copied list.

if(copy_list == List1): #Checking if the copied list is equal to the original list.
    print("The list is palindrome.")
else:
    print("The list is not a palindrome.")



#WAP to count the number of students with the "A" grade in the following tuple and print the count.

grades = ("A", "B", "C", "A", "B", "A", "C", "B", "A")

count = grades.count("A") #Counting the number of "A" grades in the tuple.
print("The total numbers of students with \"A\" grade are: ", count) #Printing the count of "A" grades in the tuple.


# WAP to store the following values in a list & sort them from "A" to "D"

List1 = ["C", "A", "D", "B", "A", "C", "B", "D", "A"]

List1.sort() #Sorting the list in ascending order.
print("The sorted list is: ", List1) #Printing the sorted list.


