number1 = int(input("Enter the number 1 : "))
number2 = int(input("Enter the number 2 : "))
number3 = int(input("Enter the number 3 : "))
if number1 >= number2 and number1 >= number3 :
    print("the biggest number is",number1, "or number 1")
elif number2 >= number1 and number2 >= number3 :
    print("the biggest number is",number2, "or number 2")
else :
    print("the biggest number is",number3, "or number 3")        