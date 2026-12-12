from src.daoimpl.categorydaoimpl import CustomerDaoImpl
from src.daoimpl.rentalbookingdaoimpl import RentalBookingDaoImpl
from src.daoimpl.vehiclecategorydaoimpl import VehicleCategoryDaoImpl
from src.daoimpl.vehicledaoimpl import VehicleDaoImpl
from src.entity.rental_booking import RentalBooking
from src.service.service import Service

from src.service.service import Service

from src.daoimpl.vehicledaoimpl import VehicleDaoImpl

from src.daoimpl.vehiclecategorydaoimpl import VehicleCategoryDaoImpl

from src.daoimpl.categorydaoimpl import CustomerDaoImpl

from src.daoimpl.rentalbookingdaoimpl import RentalBookingDaoImpl

from src.entity.rental_booking import RentalBooking

class ServiceImpl(Service):

    def __init__(self):
        self.vehicle_dao = VehicleDaoImpl()
        self.vehiclecat_dao = VehicleCategoryDaoImpl()
        self.customers_dao = CustomerDaoImpl()
        self.rent_dao = RentalBookingDaoImpl()

    
    def add_vehicle(self, vehicle):
        existing = self.vehicle_dao.get_vehicle_by_id(vehicle.get_vehicle_id())
        if existing is not None:
            print(f"Vehicle with ID {vehicle.get_vehicle_id()} already exists.")
            return False
        ex = self.vehicle_dao.get_vehicle_by_registration_number(vehicle.get_registration_number())
        if ex is not None:
            print(f"Vehicle with registration number {vehicle.get_registration_number()} already exists.")
            return False
        cat = self.vehiclecat_dao.get_vehicle_category_by_id(vehicle.get_category_id())
        if cat is None:
            print(f"Vehicle category with ID {vehicle.get_category_id()} does not exist.")
            return False
        if vehicle.get_status() != "AVAILABLE":
            vehicle.set_status("AVAILABLE")
        return self.vehicle_dao.add_vehicle(vehicle)
    def get_vehicle_by_id(self, vehicle_id):

        if vehicle_id <= 0:
            print("Invalid vehicle ID")
            return None

        vehicle = self.vehicle_dao.get_vehicle_by_id(vehicle_id)

        if not vehicle:
            print("Vehicle not found")
            return None

        return vehicle
    def register_customer(self, customer):

            existing = self.customers_dao.get_customer_by_id(
                customer.get_customer_id()
            )

            if existing is not None:
                print("Customer already exists")
                return False

            ex = self.customers_dao.get_customers_by_license(
                customer.get_driving_license()
            )

            if ex:
                print("Duplicate licence")
                return False

            if not customer.get_customer_name().strip():
                print("Name invalid")
                return False

            phone = customer.get_phone()

            if len(phone) != 10 or not phone.isdigit():
                print("Phone number invalid")
                return False

            return self.customers_dao.add_customer(customer)
    def get_available_vehicles(self):

        vehicles = self.vehicle_dao.get_all_available_vehicles()

        if vehicles is None:
            print("Unable to retrieve vehicles")
            return None

        if not vehicles:
            print("No vehicles available")
            return []

        return vehicles
                
    def rent_vehicle(self, rental_id, customer_id,
                 vehicle_id, start_date,
                 expected_return_date):

        # 1. Check duplicate rental ID
        existing = self.rent_dao.get_rental_by_id(rental_id)

        if existing:
            print("Rental ID already exists")
            return False

        # 2. Check customer
        customer = self.customers_dao.get_customer_by_id(
            customer_id
        )

        if not customer:
            print("Customer not found")
            return False

        # 3. Check vehicle
        vehicle = self.vehicle_dao.get_vehicle_by_id(
            vehicle_id
        )

        if not vehicle:
            print("Vehicle not found")
            return False

        # 4. Check vehicle availability
        if vehicle.get_status() != "AVAILABLE":
            print("Vehicle is not available")
            return False

        # 5. Validate dates
        if expected_return_date < start_date:
            print("Invalid rental dates")
            return False

        # 6. Retrieve vehicle category
        category = self.vehiclecat_dao.get_vehicle_category_by_id(
            vehicle.get_category_id()
        )

        if not category:
            print("Vehicle category not found")
            return False

        # 7. Retrieve daily rental rate
        daily_rate = category.get_daily_rate()

        # 8. Create rental booking object
        rental = RentalBooking(
            rental_id,
            customer_id,
            vehicle_id,
            start_date,
            expected_return_date,
            None,
            daily_rate,
            None,
            "ACTIVE"
        )

        # 9. Save rental booking
        return self.rent_dao.rent_vehicle(rental)
    def return_vehicle(self, rental_booking_id,
                   actual_return_date):

    # 1. Check rental booking
        rental = self.rent_dao.get_rental_by_id(
            rental_booking_id
        )

        if not rental:
            print("Rental booking not found")
            return False

        # 2. Check rental status
        if rental.get_status() != "ACTIVE":
            print("Rental is already completed")
            return False

        # 3. Validate actual return date
        if actual_return_date < rental.get_startdate():
            print("Invalid return date")
            return False

        # 4. Calculate rental days
        rental_days = (
            actual_return_date - rental.get_startdate()
        ).days + 1

        # 5. Calculate total amount
        total_amount = rental_days * rental.get_daily_rate()

        # 6. Update rental booking
        result = self.rent_dao.return_vehicle(
            rental_booking_id,
            actual_return_date,
            total_amount
        )

        if result:
            print("Vehicle returned successfully")
            print("Rental days:", rental_days)
            print("Total amount:", total_amount)

        return result
    def get_customer_rental_history(self, customer_id):

        customer = self.customers_dao.get_customer_by_id(
            customer_id
        )

        if not customer:
            print("Customer not found")
            return []

        rentals = self.rent_dao.get_customer_rental_history(
            customer_id
        )

        if rentals is None:
            print("Unable to retrieve rental history")
            return None

        if not rentals:
            print("No rental history found")
            return []

        return rentals
    def category_wise_rental_bookings(self):

        reports = self.rent_dao.category_wise_rental_bookings()

        if reports is None:
            print("Unable to retrieve revenue report")
            return None

        if not reports:
            print("No revenue records found")
            return []

        return reports
                
    def get_most_rented_vehicle(self):

        vehicles = self.rent_dao.get_most_rented_vehicle()

        if vehicles is None:
            print("Unable to retrieve rental report")
            return None

        if not vehicles:
            print("No rental records found")
            return []

        return vehicles