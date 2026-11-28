# if statement 
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
    
    
# if/else statement    
password = input("Enter your password: ")

if len(password) >= 8:
    print("Strong password")
else:
    print("Password is too short") 
    
    
# if/elif/else statement
temp = int(input("Enter temperature: "))

if temp >= 35:
    print("Very hot")
elif temp >= 25:
    print("Warm")
elif temp >= 15:
    print("Cool")
else:
    print("Cold")
    
    