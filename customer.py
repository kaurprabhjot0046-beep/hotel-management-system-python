customers = [

    {
        "id": "C001",
        "name": "Rahul Sharma",
        "phone": "9876543210",
        "email": "rahul@gmail.com",
        "address": "Chandigarh"
    },

    {
        "id": "C002",
        "name": "Simran Kaur",
        "phone": "9876543211",
        "email": "simran@gmail.com",
        "address": "Ludhiana"
    }
]


def customer_menu():

    while True:

        print("\n" + "=" * 50)
        print("              CUSTOMER MANAGEMENT")
        print("=" * 50)

        print("1. Add Customer")
        print("2. View Customers")
        print("3. Update Customer")
        print("4. Delete Customer")
        print("5. Search Customer")
        print("6. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("\nInvalid Input!")
            continue


        # ADD CUSTOMER

        if choice == 1:

            print("\n" + "=" * 50)
            print("                 ADD CUSTOMER")
            print("=" * 50)

            name = input("Enter Customer Name: ")

            while name.strip() == "":
                print("Name cannot be empty.")
                name = input("Enter Customer Name: ")


            phone = input("Enter Phone Number: ")

            while len(phone) != 10 or not phone.isdigit():

                print("Phone number must be exactly 10 digits.")

                phone = input("Enter Phone Number: ")


            email = input("Enter Email: ")

            while "@" not in email or "." not in email:

                print("Invalid Email.")

                email = input("Enter Email: ")


            address = input("Enter Address: ")

            while address.strip() == "":

                print("Address cannot be empty.")

                address = input("Enter Address: ")


            customer_id = f"C{len(customers) + 1:03d}"


            customer = {

                "id": customer_id,
                "name": name,
                "phone": phone,
                "email": email,
                "address": address

            }


            customers.append(customer)


            print("\nCustomer Added Successfully!")
            print(f"Customer ID: {customer_id}")


        # VIEW CUSTOMERS

        elif choice == 2:

            print("\n" + "=" * 50)
            print("                 VIEW CUSTOMERS")
            print("=" * 50)


            if len(customers) == 0:

                print("No customers found.")

            else:

                for customer in customers:

                    print(f"\nCustomer ID : {customer['id']}")
                    print(f"Name        : {customer['name']}")
                    print(f"Phone       : {customer['phone']}")
                    print(f"Email       : {customer['email']}")
                    print(f"Address     : {customer['address']}")

                    print("-" * 50)


        # UPDATE CUSTOMER

        elif choice == 3:

            customer_id = input("Enter Customer ID: ")

            found = False


            for customer in customers:

                if customer["id"].lower() == customer_id.lower():

                    name = input("Enter New Name: ")
                    phone = input("Enter New Phone Number: ")

                    while len(phone) != 10 or not phone.isdigit():

                        print("Phone number must be exactly 10 digits.")

                        phone = input("Enter New Phone Number: ")


                    email = input("Enter New Email: ")

                    while "@" not in email or "." not in email:

                        print("Invalid Email.")

                        email = input("Enter New Email: ")


                    address = input("Enter New Address: ")


                    customer["name"] = name
                    customer["phone"] = phone
                    customer["email"] = email
                    customer["address"] = address


                    print("\nCustomer Updated Successfully!")

                    found = True
                    break


            if found == False:

                print("\nCustomer Not Found!")


        # DELETE CUSTOMER

        elif choice == 4:

            customer_id = input("Enter Customer ID: ")

            found = False


            for customer in customers:

                if customer["id"].lower() == customer_id.lower():

                    confirm = input(
                        "Are you sure you want to delete? (yes/no): "
                    )


                    if confirm.lower() == "yes":

                        customers.remove(customer)

                        print("\nCustomer Deleted Successfully!")

                    else:

                        print("\nDelete Cancelled.")


                    found = True
                    break


            if found == False:

                print("\nCustomer Not Found!")


        # SEARCH CUSTOMER

        elif choice == 5:

            customer_id = input("Enter Customer ID: ")

            found = False


            for customer in customers:

                if customer["id"].lower() == customer_id.lower():

                    print("\nCustomer Found!")

                    print(f"Customer ID : {customer['id']}")
                    print(f"Name        : {customer['name']}")
                    print(f"Phone       : {customer['phone']}")
                    print(f"Email       : {customer['email']}")
                    print(f"Address     : {customer['address']}")

                    found = True
                    break


            if found == False:

                print("\nCustomer Not Found!")


        # BACK

        elif choice == 6:
            print("\nReturning to Main Menu...")

            break


        else:

            print("\nInvalid Choice!")