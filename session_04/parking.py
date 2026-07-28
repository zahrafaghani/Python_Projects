plate_list = []

while True:
    print("1) Enter car")
    print("2) Exit car")
    print("3) Parking report")
    print("4) Search car")
    print("0) Exit")

    option = int(input("Enter your option: "))
    print("*******************************")

    match option:

        case 0:
            break

        case 1:
            plate = int(input("Enter car plate: "))

            if plate not in plate_list:
                plate_list.append (plate)
                print ("Saved")
            else:
                print("Duplicate plate")
            print("******************************")

        case 2:
            plate = int(input("Enter car plate: "))
            if plate in plate_list:
                plate_list.remove(plate)
                print("Car exited")
            else:
                print("Car not found")
            print("*******************************")

        case 3:
            plate_list. sort()
            print("Car plate list:")

            for plate in plate_list:
                print (plate)

            print("*******************************")

        case 4:
            plate = int(input("Enter car plate to search: "))

            if plate in plate_list:
                print("Car plate found")
            else:
                print("Car plate not found")
            print("*******************************")

        case _:
            print("Invalid option")
            print("*******************************")