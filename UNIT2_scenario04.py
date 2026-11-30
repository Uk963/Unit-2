class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def category(self):
        if self.price >= 50000:
            return "Premium"
        elif self.price >= 20000:
            return "Mid-range"
        else:
            return "Budget"

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)
        print("Category:", self.category())
        print("------------------------")


class Store:
    def __init__(self):
        self.mobiles = []

    def add_mobile(self, mobile):
        self.mobiles.append(mobile)

    def display_all(self):
        print("\nAll Mobiles:")
        print("========================")

        for mobile in self.mobiles:
            mobile.display()


store = Store()


mobile1 = Mobile("Apple", "iPhone 15", 60000)
mobile2 = Mobile("Samsung", "Galaxy A55", 30000)
mobile3 = Mobile("Redmi", "Note 13", 15000)

store.add_mobile(mobile1)
store.add_mobile(mobile2)
store.add_mobile(mobile3)

store.display_all()