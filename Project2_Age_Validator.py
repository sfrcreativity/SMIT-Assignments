# MINI PROJECT - Project 2 Age Validator
age = int(input("Enter your age: "))
if age < 0:
    print("Invalid age")    
else:
    print("Sorry, you are underage" if age < 18 else "You are eligible to vote")