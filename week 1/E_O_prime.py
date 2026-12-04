#Even/Odd & Prime Number Checker.

num = int(input("enter a number: "))
def E_O_prime(num):
    if num % 2 == 0 :
        print(str(num) + " is even")
    else :
        print(str(num) + " is odd")
        
    if num <=1:
        print(str(num) + " is not prime")
    else:
        for i in range(2,num):
            if num % i == 0:
                print(str(num)+ " is not prime")
                break
        else:
            print(str(num) + " is prime")

E_O_prime(num)
