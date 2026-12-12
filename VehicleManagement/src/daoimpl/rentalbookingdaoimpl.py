from src.dao.rentalbookingdao import RentalBookingDao
from src.entity.rental_booking import RentalBooking
from src.util.db_connection import DBConnection


class RentalBookingDaoImpl(RentalBookingDao):

    # 1. Get rental booking by ID

    def get_rental_by_id(self, rental_id):

        connection = DBConnection.get_connection()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT * FROM rental_bookings
                WHERE rental_id = ?
            """

            cursor.execute(query, (rental_id,))

            result = cursor.fetchone()

            if result:
                return RentalBooking(*result)

            return None

        except Exception as e:
            print("Error retrieving rental:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # 2. Rent vehicle

    def rent_vehicle(self, rental_booking):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        cursor = None

        try:

            cursor = connection.cursor()

            update_query = """
                UPDATE vehicles
                SET status = 'RENTED'
                WHERE vehicle_id = ?
                AND status = 'AVAILABLE'
            """

            cursor.execute(
                update_query,
                (rental_booking.get_vehicle_id(),)
            )

            if cursor.rowcount != 1:
                raise Exception("Vehicle is not available")

            insert_query = """
                INSERT INTO rental_bookings
                (
                    rental_id,
                    customer_id,
                    vehicle_id,
                    start_date,
                    expected_return_date,
                    actual_return_date,
                    daily_rental_rate,
                    total_amount,
                    status
                )
                VALUES (?, ?, ?, ?, ?,
                        ?, ?, ?, ?)
            """

            values = (
                rental_booking.get_booking_id(),
                rental_booking.get_customer_id(),
                rental_booking.get_vehicle_id(),
                rental_booking.get_startdate(),
                rental_booking.get_expectedreturndate(),
                None,
                rental_booking.get_daily_rate(),
                None,
                "ACTIVE"
            )

            cursor.execute(insert_query, values)

            connection.commit()

            return True

        except Exception as e:
            connection.rollback()

            print("Error renting vehicle:", e)

            return False

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # 3. Return vehicle

    def return_vehicle(
        self, rental_id, actual_return_date, total_amount
    ):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        cursor = None

        try:

            cursor = connection.cursor()

            select_query = """
                SELECT vehicle_id, start_date
                FROM rental_bookings
                WHERE rental_id = ?
                AND status = 'ACTIVE'
            """

            cursor.execute(select_query, (rental_id,))

            result = cursor.fetchone()

            if result is None:
                raise Exception("Active rental not found")

            vehicle_id = result[0]
            start_date = result[1]

            if actual_return_date < start_date:
                raise Exception("Invalid return date")

            rental_query = """
                UPDATE rental_bookings
                SET actual_return_date = ?,
                    total_amount = ?,
                    status = 'COMPLETED'
                WHERE rental_id = ?
                AND status = 'ACTIVE'
            """

            cursor.execute(
                rental_query,
                (
                    actual_return_date,
                    total_amount,
                    rental_id
                )
            )

            if cursor.rowcount != 1:
                raise Exception("Rental update failed")

            vehicle_query = """
                UPDATE vehicles
                SET status = 'AVAILABLE'
                WHERE vehicle_id = ?
                AND status = 'RENTED'
            """

            cursor.execute(vehicle_query, (vehicle_id,))

            if cursor.rowcount != 1:
                raise Exception("Vehicle status update failed")

            connection.commit()

            return True

        except Exception as e:
            connection.rollback()

            print("Error returning vehicle:", e)

            return False

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # 4. Customer rental history

    def get_customer_rental_history(self, customer_id):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT * FROM rental_bookings
                WHERE customer_id = ?
                ORDER BY start_date DESC
            """

            cursor.execute(query, (customer_id,))

            results = cursor.fetchall()

            return [
                RentalBooking(*result)
                for result in results
            ]

        except Exception as e:
            print("Error retrieving rental history:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # 5. Category-wise revenue report

    def category_wise_rental_bookings(self):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT
                    vc.category_id,
                    vc.category_name,
                    SUM(rb.total_amount) AS total_revenue

                FROM rental_bookings rb

                JOIN vehicles v
                    ON rb.vehicle_id = v.vehicle_id

                JOIN vehicle_categories vc
                    ON v.category_id = vc.category_id

                WHERE rb.status = 'COMPLETED'

                GROUP BY
                    vc.category_id,
                    vc.category_name

                ORDER BY total_revenue DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            print("Error retrieving category revenue:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # 6. Most rented vehicles report

    def get_most_rented_vehicle(self):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT
                    v.vehicle_id,
                    v.registration_number,
                    v.model,
                    COUNT(rb.rental_id) AS rental_count

                FROM rental_bookings rb

                JOIN vehicles v
                    ON rb.vehicle_id = v.vehicle_id

                GROUP BY
                    v.vehicle_id,
                    v.registration_number,
                    v.model

                ORDER BY rental_count DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as e:
            print("Error retrieving most rented vehicles:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            connection.close()