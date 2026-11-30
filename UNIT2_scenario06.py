class Vehicle:
    def __init__(self, number, brand, price):
        self.number = number
        self.brand = brand
        self.price = price

    def category(self):
        if self.price >= 1000000:
            return "Luxury"
        else:
            return "Economy"

    def display(self):
        print("Vehicle Number:", self.number)
        print("Brand:", self.brand)
        print("Price:", self.price)
        print("Category:", self.category())
        print("------------------------")


class Showroom:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def display_all(self):
        print("\nAll Vehicles:")
        print("========================")

        for vehicle in self.vehicles:
            vehicle.display()


showroom = Showroom()


vehicle1 = Vehicle("MH12AB1234", "BMW", 1500000)
vehicle2 = Vehicle("MH14CD5678", "Toyota", 800000)
vehicle3 = Vehicle("MH15EF9012", "Honda", 600000)

showroom.add_vehicle(vehicle1)
showroom.add_vehicle(vehicle2)
showroom.add_vehicle(vehicle3)

showroom.display_all()