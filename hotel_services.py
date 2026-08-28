services = [

    {
        "id": "S001",
        "name": "Room Service",
        "price": 500
    },

    {
        "id": "S002",
        "name": "Laundry",
        "price": 300
    },

    {
        "id": "S003",
        "name": "Food",
        "price": 800
    },

    {
        "id": "S004",
        "name": "Wi-Fi",
        "price": 200
    },

    {
        "id": "S005",
        "name": "Parking",
        "price": 100
    }
]


def service_menu():

    while True:

        print("\n" + "=" * 50)
        print("                HOTEL SERVICES")
        print("=" * 50)

        print("1. View Services")
        print("2. Add Service")
        print("3. Update Service")
        print("4. Delete Service")
        print("5. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("\nInvalid Input!")
            continue


        # VIEW SERVICES

        if choice == 1:

            print("\n" + "=" * 50)
            print("                 VIEW SERVICES")
            print("=" * 50)


            if len(services) == 0:

                print("No services available.")

            else:

                for service in services:

                    print(
                        f"\n{service['id']} | "
                        f"{service['name']} | "
                        f"₹{service['price']}"
                    )


        # ADD SERVICE

        elif choice == 2:

            print("\n" + "=" * 50)
            print("                  ADD SERVICE")
            print("=" * 50)

            name = input("Enter Service Name: ")

            try:
                price = int(input("Enter Service Price: "))

            except ValueError:

                print("Invalid Price!")
                continue


            service_id = f"S{len(services) + 1:03d}"


            service = {

                "id": service_id,
                "name": name,
                "price": price

            }


            services.append(service)


            print("\nService Added Successfully!")
            print(f"Service ID: {service_id}")


        # UPDATE SERVICE

        elif choice == 3:

            service_id = input("Enter Service ID: ")

            found = False


            for service in services:

                if service["id"].lower() == service_id.lower():

                    service["name"] = input(
                        "Enter New Service Name: "
                    )


                    try:

                        service["price"] = int(
                            input("Enter New Service Price: ")
                        )

                    except ValueError:

                        print("Invalid Price!")
                        break


                    print("\nService Updated Successfully!")

                    found = True
                    break


            if found == False:

                print("\nService Not Found!")


        # DELETE SERVICE

        elif choice == 4:

            service_id = input("Enter Service ID: ")

            found = False


            for service in services:

                if service["id"].lower() == service_id.lower():

                    services.remove(service)

                    print("\nService Deleted Successfully!")

                    found = True
                    break


            if found == False:

                print("\nService Not Found!")


        # BACK

        elif choice == 5:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")
