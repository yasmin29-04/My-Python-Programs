#Read inputfrom the user
numerator = float(input("Enter the numerator:"))
denominator = float(input("Enter the denominator:"))
#Handling potential exceptions
try:
    #perform the divisiom operation
    Result = numerator/denominator
#display the result
    print("Result:",Result)
except zerodivisionerror:
    #catch the exception if division by zero occurs
    print("error:division by zero is not allowed.")

