# Python Object Oriented Programming by Joe Marini course example
# Basic class definitions


# TODO: create a basic class
class Vehicle:
  def __init__(self, brand):
    self.brand = brand

# TODO: create instances of the class
car = Vehicle("Suzuki")
truck = Vehicle("Force")
suv = Vehicle("Jeep")

# TODO: print the class and property
print('this is the Car brand-'+car.brand)
print('this is the Truck brand-'+truck.brand)
print('this is the SUV brand-'+suv.brand)