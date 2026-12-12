from abc import ABC , abstractmethod

class Service(ABC):

    @abstractmethod
    def add_vehicle(self, vehicle):
        pass

    @abstractmethod
    def get_vehicle_by_id(self, vehicle_id):
        pass

    @abstractmethod
    def register_customer(self, customer):
        pass

    @abstractmethod
    def get_available_vehicles(self):
        pass

    @abstractmethod
    def rent_vehicle(self, rental_id,customer_id,vehicle_id,start_date,
                 expected_return_date):
        pass

    @abstractmethod
    def return_vehicle(self, rental_booking_id, actual_return_date):
        pass

    @abstractmethod
    def get_customer_rental_history(self, customer_id):
        pass

    @abstractmethod
    def category_wise_rental_bookings(self):
        pass

    @abstractmethod
    def get_most_rented_vehicle(self):
        pass