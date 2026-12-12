from src.dao.vehicledao import VehicleDao
from src.util.db_connection import DBConnection
from src.entity.vehicle import Vehicle

class VehicleDaoImpl(VehicleDao):
    def add_vehicle(self, vehicle):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return False
        cursor =None
        try:
            cursor = connection.cursor()
            query = query = """
INSERT INTO vehicles
(vehicle_id, registration_number, model, category_id, status)
VALUES (?, ?, ?, ?, ?)
"""
            values = (vehicle.get_vehicle_id(), vehicle.get_registration_number(), vehicle.get_model(), vehicle.get_category_id(), vehicle.get_status())
            cursor.execute(query, values)
            connection.commit()
            return True
        except Exception as e:
            print(f"Error adding vehicle: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_vehicle_by_id(self, vehicle_id):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return None
        cursor = None
        try:
            cursor = connection.cursor()
            query = "SELECT * FROM vehicles WHERE vehicle_id = ?"

            cursor.execute(query, (vehicle_id,))
            result = cursor.fetchone()
            if result:
                return Vehicle(*result)
            else:
                return None
        except Exception as e:
            print(f"Error retrieving vehicle by ID: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_vehicle_by_registration_number(self, registration_number):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return None
        cursor = None
        try:
            cursor = connection.cursor()
            query = """
SELECT * FROM vehicles
WHERE registration_number = ?
"""
            cursor.execute(query, (registration_number,))
            result = cursor.fetchone()
            if result:
                return Vehicle(*result)
            else:
                return None
        except Exception as e:
            print(f"Error retrieving vehicle by registration number: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_all_available_vehicles(self):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return []
        cursor = None
        try:
            cursor = connection.cursor()
            query = """SELECT * FROM vehicles WHERE status = 'AVAILABLE'"""
            cursor.execute(query)
            results = cursor.fetchall()
            res =[]
            for row in results:
                res.append(Vehicle(*row))
            return res
        except Exception as e:
            print(f"Error retrieving available vehicles: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
    def update_vehicle_status(self, vehicle_id, status):
        connection = DBConnection.get_connection()
        if connection is None:
            print("Failed to establish database connection.")
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = "UPDATE vehicles SET status = ? WHERE vehicle_id = ?"
            cursor.execute(query, (status, vehicle_id))
            connection.commit()
            return True
        except Exception as e:
            print(f"Error updating vehicle status: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()