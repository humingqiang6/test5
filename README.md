# test5

# Flask JSON API Application

## Files:
- `flask_app_12345.py` - Main Flask application with JSON endpoint
- `test_flask_app.py` - Test script for the Flask application

## Flask Application Details:
The Flask application (`flask_app_12345.py`) contains:
1. A home route at `/`
2. A JSON API endpoint at `/api/data` that returns:
   ```json
   {
     "message": "Hello, World!",
     "status": "success",
     "data": {
       "id": 123,
       "name": "Sample Data",
       "items": ["item1", "item2", "item3"]
     }
   }
   ```

## How to Run:
1. Install Flask: `pip install flask`
2. Run the application: `python flask_app_12345.py`
3. Visit http://127.0.0.1:5000/ for the home page
4. Visit http://127.0.0.1:5000/api/data for the JSON endpoint