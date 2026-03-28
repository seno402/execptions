#using a try and except
try:
    number=int(input("enter a number"))
    print("the number is",number)
#using value error
except ValueError as ex:
    print("Exception",ex)