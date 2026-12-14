import mysql.connector
from mysql.connector import Error


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="1234",
            database="smart_inventory_db"
        )

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")
            return connection

    except Error as e:
        print("Database Connection Error:", e)

    return None