"""
Unit tests for the Flask application
Using pytest framework
"""

import pytest
import json
from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHomeEndpoint:
    """Test cases for the home endpoint"""
    
    def test_home(self, client):
        """Test home endpoint returns 200"""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_home_response_format(self, client):
        """Test home endpoint response format"""
        response = client.get('/')
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert 'message' in data
        assert data['version'] == '1.0.0'
    
    def test_home_contains_endpoints(self, client):
        """Test home response contains endpoint list"""
        response = client.get('/')
        data = json.loads(response.data)
        assert 'endpoints' in data
        assert isinstance(data['endpoints'], dict)


class TestHealthCheck:
    """Test cases for the health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'


class TestSimpleOperations:
    """Test cases for simple operations"""
    
    def test_simple_addition(self):
        """Test 1 + 1 = 2"""
        assert 1 + 1 == 2
    
    def test_sum_endpoint(self, client):
        """Test sum endpoint"""
        response = client.get('/api/sum')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['result'] == 2
        assert data['status'] == 'success'


class TestUsersEndpoint:
    """Test cases for users API endpoints"""
    
    def test_get_users_empty(self, client):
        """Test getting empty users list"""
        response = client.get('/api/users')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['count'] == 0
    
    def test_create_user_success(self, client):
        """Test creating a user successfully"""
        user_data = {
            'name': 'John Doe',
            'email': 'john@example.com'
        }
        response = client.post('/api/users',
                             data=json.dumps(user_data),
                             content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['name'] == 'John Doe'
        assert data['data']['email'] == 'john@example.com'
    
    def test_create_user_missing_name(self, client):
        """Test creating user without name"""
        user_data = {'email': 'john@example.com'}
        response = client.post('/api/users',
                             data=json.dumps(user_data),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['status'] == 'error'
    
    def test_create_user_missing_email(self, client):
        """Test creating user without email"""
        user_data = {'name': 'John Doe'}
        response = client.post('/api/users',
                             data=json.dumps(user_data),
                             content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['status'] == 'error'


class TestPostsEndpoint:
    """Test cases for posts API endpoints"""
    
    def test_get_posts_empty(self, client):
        """Test getting empty posts list"""
        response = client.get('/api/posts')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['count'] == 0
    
    def test_create_post_success(self, client):
        """Test creating a post successfully"""
        post_data = {
            'title': 'Test Post',
            'content': 'This is a test post'
        }
        response = client.post('/api/posts',
                             data=json.dumps(post_data),
                             content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['title'] == 'Test Post'
    
    def test_create_post_missing_title(self, client):
        """Test creating post without title"""
        post_data = {'content': 'This is a test'}
        response = client.post('/api/posts',
                             data=json.dumps(post_data),
                             content_type='application/json')
        assert response.status_code == 400


class TestCalculateEndpoint:
    """Test cases for calculation endpoint"""
    
    def test_calculate_add(self, client):
        """Test addition calculation"""
        data = {'num1': 5, 'num2': 3, 'operation': 'add'}
        response = client.post('/api/calculate',
                             data=json.dumps(data),
                             content_type='application/json')
        assert response.status_code == 200
        result = json.loads(response.data)
        assert result['result'] == 8
    
    def test_calculate_subtract(self, client):
        """Test subtraction calculation"""
        data = {'num1': 10, 'num2': 3, 'operation': 'subtract'}
        response = client.post('/api/calculate',
                             data=json.dumps(data),
                             content_type='application/json')
        assert response.status_code == 200
        result = json.loads(response.data)
        assert result['result'] == 7
    
    def test_calculate_multiply(self, client):
        """Test multiplication calculation"""
        data = {'num1': 4, 'num2': 5, 'operation': 'multiply'}
        response = client.post('/api/calculate',
                             data=json.dumps(data),
                             content_type='application/json')
        assert response.status_code == 200
        result = json.loads(response.data)
        assert result['result'] == 20
    
    def test_calculate_divide(self, client):
        """Test division calculation"""
        data = {'num1': 20, 'num2': 4, 'operation': 'divide'}
        response = client.post('/api/calculate',
                             data=json.dumps(data),
                             content_type='application/json')
        assert response.status_code == 200
        result = json.loads(response.data)
        assert result['result'] == 5
    
    def test_calculate_divide_by_zero(self, client):
        """Test division by zero error"""
        data = {'num1': 10, 'num2': 0, 'operation': 'divide'}
        response = client.post('/api/calculate',
                             data=json.dumps(data),
                             content_type='application/json')
        assert response.status_code == 400
        result = json.loads(response.data)
        assert 'Cannot divide by zero' in result['message']


class TestErrorHandling:
    """Test cases for error handling"""
    
    def test_404_not_found(self, client):
        """Test 404 error for non-existent endpoint"""
        response = client.get('/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['status'] == 'error'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
