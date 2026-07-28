cars_list = []

while True:
    print("1) Enter to parking")
    print("2) Exit from parking")
    print ("3)Find by plate")
    print("4) Parking list")
    print("0) Exit")

    option = int(input("Enter your option: "))
    print("*" * 30)
    match option:
        case 0:
            break
        case 1:
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            color = input("Enter colour: ")
            plate = int(input("Enter car plate: "))

            for car in cars_list:
                if car["plate"] == plate:
                    print("Duplicate plate")
                    break
            else:
                car = {
                    "brand": brand,
                    "model": model,
                    "color": color,
                    "plate": plate
                }
                cars_list.append (car)
                print ("Saved")

            print("*" * 30)
        case 2:
            plate = int(input("Enter car plate: "))

            for car in cars_list:
                if car["plate"] == plate:
                    cars_list.remove(car)
                print("Car exited")
                break
            else:
                print("Car not found")
            print("*" * 30)

        case 3:
            plate = int(input("Enter car plate: "))

            for car in cars_list:
                if car["plate"] == plate:
                    print("Car plate found")
                    break
            else:
                print("Car plate not found")
            print("*" * 30)

        case 4:
            print("Parking list:")
            for car in cars_list:
                print(f"{car['plate']:<10} {car['brand']:<10} {car['model']:<10} - {car ['color']: <10}")
            print("*" * 30)
        case _:
            print("Invalid option")
            print("*" * 30)