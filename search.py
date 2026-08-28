from customer import customers
from rooms import rooms
from booking import bookings


def search_menu():

    while True:

        print("\n" + "=" * 50)
        print("                    SEARCH")
        print("=" * 50)

        print("1. Search Customer")
        print("2. Search Room")
        print("3. Search Booking")
        print("4. Back to Main Menu")

        try:

            choice = int(input("Enter your choice: "))

        except ValueError:

            print("\nInvalid Input!")
            continue


        # SEARCH CUSTOMER

        if choice == 1:

            customer_id = input(
                "Enter Customer ID: "
            )

            found = False


            for customer in customers:

                if customer["id"].lower() == customer_id.lower():

                    print("\nCustomer Found!")

                    print(
                        f"ID      : {customer['id']}"
                    )

                    print(
                        f"Name    : {customer['name']}"
                    )

                    print(
                        f"Phone   : {customer['phone']}"
                    )

                    print(
                        f"Email   : {customer['email']}"
                    )

                    print(
                        f"Address : {customer['address']}"
                    )

                    found = True
                    break


            if found == False:

                print("\nCustomer Not Found!")


        # SEARCH ROOM

        elif choice == 2:

            room_number = input(
                "Enter Room Number: "
            )

            found = False


            for room in rooms:

                if room["number"] == room_number:

                    print("\nRoom Found!")

                    print(
                        f"Room Number : {room['number']}"
                    )

                    print(
                        f"Type        : {room['type']}"
                    )

                    print(
                        f"Price       : ₹{room['price']}"
                    )

                    print(
                        f"Status      : {room['status']}"
                    )

                    found = True
                    break


            if found == False:

                print("\nRoom Not Found!")


        # SEARCH BOOKING

        elif choice == 3:

            booking_id = input(
                "Enter Booking ID: "
            )

            found = False


            for booking in bookings:

                if booking["id"].lower() == booking_id.lower():

                    print("\nBooking Found!")

                    print(
                        f"Booking ID  : {booking['id']}"
                    )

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

                    found = True
                    break


            if found == False:

                print("\nBooking Not Found!")


        # BACK

        elif choice == 4:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")