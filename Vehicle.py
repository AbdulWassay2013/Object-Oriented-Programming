class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
obj = vehicle(240,18)
print("Max Speed Of the Vehicle ", obj.max_speed)
print("The Mileage Of The Car ", obj.mileage)