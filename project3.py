x = int(input("Enter the number: "))
prime = True
if x <= 1:
    prime = False
for number in range(2 , x):
    if x % number == 0:
        prime = False
if prime == True:
    print("Prime")
else:
    print("Not Prime")