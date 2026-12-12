class Vehicle:
    def __init__(self , __vehicle_id , __registration_number , __model,__category_id,__status
    ):
        self.__vehicle_id = __vehicle_id
        self.__registration_number = __registration_number
        self.__model = __model
        self.__category_id = __category_id
        self.__status = __status

    def get_vehicle_id(self):
        return self.__vehicle_id

    def get_registration_number(self):
        return self.__registration_number

    def get_category_id(self):
        return self.__category_id

    def get_model(self):
        return self.__model

    def get_status(self):
        return self.__status

    def set_vehicle_id(self, vehicle_id):
        self.__vehicle_id = vehicle_id

    def set_registration_number(self, registration_number):
        self.__registration_number = registration_number

    def set_category_id(self, category_id):
        self.__category_id = category_id

    def set_model(self, model):
        self.__model = model

    def set_status(self, status):
        self.__status = status

    def __str__(self):
        return f"Vehicle(vehicle_id={self.__vehicle_id}, registration_number={self.__registration_number}, category_id={self.__category_id}, model={self.__model}, status={self.__status})"