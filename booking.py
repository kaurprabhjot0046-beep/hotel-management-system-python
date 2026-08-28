from datetime import datetime

from customer import customers
from rooms import rooms
from hotel_services import services


bookings = []


def booking_menu():

    while True:

        print("\n" + "=" * 50)
        print("               BOOKING MANAGEMENT")
        print("=" * 50)

        print("1. Add Booking")
        print("2. View Bookings")
        print("3. Update Booking")
        print("4. Delete Booking")
        print("5. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:

            print("\nInvalid Input!")
            continue


        # ADD BOOKING

        if choice == 1:

            print("\n" + "=" * 50)
            print("                  ADD BOOKING")
            print("=" * 50)


            customer_id = input("Enter Customer ID: ")

            selected_customer = None


            for customer in customers:

                if customer["id"].lower() == customer_id.lower():

                    selected_customer = customer
                    break


            if selected_customer is None:

                print("\nCustomer Not Found!")
                continue


            print(
                f"\nCustomer: "
                f"{selected_customer['name']}"
            )


            # AVAILABLE ROOMS

            available_rooms = []


            for room in rooms:

                if room["status"] == "Available":

                    available_rooms.append(room)


            if len(available_rooms) == 0:

                print("\nNo Available Rooms!")
                continue


            print("\nAvailable Rooms")


            for i in range(len(available_rooms)):

                room = available_rooms[i]

                print(
                    f"{i + 1}. Room {room['number']} - "
                    f"{room['type']} - ₹{room['price']}"
                )


            try:

                room_choice = int(
                    input("Select Room: ")
                )

            except ValueError:

                print("Invalid Input!")
                continue


            if (
                room_choice < 1
                or room_choice > len(available_rooms)
            ):

                print("\nInvalid Room Choice!")
                continue


            selected_room = available_rooms[
                room_choice - 1
            ]


            # CHECK-IN

            check_in = input(
                "Enter Check-in Date (DD-MM-YYYY): "
            )


            while True:

                try:

                    check_in_date = datetime.strptime(
                        check_in,
                        "%d-%m-%Y"
                    )

                    break

                except ValueError:

                    print("Invalid Date!")

                    check_in = input(
                        "Enter Check-in Date (DD-MM-YYYY): "
                    )


            # CHECK-OUT

            check_out = input(
                "Enter Check-out Date (DD-MM-YYYY): "
            )


            while True:

                try:

                    check_out_date = datetime.strptime(
                        check_out,
                        "%d-%m-%Y"
                    )


                    if check_out_date <= check_in_date:

                        print(
                            "Check-out must be after Check-in."
                        )

                        check_out = input(
                            "Enter Check-out Date "
                            "(DD-MM-YYYY): "
                        )

                    else:

                        break


                except ValueError:

                    print("Invalid Date!")

                    check_out = input(
                        "Enter Check-out Date "
                        "(DD-MM-YYYY): "
                    )


            # HOTEL SERVICES

            selected_services = []


            print("\nDo you want any hotel service?")

            print("1. Yes")
            print("2. No")


            service_choice = input(
                "Enter your choice: "
            )


            if service_choice == "1":

                if len(services) == 0:

                    print("\nNo services available.")

                else:

                    print("\nAvailable Services")


                    for i in range(len(services)):

                        service = services[i]

                        print(
                            f"{i + 1}. "
                            f"{service['name']} - "
                            f"₹{service['price']}"
                        )


                    service_numbers = input(
                        "\nSelect Service Number "
                        "(comma separated): "
                    )


                    choices = service_numbers.split(",")


                    for value in choices:

                        try:

                            number = int(value.strip())


                            if (
                                number >= 1
                                and number <= len(services)
                            ):

                                selected_services.append(
                                    services[number - 1]
                                )

                            else:

                                print(
                                    f"Invalid Service Number: {number}"
                                )


                        except ValueError:

                            print(
                                f"Invalid Service: {value}"
                            )


            elif service_choice == "2":

                print("\nNo Hotel Service Selected.")


            else:

                print("\nInvalid Choice.")
                continue


            # BOOKING ID

            booking_id = f"B{len(bookings) + 1:03d}"


            booking = {

                "id": booking_id,
                "customer_id": selected_customer["id"],
                "room_number": selected_room["number"],
                "check_in": check_in,
                "check_out": check_out,
                "services": selected_services,
                "bill_generated": False

            }


            bookings.append(booking)


            selected_room["status"] = "Booked"


            print("\n" + "=" * 50)
            print("          BOOKING CREATED SUCCESSFULLY")
            print("=" * 50)

            print(f"Booking ID  : {booking_id}")
            print(f"Customer    : {selected_customer['name']}")
            print(f"Room Number : {selected_room['number']}")

            print("=" * 50)


        # VIEW BOOKINGS

        elif choice == 2:

            print("\n" + "=" * 50)
            print("                  VIEW BOOKINGS")
            print("=" * 50)


            if len(bookings) == 0:

                print("No bookings found.")

            else:

                for booking in bookings:

                    print(f"\nBooking ID  : {booking['id']}")
                    print(
                        f"Customer ID : "
                        f"{booking['customer_id']}"
                    )
                    print(
                        f"Room Number : "
                        f"{booking['room_number']}"
                    )
                    print(
                        f"Check-in    : "
                        f"{booking['check_in']}"
                    )
                    print(
                        f"Check-out   : "
                        f"{booking['check_out']}"
                    )


                    if len(booking["services"]) == 0:

                        print("Services    : None")

                    else:

                        service_names = []


                        for service in booking["services"]:

                            service_names.append(
                                service["name"]
                            )


                        print(
                            f"Services    : "
                            f"{', '.join(service_names)}"
                        )


                    print("-" * 50)


        # UPDATE BOOKING

        elif choice == 3:

            booking_id = input("Enter Booking ID: ")

            found = False


            for booking in bookings:

                if booking["id"].lower() == booking_id.lower():

                    print("\nBooking Found!")

                    customer_id = input(
                        "Enter New Customer ID: "
                    )


                    customer_found = False


                    for customer in customers:

                        if (
                            customer["id"].lower()
                            == customer_id.lower()
                        ):

                            customer_found = True
                            break


                    if customer_found == False:

                        print("\nCustomer Not Found!")
                        break


                    print("\nBooking updated for customer.")


                    booking["customer_id"] = customer_id


                    print(
                        "\nBooking Updated Successfully!"
                    )


                    found = True
                    break


            if found == False:

                print("\nBooking Not Found!")


        # DELETE BOOKING

        elif choice == 4:

            booking_id = input("Enter Booking ID: ")

            found = False


            for booking in bookings:

                if booking["id"].lower() == booking_id.lower():

                    room_number = booking["room_number"]


                    for room in rooms:

                        if room["number"] == room_number:

                            room["status"] = "Available"


                    bookings.remove(booking)


                    print(
                        "\nBooking Deleted Successfully!"
                    )


                    found = True
                    break


            if found == False:

                print("\nBooking Not Found!")


        # BACK

        elif choice == 5:
            print("\nReturning to Main Menu...")


            break


        else:

            print("\nInvalid Choice!")