numerator = int(input("Enter the numerator: "))
denominator = int(input("Enter the denominator: "))
try:
    result = (numerator / denominator)
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Can't divide by zero — please try a non-zero denominator.")
#checking new pull merge