from abc import ABC , abstractmethod

class RentalBookingDao(ABC):
    @abstractmethod
    def rent_vehicle(self, rental_booking):
        pass

    @abstractmethod
    def get_rental_by_id(self, booking_id):
        pass

    @abstractmethod
    def return_vehicle(self, rental_booking_id, actual_return_date,total_amount, status):
        pass

    @abstractmethod
    def get_customer_rental_history(self, customer_id):
        pass
    @abstractmethod
    def category_wise_rental_bookings(self, category_id):
        pass

    @abstractmethod
    def get_most_rented_vehicle(self):
        pass
