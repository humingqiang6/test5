import unittest
from flask_api_random import app

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_data_route(self):
        response = self.app.get('/api/data')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, 'application/json')
        
        data = response.get_json()
        self.assertIn('message', data)
        self.assertIn('status', data)
        self.assertIn('data', data)
        self.assertEqual(data['message'], 'Hello, World!')

    def test_status_route(self):
        response = self.app.get('/api/status')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, 'application/json')
        
        data = response.get_json()
        self.assertIn('status', data)
        self.assertIn('version', data)
        self.assertEqual(data['status'], 'running')

if __name__ == '__main__':
    unittest.main()