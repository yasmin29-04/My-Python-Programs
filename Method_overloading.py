#definr a vehicle class
class vehicle:
    def accelerate(self,speed):
        print("Vehicle is accelerating to",speed,"Km/h")
#define a bus class that inherits from vehicle
class bus(vehicle):
    def accelerate(self,speed,gear):
        print("Bus is accelerating to",speed,"Km/h in",gear,"gear")
#create instance of the vehicle and bus classes
car = vehicle()
bus1 = bus()
# call the accelerate method on both instance with different sets of parameters
car.accelerate(100)
bus1.accelerate(80,3)
        
