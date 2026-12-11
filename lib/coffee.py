

#!/usr/bin/env python3

class Coffee:
    # Initialize coffee with its size and price
    def __init__(self, size, price):
        self.size = size
        self.price = price

    # Get the coffee size
    @property
    def size(self):
        return self._size

    # Validate the coffee size
    @size.setter
    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Print a message and increase the price by 1
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
