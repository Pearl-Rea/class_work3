# Author: Pearl
# inputs of learner info
student_name = input("Please enter your name: ")
student_id = int(input("Insert your student ID: "))
favorite_language = input("What is your favorite programming language: ")

# age check
age = int(input("Enter your age: "))
age_next_year = age + 1


# Prints a long output on students data
print("Welcome" + " " + student_name, type(student_name))
print( "Your student ID is ", student_id, type(student_id))
print( "Your favorite programming Language is " + favorite_language, type(favorite_language))

#Arithmetic calculation on age
print("Your age next year will be ", age_next_year)


