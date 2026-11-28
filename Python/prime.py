n = int(input("Enter the Number : "))
isPrime = True
if n < 2:
    isPrime = False
for i in range(2, n) :
    if n % i == 0:
        isPrime = False

if(isPrime) :
    print("prime")
else :
    print("Nooooo")    
