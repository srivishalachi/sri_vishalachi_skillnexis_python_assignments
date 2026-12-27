#Calculator Class with Exception Handling

class Calculator:
    def __init__(self):
        pass

    def add(self):
        try:
            no_of_inputs = int(input("Enter no of inputs :  "))
            if no_of_inputs > 1 :
                ans = 0
                for i in range(no_of_inputs):
                    a = int(input("Enter number : "))
                    ans += a
                print("Sum :",ans)
            
        except ValueError:
            print("Enter Valid Interger!!")

    def sub(self):
        try:
            no_of_inputs = int(input("Enter no of inputs :  "))
            if no_of_inputs > 1 :
                ans = 0
                for i in range(no_of_inputs):
                    a = int(input("Enter number : "))
                    if i == 0:
                        ans = a
                    else:
                        ans -=a
                print("Difference :",ans)
                    
        except ValueError:
            print("Enter Valid Interger!!")

    def product(self):
        try:
            no_of_inputs = int(input("Enter no of inputs :  "))
            if no_of_inputs > 1 :
                ans = 1
                for i in range(no_of_inputs):
                    a = int(input("Enter number : "))
                    ans *=a
                print("product :",ans)
                   
        except ValueError:
            print("Enter Valid Interger!!")

    def division(self):
        try:
            a,b = map(int,input("Enter dividend space divisor : ").split())
            ans = a/b
            print("Division :",round(ans,2))
        except ZeroDivisionError:
            print("Cannot divided by zero")
        except ValueError:
            print("Enter Valid Interger!!")
      
def main():
    print("----------CALCULATOR----------")
    calc = Calculator()
    while True:
        print("1.Addition\n2.Subtraction\n3.Product\n4.Divison\n5.Exit")

        try:
            choice = int(input("Enter Choice : "))
        except ValueError:
            print("Enter Valid Interger!!")
            continue

        match choice:
            case 1:
                calc.add()
            case 2:
                calc.sub()
            case 3:
                calc.product()
            case 4:
                calc.division()
            case 5:
                print("EXITING....")
                break
            case _:
                print("Invalid choice")
main()