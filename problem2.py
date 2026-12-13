from itertools import product


class Car:
    """Store the make, model, and sticker price of a car."""

    def __init__(self, make, model, sticker_price):
        # Initialize the car details.
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        # Return the car's make.
        return self.make

    def get_model(self):
        # Return the car's model.
        return self.model

    def get_sticker_price(self):
        # Return the original sticker price.
        return self.sticker_price

    def discount_price(self):
        # Calculate 90 percent of the original sticker price.
        return self.sticker_price * 0.90


class Sportcar(Car):
    """Inherit car details and provide three optional sport upgrades."""

    def __init__(self, make, model, sticker_price):
        # Initialize the parent Car class and turn off every option.
        super().__init__(make, model, sticker_price)
        self.wheels = "N"
        self.engine = "N"
        self.interior = "N"

    def sport_wheels(self, option):
        # Set Y to include the $1,000 wheel option.
        self.wheels = option

    def sport_engine(self, option):
        # Set Y to include the $3,000 engine option.
        self.engine = option

    def sport_interior(self, option):
        # Set Y to include the $2,000 interior option.
        self.interior = option

    def updated_price(self):
        # Add each selected option to the discounted base price.
        price = self.discount_price()
        if self.wheels == "Y":
            price += 1000
        if self.engine == "Y":
            price += 3000
        if self.interior == "Y":
            price += 2000
        return price


def display_cars(cars):
    # Print the make, model, sticker price, and discounted price of each car.
    print(f"{'Make':<13}{'Model':<15}{'Sticker':>14}{'Discount':>14}")
    print("-" * 56)
    for car in cars:
        sticker = f"${car.get_sticker_price():,.2f}"
        discount = f"${car.discount_price():,.2f}"
        print(f"{car.get_make():<13}{car.get_model():<15}{sticker:>14}{discount:>14}")


def display_options(first_car, second_car):
    # Test every possible combination for both Sportcar objects.
    first_name = f"{first_car.get_make()} {first_car.get_model()}"
    second_name = f"{second_car.get_make()} {second_car.get_model()}"
    print(f"{'Wheels':<9}{'Engine':<9}{'Interior':<10}{first_name:>19}{second_name:>19}")
    print("-" * 66)
    for wheels, engine, interior in product(("N", "Y"), repeat=3):
        for car in (first_car, second_car):
            car.sport_wheels(wheels)
            car.sport_engine(engine)
            car.sport_interior(interior)
        first_price = f"${first_car.updated_price():,.2f}"
        second_price = f"${second_car.updated_price():,.2f}"
        print(f"{wheels:<9}{engine:<9}{interior:<10}{first_price:>19}{second_price:>19}")


def main():
    # Create two Car objects and two Sportcar objects.
    car1 = Car("Toyota", "Camry", 28000)
    car2 = Car("Honda", "Accord", 31000)
    sport1 = Sportcar("Ford", "Mustang", 45000)
    sport2 = Sportcar("Chevrolet", "Camaro", 42000)

    print("Car and Sportcar Prices")
    print()
    display_cars([car1, car2, sport1, sport2])
    print()
    print("Sport options: wheels $1,000; engine $3,000; interior $2,000")
    print("Updated price = discounted base price + selected options")
    display_options(sport1, sport2)


if __name__ == "__main__":
    main()
