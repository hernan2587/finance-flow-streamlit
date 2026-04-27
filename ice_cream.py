"""

Name: Hernan Ramos

Course: AD-100

Assignment: 13A - Object Practice

Description:

This program creates a simple IceCream class.

It stores information about an ice cream and shows a summary.

"""

class IceCream:

    def __init__(self, flavor, size, topping):

        self.__flavor = flavor

        self.__size = size

        self.__topping = topping

    def get_flavor(self):

        return self.__flavor

    def set_size(self, size):

        self.__size = size

    def get_summary(self):

        return f"Ice Cream: {self.__flavor}, Size: {self.__size}, Topping: {self.__topping}"

ice1 = IceCream("Vanilla", "Large", "Chocolate")

ice2 = IceCream("Strawberry", "Small", "Caramel")

print(ice1.get_summary())

print(ice2.get_summary())

