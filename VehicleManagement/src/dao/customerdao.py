from abc import ABC , abstractmethod

class CustomerDao(ABC):
    @abstractmethod
    def add_customer(self, customer):
        pass

    @abstractmethod
    def get_customer_by_id(self, customer_id):
        pass

    @abstractmethod
    def get_customers_by_license(self, license_number):
        pass