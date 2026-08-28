from customer import customers
from rooms import rooms
from booking import bookings
from hotel_services import services
from billing import bills


def reports_menu():

    while True:

        print("\n" + "=" * 50)
        print("                    REPORTS")
        print("=" * 50)

        print("1. Customer Report")
        print("2. Room Report")
        print("3. Booking Report")
        print("4. Billing Report")
        print("5. Hotel Summary")
        print("6. Back to Main Menu")

        try:

            choice = int(input("Enter your choice: "))

        except ValueError:

            print("\nInvalid Input!")
            continue


        # CUSTOMER REPORT

        if choice == 1:

            print("\n" + "=" * 50)
            print("                 CUSTOMER REPORT")
            print("=" * 50)

            print(
                f"Total Customers: {len(customers)}"
            )


        # ROOM REPORT

        elif choice == 2:

            print("\n" + "=" * 50)
            print("                   ROOM REPORT")
            print("=" * 50)


            total_rooms = len(rooms)

            available_rooms = 0
            booked_rooms = 0


            for room in rooms:

                if room["status"] == "Available":

                    available_rooms += 1

                elif room["status"] == "Booked":

                    booked_rooms += 1


            print(
                f"Total Rooms     : {total_rooms}"
            )

            print(
                f"Available Rooms : {available_rooms}"
            )

            print(
                f"Booked Rooms    : {booked_rooms}"
            )


        # BOOKING REPORT

        elif choice == 3:

            print("\n" + "=" * 50)
            print("                  BOOKING REPORT")
            print("=" * 50)

            print(
                f"Total Bookings: {len(bookings)}"
            )


        # BILLING REPORT

        elif choice == 4:

            print("\n" + "=" * 50)
            print("                  BILLING REPORT")
            print("=" * 50)


            total_revenue = 0


            for bill in bills:

                total_revenue += bill["total"]


            print(
                f"Total Bills Generated: {len(bills)}"
            )

            print(
                f"Total Revenue        : ₹{total_revenue}"
            )


        # HOTEL SUMMARY

        elif choice == 5:

            print("\n" + "=" * 50)
            print("                   HOTEL SUMMARY")
            print("=" * 50)


            total_rooms = len(rooms)

            available_rooms = 0
            booked_rooms = 0


            for room in rooms:

                if room["status"] == "Available":

                    available_rooms += 1

                elif room["status"] == "Booked":

                    booked_rooms += 1


            total_revenue = 0


            for bill in bills:

                total_revenue += bill["total"]


            print(
                f"Total Customers : {len(customers)}"
            )

            print(
                f"Total Rooms     : {total_rooms}"
            )

            print(
                f"Available Rooms : {available_rooms}"
            )

            print(
                f"Booked Rooms    : {booked_rooms}"
            )

            print(
                f"Total Bookings  : {len(bookings)}"
            )

            print(
                f"Total Services  : {len(services)}"
            )

            print(
                f"Total Revenue   : ₹{total_revenue}"
            )


        # BACK

        elif choice == 6:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")