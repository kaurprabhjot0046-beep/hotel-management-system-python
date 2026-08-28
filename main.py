from customer import customer_menu
from rooms import room_menu
from booking import booking_menu
from hotel_services import service_menu
from billing import billing_menu
from search import search_menu
from reports import reports_menu


while True:

    print("\n" + "=" * 55)
    print("            🏨 HOTEL MANAGEMENT SYSTEM 🏨")
    print("=" * 55)

    print("1. Customer Management")
    print("2. Room Management")
    print("3. Booking Management")
    print("4. Hotel Services")
    print("5. Billing")
    print("6. Search")
    print("7. Reports")
    print("8. Exit")

    print("-" * 55)

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("\nInvalid Input!")
        print("Please enter a number from 1 to 8.")
        continue


    if choice == 1:

        customer_menu()


    elif choice == 2:

        room_menu()


    elif choice == 3:

        booking_menu()


    elif choice == 4:

        service_menu()


    elif choice == 5:

        billing_menu()


    elif choice == 6:

        search_menu()


    elif choice == 7:

        reports_menu()


    elif choice == 8:

        print("\n" + "=" * 55)
        print("     Thank You for Using Hotel Management System!")
        print("=" * 55)

        break


    else:

        print("\nInvalid Choice!")