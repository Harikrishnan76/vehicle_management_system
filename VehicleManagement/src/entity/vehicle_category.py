class Vehiclecategory:

    def __init__(self,__category_id,__category_name,__daily_rate):
        self.__category_id = __category_id
        self.__category_name = __category_name
        self.__daily_rate = __daily_rate

    def get_category_id(self):
        return self.__category_id

    def get_category_name(self):
        return self.__category_name

    def get_daily_rate(self):
        return self.__daily_rate

    def set_category_id(self, category_id):
        self.__category_id = category_id

    def set_category_name(self, category_name):
        self.__category_name = category_name

    def set_daily_rate(self, daily_rate):
        self.__daily_rate = daily_rate

    def __str__(self):
        return f"VehicleCategory(category_id={self.__category_id}, category_name={self.__category_name}, daily_rate={self.__daily_rate}))"