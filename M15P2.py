#M15P2 Module 15 Patrick Chang 12/16/2026

#Declare Variables
class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def discount_price(self):
        return self.sticker_price * 0.90


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels = "N"
        self.engine = "N"
        self.interior = "N"

    def SportWheels(self, choice):
        self.wheels = choice

    def SportEngine(self, choice):
        self.engine = choice

    def SportInterior(self, choice):
        self.interior = choice

    def updated_price(self):
        total = self.discount_price()
        if self.wheels == "Y":
            total += 1000.00
        if self.engine == "Y":
            total += 3000.00
        if self.interior == "Y":
            total += 2000.00
        return total


#Regular cars
car1 = Car("Toyota", "Camry", 28000.00)
car2 = Car("Honda", "Civic", 25000.00)
print(car1.make, car1.model, "- Sticker:", car1.sticker_price, "Discount:", car1.discount_price())
print(car2.make, car2.model, "- Sticker:", car2.sticker_price, "Discount:", car2.discount_price())
print()

#Sports cars and all combinations
sport1 = Sportcar("Ford", "Mustang", 40000.00)
sport2 = Sportcar("Chevy", "Camaro", 42000.00)

combos = [
    ("N", "N", "N"), ("Y", "N", "N"), ("N", "Y", "N"), ("N", "N", "Y"),
    ("Y", "Y", "N"), ("Y", "N", "Y"), ("N", "Y", "Y"), ("Y", "Y", "Y")
]

for car in [sport1, sport2]:
    print(car.make, car.model, "- Discount Base:", car.discount_price())
    for w, e, i in combos:
        car.SportWheels(w)
        car.SportEngine(e)
        car.SportInterior(i)
        print(f"  Options ({w}, {e}, {i}) -> Updated Price: {car.updated_price()}")
    print()