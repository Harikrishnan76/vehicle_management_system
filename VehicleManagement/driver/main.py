from datetime import date
from src.entity.vehicle import Vehicle
from src.entity.customer import Customer
from src.serviceimpl.serviceimpl import ServiceImpl
from src.util.db_connection import DBConnection

def main():

    connection = DBConnection.get_connection()
    if connection is not None:
        print("Database connected successfully")
        connection.close()
    else:
        print("Database not connected")

    ser = ServiceImpl()

    while True:

        print("\n========================================")
        print("    VEHICLE RENTAL MANAGEMENT SYSTEM")
        print("========================================")

        print("1. Add Vehicle")
        print("2. Register Customer")
        print("3. Search Vehicle by ID")
        print("4. Display Available Vehicles")
        print("5. Rent a Vehicle")
        print("6. Return a Vehicle")
        print("7. Customer Rental History")
        print("8. Category-wise Revenue Report")
        print("9. Most Rented Vehicles")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            # 1. Add Vehicle

            if choice == "1":

                vehicle_id = int(input("Enter vehicle ID: "))

                registration_number = input(
                    "Enter registration number: "
                )

                model = input("Enter vehicle model: ")

                category_id = int(input("Enter category ID: "))

                vehicle = Vehicle(
                    vehicle_id,
                    registration_number,
                    model,
                    category_id,
                    "AVAILABLE"
                )

                result = ser.add_vehicle(vehicle)

                if result:
                    print("Vehicle added successfully")
                else:
                    print("Unable to add vehicle")

            # 2. Register Customer

            elif choice == "2":

                customer_id = int(input("Enter customer ID: "))

                customer_name = input("Enter customer name: ")

                phone = input("Enter phone number: ")

                driving_license = input(
                    "Enter driving licence number: "
                )

                customer = Customer(
                    customer_id,
                    customer_name,
                    phone,
                    driving_license
                )

                result = ser.register_customer(customer)

                if result:
                    print("Customer registered successfully")
                else:
                    print("Customer registration failed")

            # 3. Search Vehicle

            elif choice == "3":

                vehicle_id = int(input("Enter vehicle ID: "))

                vehicle = ser.get_vehicle_by_id(vehicle_id)

                if vehicle:
                    print(f"vehicle_id:{vehicle.get_vehicle_id()}\t reg no:{vehicle.get_registration_number()}\t model_name:{vehicle.get_model()}")
                else:
                    print("Vehicle not found")

            # 4. Display Available Vehicles

            elif choice == "4":

                vehicles = ser.get_available_vehicles()

                if vehicles:

                    print("\nAvailable Vehicles:")
                    for v in vehicles:
                        print(f"vehicle_id:{v.get_vehicle_id()}")
                else:
                    print("No available vehicles found")

            # 5. Rent a Vehicle

            elif choice == "5":

                rental_id = int(input("Enter rental ID: "))

                customer_id = int(input("Enter customer ID: "))

                vehicle_id = int(input("Enter vehicle ID: "))

                start_date = date.fromisoformat(
                    input("Enter start date (YYYY-MM-DD): ")
                )

                expected_return_date = date.fromisoformat(
                    input("Enter return date (YYYY-MM-DD): ")
                )

                result = ser.rent_vehicle(
                    rental_id,
                    customer_id,
                    vehicle_id,
                    start_date,
                    expected_return_date
                )

                if result:
                    print("Vehicle rented successfully")
                else:
                    print("Vehicle rental failed")

            # 6. Return a Vehicle

            elif choice == "6":

                rental_id = int(input("Enter rental ID: "))

                actual_return_date = date.fromisoformat(
                    input("Enter actual return date (YYYY-MM-DD): ")
                )

                result = ser.return_vehicle(
                    rental_id,
                    actual_return_date
                )

                if result:
                    print("Vehicle returned successfully")
                else:
                    print("Vehicle return failed")

            # 7. Customer Rental History

            elif choice == "7":

                customer_id = int(input("Enter customer ID: "))

                rentals = ser.get_customer_rental_history(
                    customer_id
                )

                if rentals:

                    print("\nCustomer Rental History:")

                    for rental in rentals:
                        print(rental)

                else:
                    print("No rental history found")

            # 8. Category-wise Revenue Report

            elif choice == "8":

                reports = ser.category_wise_rental_bookings()

                if reports:

                    print("\nCategory-wise Revenue Report")
                    print("-" * 50)

                    print(
                        f"{'Category ID':<15}"
                        f"{'Category Name':<20}"
                        f"{'Revenue':>15}"
                    )

                    print("-" * 50)

                    for report in reports:

                        category_id, category_name, revenue = report

                        print(
                            f"{category_id:<15}"
                            f"{category_name:<20}"
                            f"{revenue:>15.2f}"
                        )

                else:
                    print("No revenue records  found ")

            # 9. Most Rented Vehicles

            elif choice == "9":

                vehicles = ser.get_most_rented_vehicle()

                if vehicles:

                    print("\nMost Rented Vehicles")
                    print("-" * 70)

                    print(
                        f"{'Vehicle ID':<12}"
                        f"{'Registration No':<20}"
                        f"{'Model':<20}"
                        f"{'Rental Count':>15}"
                    )

                    print("-" * 70)

                    for vehicle in vehicles:

                        vehicle_id, reg_no, model, count = vehicle

                        print(
                            f"{vehicle_id:<12}"
                            f"{reg_no:<20}"
                            f"{model:<20}"
                            f"{count:>15}"
                        )

                else:
                    print("No rental records found")

            # 0. Exit

            elif choice == "0":

                print("Thank you! Exiting application.")
                break

            else:

                print("Invalid choice. Please try again.")

        except ValueError:

            print("Invalid input. Enter a valid number or date.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()