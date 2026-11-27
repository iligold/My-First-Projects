x = int(input("Enter one of years : "))
if x % 400 == 0 or x % 4 == 0 and not(x % 100==0) :
    print("this is leap year")   
else :
    print("this is not leap year")     