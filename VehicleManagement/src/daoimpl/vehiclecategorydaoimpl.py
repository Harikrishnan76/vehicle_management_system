from src.dao.vehiclecategorydao import VehiclecategoryDao
from src.entity.vehicle_category import Vehiclecategory
from src.util.db_connection import DBConnection

class VehicleCategoryDaoImpl(VehiclecategoryDao):

    def get_vehicle_category_by_id(self, category_id):
        connection = DBConnection.get_connection()
        if connection is None:
            raise Exception("Database connection is not established.")
        cursor = None

        try:
            cursor = connection.cursor()
            query = """SELECT * FROM vehicle_categories WHERE category_id = ?"""
            cursor.execute(query, (category_id,))
            row = cursor.fetchone()
            if row:
                category = Vehiclecategory(*row)
                return category
        except Exception as e:
            raise Exception(f"Error occurred while fetching vehicle category: {e}")
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def get_all_vehicle_categories(self):
        connection = DBConnection.get_connection()
        if connection is None:
            raise Exception("Database connection is not established.")
        cursor = None

        try:
            cursor = connection.cursor()
            query = "SELECT * FROM vehicle_categories"
            cursor.execute(query)
            row = cursor.fetchall()
            vehicle_categories = []
            for r in row:
                category = Vehiclecategory(*r)
                vehicle_categories.append(category)
            return vehicle_categories

        except Exception as e:
            raise Exception(f"Error occurred while fetching all vehicle categories: {e}")
        finally:
            if cursor:
                cursor.close()
            connection.close()

            