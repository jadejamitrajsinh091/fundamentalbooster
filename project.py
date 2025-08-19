import datetime

print("Welcome to the interactive personal Data collector!")

name=input("please enter your name:\n")

age=int(input("please enter your age:\n"))

height=float(input("please enter your height in meter:\n"))

favouriteNumber=int(input("please enter your favourite number:\n"))

print("Thank you! Here is the information we collected:/n")

print(f"name:{name},(type:{type},memory address:{id(name)})")

print(f"age:{age},(type:{type},memory Adddress:{id(age)})")

print(f"Height:{height},type:{type},memory Address:{id(height)})")

print(f"Favourite Number:{favouriteNumber},(type:{type},memory Address:{id(favouriteNumber)})")

currentyear=datetime.datetime.now().year

userage =currentyear-age

print(f"your birth is approximately:{userage}(based on your age of {age})")

print(f"thank you for using the personal data collector. Goodbye!")