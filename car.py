#define a car class
class car:
    #constructor
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
    #create an instance of a car class
my_car = car ("Toyato","Camry",2023)
#access and display the car's attribute
print("Make:",my_car.make)
print("Model:",my_car.model)
print("Year:",my_car.year)
