from src.dao.customerdao import CustomerDao
from src.util.db_connection import DBConnection
from src.entity.customer import Customer


class CustomerDaoImpl(CustomerDao):
    
    def add_customer(self, customer):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = """INSERT INTO customers (customer_id, customer_name, phone_number, driving_license_number) VALUES (?, ?, ?, ?)"""
            values = (customer.get_customer_id(), customer.get_customer_name(), customer.get_phone(), customer.get_driving_license())
            cursor.execute(query, values)
            connection.commit()
            print("Customer added successfully.")
            return True
        except Exception as e:
            print(f"Error adding customer: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_customer_by_id(self, customer_id):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return None
        cursor = None
        try:
            cursor = connection.cursor()
            query = """SELECT * FROM customers WHERE customer_id = ?"""
            cursor.execute(query, (customer_id,))
            result = cursor.fetchone()
            if result:
                return Customer(*result)
            else:
                return None
        except Exception as e:
            print(f"Error retrieving customer by ID: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_customers_by_license(self, license_number):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return []
        cursor = None
        try:
            cursor = connection.cursor()
            query = """SELECT * FROM customers WHERE driving_license_number = ?"""
            cursor.execute(query, (license_number,))
            results = cursor.fetchall()
            if results:
                return [Customer(*result) for result in results]
            else:
                return None
        except Exception as e:
            print(f"Error retrieving customers by license number: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()