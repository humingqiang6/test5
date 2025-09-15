import psycopg2
from psycopg2 import sql

def connect_to_postgresql():
    """
    Connect to PostgreSQL database
    """
    try:
        # Database connection parameters
        connection_params = {
            'host': 'localhost',
            'database': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'port': '5432'
        }
        
        # Establish connection
        connection = psycopg2.connect(**connection_params)
        print("Connected to PostgreSQL database successfully!")
        
        # Create cursor
        cursor = connection.cursor()
        
        # Execute a simple query
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version}")
        
        # Close cursor and connection
        cursor.close()
        connection.close()
        print("Database connection closed.")
        
    except (Exception, psycopg2.Error) as error:
        print(f"Error while connecting to PostgreSQL: {error}")

if __name__ == "__main__":
    connect_to_postgresql()