rooms = [

    {
        "number": "101",
        "type": "AC",
        "price": 2500,
        "status": "Available"
    },

    {
        "number": "102",
        "type": "Non-AC",
        "price": 1800,
        "status": "Available"
    },

    {
        "number": "103",
        "type": "AC",
        "price": 2500,
        "status": "Available"
    },

    {
        "number": "104",
        "type": "Non-AC",
        "price": 1800,
        "status": "Available"
    },

    {
        "number": "105",
        "type": "AC",
        "price": 2500,
        "status": "Available"
    }
]


def room_menu():

    while True:

        print("\n" + "=" * 50)
        print("                ROOM MANAGEMENT")
        print("=" * 50)

        print("1. View Rooms")
        print("2. Update Room")
        print("3. Delete Room")
        print("4. Available Rooms")
        print("5. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("\nInvalid Input!")
            continue


        # VIEW ROOMS

        if choice == 1:

            print("\n" + "=" * 50)
            print("                   VIEW ROOMS")
            print("=" * 50)


            if len(rooms) == 0:

                print("No rooms found.")

            else:

                for room in rooms:

                    print(f"\nRoom Number : {room['number']}")
                    print(f"Room Type   : {room['type']}")
                    print(f"Room Price  : ₹{room['price']}")
                    print(f"Status      : {room['status']}")

                    print("-" * 50)


        # UPDATE ROOM

        elif choice == 2:

            room_number = input("Enter Room Number: ")

            found = False


            for room in rooms:

                if room["number"] == room_number:

                    print("\n1. AC Room - ₹2500")
                    print("2. Non-AC Room - ₹1800")

                    try:
                        room_choice = int(
                            input("Select New Room Type: ")
                        )

                    except ValueError:
                        print("Invalid Input!")
                        break


                    if room_choice == 1:

                        room["type"] = "AC"
                        room["price"] = 2500

                    elif room_choice == 2:

                        room["type"] = "Non-AC"
                        room["price"] = 1800

                    else:

                        print("Invalid Room Type!")
                        break


                    print("\nRoom Updated Successfully!")

                    found = True
                    break


            if found == False:

                print("\nRoom Not Found!")


        # DELETE ROOM

        elif choice == 3:

            room_number = input("Enter Room Number: ")

            found = False


            for room in rooms:

                if room["number"] == room_number:

                    rooms.remove(room)

                    print("\nRoom Deleted Successfully!")

                    found = True
                    break


            if found == False:

                print("\nRoom Not Found!")


        # AVAILABLE ROOMS

        elif choice == 4:

            print("\n" + "=" * 50)
            print("                AVAILABLE ROOMS")
            print("=" * 50)

            found = False


            for room in rooms:

                if room["status"] == "Available":

                    print(
                        f"Room {room['number']} | "
                        f"{room['type']} | "
                        f"₹{room['price']}"
                    )

                    found = True


            if found == False:

                print("\nNo Available Rooms!")


        # BACK

        elif choice == 5:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")