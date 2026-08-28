from datetime import datetime

from booking import bookings
from rooms import rooms
from customer import customers


bills = []


def billing_menu():

    while True:

        print("\n" + "=" * 50)
        print("                    BILLING")
        print("=" * 50)

        print("1. Generate Bill")
        print("2. View Bills")
        print("3. Back to Main Menu")

        try:

            choice = int(input("Enter your choice: "))

        except ValueError:

            print("\nInvalid Input!")
            continue


        # GENERATE BILL

        if choice == 1:

            print("\n" + "=" * 50)
            print("                 GENERATE BILL")
            print("=" * 50)


            booking_id = input(
                "Enter Booking ID: "
            )


            selected_booking = None


            for booking in bookings:

                if booking["id"].lower() == booking_id.lower():

                    selected_booking = booking
                    break


            if selected_booking is None:

                print("\nBooking Not Found!")
                continue


            if selected_booking["bill_generated"]:

                print(
                    "\nBill has already been generated "
                    "for this booking."
                )

                continue


            # ROOM PRICE

            room_price = 0


            for room in rooms:

                if (
                    room["number"]
                    == selected_booking["room_number"]
                ):

                    room_price = room["price"]
                    break


            # DATES

            check_in = datetime.strptime(
                selected_booking["check_in"],
                "%d-%m-%Y"
            )


            check_out = datetime.strptime(
                selected_booking["check_out"],
                "%d-%m-%Y"
            )


            days = (
                check_out - check_in
            ).days


            room_total = room_price * days


            # SERVICES

            service_total = 0


            for service in selected_booking["services"]:

                service_total += service["price"]


            # TOTAL

            total = room_total + service_total


            # PAYMENT

            print("\nPayment Method")

            print("1. Cash")
            print("2. UPI")
            print("3. Debit/Credit Card")


            try:

                payment_choice = int(
                    input("Select Payment Method: ")
                )

            except ValueError:

                print("Invalid Input!")
                continue


            if payment_choice == 1:

                payment_method = "Cash"


            elif payment_choice == 2:

                payment_method = "UPI"


            elif payment_choice == 3:

                payment_method = "Debit/Credit Card"


            else:

                print("\nInvalid Payment Method!")
                continue


            # BILL

            bill = {

                "booking_id":
                    selected_booking["id"],

                "customer_id":
                    selected_booking["customer_id"],

                "room_number":
                    selected_booking["room_number"],

                "days":
                    days,

                "room_total":
                    room_total,

                "service_total":
                    service_total,

                "total":
                    total,

                "payment_method":
                    payment_method
            }


            bills.append(bill)


            selected_booking["bill_generated"] = True


            # DISPLAY BILL

            print("\n")
            print("=" * 55)
            print("                    HOTEL BILL")
            print("=" * 55)

            print(
                f"Booking ID   : "
                f"{selected_booking['id']}"
            )

            print(
                f"Customer ID  : "
                f"{selected_booking['customer_id']}"
            )

            print(
                f"Room Number  : "
                f"{selected_booking['room_number']}"
            )

            print(
                f"Check-in     : "
                f"{selected_booking['check_in']}"
            )

            print(
                f"Check-out    : "
                f"{selected_booking['check_out']}"
            )

            print(
                f"Number of Days: "
                f"{days}"
            )

            print("-" * 55)

            print(f"Room Charges : ₹{room_total}")

            print("\nHotel Services:")


            if len(selected_booking["services"]) == 0:

                print("No Services")


            else:

                for service in selected_booking["services"]:

                    print(
                        f"{service['name']} "
                        f"- ₹{service['price']}"
                    )


            print("-" * 55)

            print(
                f"Service Total: ₹{service_total}"
            )

            print(
                f"TOTAL BILL   : ₹{total}"
            )

            print(
                f"Payment      : {payment_method}"
            )

            print("=" * 55)

            print("          Thank You! Visit Again!")
            print("=" * 55)


        # VIEW BILLS

        elif choice == 2:

            print("\n" + "=" * 50)
            print("                   VIEW BILLS")
            print("=" * 50)


            if len(bills) == 0:

                print("No bills found.")

            else:

                for bill in bills:

                    print(
                        f"\nBooking ID   : "
                        f"{bill['booking_id']}"
                    )

                    print(
                        f"Customer ID  : "
                        f"{bill['customer_id']}"
                    )

                    print(
                        f"Room Number  : "
                        f"{bill['room_number']}"
                    )

                    print(
                        f"Days         : "
                        f"{bill['days']}"
                    )

                    print(
                        f"Room Total   : "
                        f"₹{bill['room_total']}"
                    )

                    print(
                        f"Service Total: "
                        f"₹{bill['service_total']}"
                    )

                    print(
                        f"Total Bill   : "
                        f"₹{bill['total']}"
                    )

                    print(
                        f"Payment      : "
                        f"{bill['payment_method']}"
                    )

                    print("-" * 50)


        # BACK

        elif choice == 3:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")