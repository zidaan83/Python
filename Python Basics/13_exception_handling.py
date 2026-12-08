# Exception - an event that interrupts the natural flow of prgoram
 
# Types of errors: ZeroDivisionError, TypeError, Value error

# Exception Handling involves: try, except, finally



try:
    number = int(input("Enter a Number: "))
    print(1 / number)
except ZeroDivisionError:
    print("You cant divide by zero")
except ValueError:
    print("Enter only Numbers please")
except Exception:
    print("Something went wrong")
finally:
    print("Code is Executed")