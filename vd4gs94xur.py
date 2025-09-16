import mysql.connector
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def execute_select_query():
    """Execute a SELECT query on MySQL database"""
    try:
        # Database connection parameters
        config = {
            'user': 'root',
            'password': 'password',
            'host': 'localhost',
            'database': 'testdb',
            'raise_on_warnings': True
        }
        
        # Establish connection
        connection = mysql.connector.connect(**config)
        cursor = connection.cursor()
        
        # Execute SELECT query
        query = "SELECT * FROM users LIMIT 10"
        cursor.execute(query)
        
        # Fetch and print results
        results = cursor.fetchall()
        print("Query Results:")
        for row in results:
            print(row)
            
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        
    finally:
        # Close connections
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    # Generate random filename
    filename = generate_random_filename()
    print(f"Script will be saved as: {filename}")
    
    # Execute the query
    execute_select_query()