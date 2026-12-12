import pyodbc


class DBConnection:

    @staticmethod
    def get_connection():

        try:
            connection = pyodbc.connect(
                "DRIVER={ODBC Driver 18 for SQL Server};"
                "SERVER=127.0.0.1,1433;"
                "DATABASE=VehicleRentalDB;"
                "UID=sa;"
                "PWD=YourStrongPassword@2025;"
                "Encrypt=yes;"
                "TrustServerCertificate=yes;",
                timeout=5
            )

            return connection

        except pyodbc.Error as e:

            print("Database connection error:", e)

            return None