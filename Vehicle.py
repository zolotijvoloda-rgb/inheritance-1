class Vehicle:
    def __init__(self, make, model, year, weight):
        self.make = make
        self.model = model
        self.year = year
        self.weight = weight

    def start_engine(self):
        print("The vehicle's engine is starting...")


class Car(Vehicle):
    def __init__(self, make, model, year, weight, num_doors, num_passengers):
        super().__init__(make, model, year, weight)
        self.num_doors = num_doors
        self.num_passengers = num_passengers

    def drive(self):
        print(f"The {self.make} {self.model} is now driving down the road.")

    def start_engine(self):
        print("The car's engine is starting...")


class Truck(Vehicle):
    def __init__(self, make, model, year, weight, cargo_capacity, towing_capacity):
        super().__init__(make, model, year, weight)
        self.cargo_capacity = cargo_capacity
        self.towing_capacity = towing_capacity

    def haul(self):
        print(f"The {self.make} {self.model} is hauling a heavy load.")

    def start_engine(self):
        print("The truck's engine is starting...")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, weight, num_wheels, has_sidecar):
        super().__init__(make, model, year, weight)
        self.num_wheels = num_wheels
        self.has_sidecar = has_sidecar

    def ride(self):
        sidecar_text = "with a sidecar" if self.has_sidecar else "without a sidecar"
        print(f"The {self.make} {self.model} is riding on {self.num_wheels} wheels {sidecar_text}.")

    def start_engine(self):
        print("The motorcycle's engine is starting...")



car = Car("Toyota", "Camry", 2023, 1500, 4, 5)
truck = Truck("Mercedes-Benz", "Actros", 2026, 3300, 35000, 27000)
motorcycle = Motorcycle("Ducati", "Monster", 2024, 180, 2, False)

print()
car.drive()
truck.haul()
motorcycle.ride()

print("\n===")
garage = [car, truck, motorcycle]
for vehicle in garage:
    print(f"Vehicle: {vehicle.make} {vehicle.model} -> ", end="")
    vehicle.start_engine()