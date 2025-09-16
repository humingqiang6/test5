#!/usr/bin/env python3
"""
PostgreSQL Connection Example
This script shows how to connect to a PostgreSQL database using psycopg2.
"""

import psycopg2
from psycopg2 import sql

def connect_to_postgres():
    """
    Example function showing how to connect to PostgreSQL.
    Note: This won't actually connect since we don't have a database running.
    """
    try:
        # Database connection parameters - UPDATE THESE WITH YOUR DETAILS
        connection_params = {
            'dbname': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'host': 'localhost',  # or your database host (e.g., '192.168.1.1')
            'port': '5432'        # default PostgreSQL port
        }
        
        # Establishing the connection
        # conn = psycopg2.connect(**connection_params)
        # In a real application, you would uncomment the line above
        
        print("PostgreSQL connection example:")
        print("Connection parameters:")
        for key, value in connection_params.items():
            print(f"  {key}: {value}")
            
        print("\nTo use this script:")
        print("1. Update the connection parameters with your database details")
        print("2. Uncomment the psycopg2.connect() line")
        print("3. Run the script")
        
    except Exception as e:
        print(f"An error occurred: {e}")

def example_query():
    """
    Example of how to execute queries once connected.
    """
    print("\nQuery execution example:")
    print("# cursor = conn.cursor()")
    print("# cursor.execute('SELECT * FROM your_table')")
    print("# results = cursor.fetchall()")
    print("# for row in results:")
    print("#     print(row)")
    print("# cursor.close()")
    print("# conn.close()")

def main():
    """Main function to run the script."""
    connect_to_postgres()
    example_query()

if __name__ == "__main__":
    main()