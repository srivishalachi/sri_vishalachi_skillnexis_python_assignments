#Temperature Converter:
#Convert Celsius ↔ Fahrenheit using functions

choice = int(input("1. Celsius to Fahrenheit \n2. Fahrenheit to Celsius \nenter (1/2) : "))

def c_to_f(c):
    f = round(((9/5)*c) + 32, 2)
    return f

def f_to_c(f):
    c = round(((f-32)*5)/9, 2)
    return c

match choice:
    case 1:
        c = float(input("Enter Celsius : "))
        f = c_to_f(c)
        print(str(c) + " C is converted into " + str(f)+" F.")

    case 2:
        f = float(input("Enter Fahrenheit : "))
        c = f_to_c(f)
        print(str(f) + " F is converted into " + str(c)+" C.")

    case _:
        print("invalid choice....")
        

