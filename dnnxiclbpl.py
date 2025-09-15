#!/usr/bin/env python3
"""
MySQL SELECT Query Executor
This script connects to a MySQL database and executes a SELECT query.
"""

import mysql.connector
from mysql.connector import Error

def execute_query():
    """Execute a SELECT query on MySQL database"""
    connection = None
    try:
        # Database connection parameters
        connection = mysql.connector.connect(
            host='localhost',
            database='testdb',
            user='user',
            password='password'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            # Sample SELECT query
            query = "SELECT * FROM employees LIMIT 5;"
            cursor.execute(query)
            
            # Fetch and print results
            records = cursor.fetchall()
            print("Showing results from employees table:")
            for row in records:
                print(row)
                
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")

if __name__ == "__main__":
    execute_query()