from abc import ABC , abstractmethod

class VehiclecategoryDao(ABC):

    @abstractmethod
    def get_vehicle_category_by_id(self, category_id):
        pass

    @abstractmethod
    def get_all_vehicle_categories(self):  
        pass