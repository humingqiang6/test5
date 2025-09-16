import sys
import os
sys.path.append('/workspace')

# Import the Flask app
import flask_app_12345 as app_module

# Create test client
app = app_module.app
app.testing = True
client = app.test_client()

# Test the home route
response = client.get('/')
print("Home route response:", response.data.decode())

# Test the JSON route
response = client.get('/api/data')
print("JSON route status:", response.status_code)
print("JSON route response:", response.data.decode())