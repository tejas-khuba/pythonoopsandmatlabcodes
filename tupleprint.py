class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def __repr__(self):
        return  """(1,2)"""     f"{self.year} {self.make} {self.model}"

car = Car("Toyota", "Camry", 2021)
print(car)  
