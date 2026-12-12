class RentalBooking:
    def __init__(self, __booking_id, __customer_id, __vehicle_id, __start_date, __expectedreturn_date,__actualreturn_date,__daily_rate, 
                 __total_amount,__status):
        self.__booking_id = __booking_id
        self.__customer_id = __customer_id
        self.__vehicle_id = __vehicle_id
        self.__startdate = __start_date
        self.__expectedreturndate = __expectedreturn_date
        self.__actualreturndate = __actualreturn_date
        self.__daily_rate = __daily_rate
        self.__totalamount = __total_amount
        self.__status = __status

    def get_booking_id(self):
        return self.__booking_id
    def get_customer_id(self):
        return self.__customer_id
    def get_vehicle_id(self):
        return self.__vehicle_id
    def get_startdate(self):
        return self.__startdate 
    def get_expectedreturndate(self):
        return self.__expectedreturndate
    def get_actualreturndate(self):
        return self.__actualreturndate
    def get_daily_rate(self):
        return self.__daily_rate
    def get_totalamount(self):
        return self.__totalamount
    def get_status(self):
        return self.__status    

    def set_booking_id(self, booking_id):
        self.__booking_id = booking_id
    def set_customer_id(self,customer_id):
        self.__customer_id= customer_id
    def set_vehicle_id(self,vehicle_id):
        self.__vehicle_id= vehicle_id
    def set_startdate(self,start_date):
        self.__startdate = start_date
    def set_expectedreturndate(self,expectedreturn_date):
        self.__expectedreturndate = expectedreturn_date
    def set_actualreturndate(self,actualreturn_date):
        self.__actualreturndate = actualreturn_date
    def set_daily_rate(self,daily_rate):
        self.__daily_rate = daily_rate
    def set_totalamount(self,total_amount):
        self.__totalamount = total_amount
    def set_status(self,status):
        self.__status = status

    def __str__(self):
        return f"RentalBooking(booking_id={self.__booking_id}, customer_id={self.__customer_id}, vehicle_id={self.__vehicle_id}, daily_rate={self.__daily_rate})"