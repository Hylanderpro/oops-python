class Vehicle:
    def __init__(self, number, rent):
        self.__vehicle_number = number
        self.rent_per_day = rent

    def get_vehicle_number(self):
        return self.__vehicle_number

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent per day:", self.rent_per_day)

    def calculate_rent(self, days):
        return self.rent_per_day * days


class Car(Vehicle):
    def __init__(self, number, rent, seats):
        super().__init__(number, rent)
        self.number_of_seats = seats

    def display_details(self):
        super().display_details()
        print("Seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, number, rent, seats, battery):
        super().__init__(number, rent, seats)
        self.battery_capacity = battery

    def display_details(self):
        super().display_details()
        print("Battery:", self.battery_capacity, "kWh")


c = ElectricCar("TN47AB1234", 2000, 5, 60)

c.display_details()

days = 3
print("Rental Days:", days)
print("Total Rent:", c.calculate_rent(days))
