cars = ["Honda", "Mercedese", "Toyota"]

print(cars [0])

what_car = input("Name another car?:")
cars.append(what_car)
print(len(cars))
print(cars)
for car in cars:
    if(car == "Mercedese"):
        print(f"Luxary Ride: {car}")
    else:
         print(f"Daily Driver {car}")