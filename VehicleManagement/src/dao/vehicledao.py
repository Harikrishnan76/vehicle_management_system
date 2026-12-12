from abc import ABC , abstractmethod

class VehicleDao(ABC):
    @abstractmethod
    def add_vehicle(self, vehicle):
        pass
    
    @abstractmethod
    def get_vehicle_by_id(self, vehicle_id):
        pass

    @abstractmethod
    def get_vehicle_by_registration_number(self, registration_number):
        pass    
    @abstractmethod
    def get_all_available_vehicles(self):  
        pass
    @abstractmethod
    def update_vehicle_status(self, vehicle_id, status):
        pass