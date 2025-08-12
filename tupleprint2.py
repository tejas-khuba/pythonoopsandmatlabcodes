class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __str__(self):
        return f"Product: {self.name}, Price: ${self.price}"
    
    def __repr__(self):
        return f"Product({self.name!r}, {self.price!r})"

product = Product("Laptop", 1200)
print(str(product))  # Calls __str__()
print(repr(product))  # Calls __repr__()
