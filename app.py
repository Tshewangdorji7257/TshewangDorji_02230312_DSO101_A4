"""
Flask Backend Application for CI/CD Pipeline
This is a simple Flask application that demonstrates a working backend
with multiple endpoints for testing and validation.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Store data in memory
data_store = {
    "users": [],
    "posts": []
}


@app.route('/', methods=['GET'])
def home():
    """Home endpoint - returns API status"""
    return jsonify({
        "status": "success",
        "message": "Welcome to the CI/CD Pipeline API",
        "version": "1.0.0",
        "endpoints": {
            "GET /": "This endpoint",
            "GET /health": "Health check",
            "GET /api/users": "Get all users",
            "POST /api/users": "Create a new user",
            "GET /api/posts": "Get all posts",
            "POST /api/posts": "Create a new post"
        }
    }), 200


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "API is running"
    }), 200


@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users"""
    return jsonify({
        "status": "success",
        "data": data_store["users"],
        "count": len(data_store["users"])
    }), 200


@app.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user"""
    try:
        user_data = request.get_json()
        
        # Validate input
        if not user_data or 'name' not in user_data or 'email' not in user_data:
            return jsonify({
                "status": "error",
                "message": "Missing required fields: name and email"
            }), 400
        
        # Create user object
        user = {
            "id": len(data_store["users"]) + 1,
            "name": user_data["name"],
            "email": user_data["email"]
        }
        
        data_store["users"].append(user)
        
        return jsonify({
            "status": "success",
            "message": "User created successfully",
            "data": user
        }), 201
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/api/posts', methods=['GET'])
def get_posts():
    """Get all posts"""
    return jsonify({
        "status": "success",
        "data": data_store["posts"],
        "count": len(data_store["posts"])
    }), 200


@app.route('/api/posts', methods=['POST'])
def create_post():
    """Create a new post"""
    try:
        post_data = request.get_json()
        
        # Validate input
        if not post_data or 'title' not in post_data or 'content' not in post_data:
            return jsonify({
                "status": "error",
                "message": "Missing required fields: title and content"
            }), 400
        
        # Create post object
        post = {
            "id": len(data_store["posts"]) + 1,
            "title": post_data["title"],
            "content": post_data["content"]
        }
        
        data_store["posts"].append(post)
        
        return jsonify({
            "status": "success",
            "message": "Post created successfully",
            "data": post
        }), 201
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/api/calculate', methods=['POST'])
def calculate():
    """Simple calculation endpoint"""
    try:
        data = request.get_json()
        num1 = data.get('num1')
        num2 = data.get('num2')
        operation = data.get('operation', 'add')
        
        if num1 is None or num2 is None:
            return jsonify({
                "status": "error",
                "message": "Missing num1 or num2"
            }), 400
        
        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return jsonify({
                    "status": "error",
                    "message": "Cannot divide by zero"
                }), 400
            result = num1 / num2
        else:
            return jsonify({
                "status": "error",
                "message": "Invalid operation"
            }), 400
        
        return jsonify({
            "status": "success",
            "num1": num1,
            "num2": num2,
            "operation": operation,
            "result": result
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/api/sum', methods=['GET'])
def sum_numbers():
    """Simple sum endpoint that always works"""
    result = 1 + 1
    return jsonify({
        "status": "success",
        "operation": "1 + 1",
        "result": result
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "status": "error",
        "message": "Internal server error"
    }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
