class Customer:
    def __init__(self, __customer_id, __customer_name, __phone, __driving_license):
        self.__customer_id = __customer_id
        self.__customer_name = __customer_name
        self.__phone = __phone
        self.__driving_license = __driving_license
        

    def get_customer_id(self):
        return self.__customer_id

    def get_customer_name(self):
        return self.__customer_name

    def get_driving_license(self):
        return self.__driving_license

    def get_phone(self):
        return self.__phone

    def set_customer_id(self, customer_id):
        self.__customer_id = customer_id

    def set_customer_name(self, customer_name):
        self.__customer_name = customer_name

    def set_driving_license(self, driving_license):
        self.__driving_license = driving_license

    def set_phone(self, phone):
        self.__phone = phone

    def __str__(self):
        return f"Customer(customer_id={self.__customer_id}, customer_name={self.__customer_name}, driving_license={self.__driving_license}, phone={self.__phone})"