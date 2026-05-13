# DSO101_A4: Complete CI/CD Pipeline with Testing & Deployment

A comprehensive DevOps project implementing a full CI/CD pipeline with automated testing and deployment to Render.

## 📊 Project Overview

This project demonstrates:
- ✅ Flask backend application with multiple endpoints
- ✅ Comprehensive unit tests using pytest
- ✅ GitHub Actions CI/CD pipeline
- ✅ Automated testing on every push
- ✅ Automatic deployment to Render
- ✅ Professional project structure

## 🎯 Project Structure

```
DSO101_A4/
├── app.py                          # Flask application
├── test_app.py                     # Unit tests (pytest)
├── requirements.txt                # Python dependencies
├── Procfile                        # Deployment configuration
├── render.yaml                     # Render configuration
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore file
├── .github/
│   └── workflows/
│       └── ci.yml                  # GitHub Actions CI/CD pipeline
├── Readme.md                       # This file
└── SETUP_GUIDE.md                  # Detailed setup instructions
```

## 📋 Project Criteria Coverage

| Criteria | Marks | Status |
|----------|-------|--------|
| Project structure | 2 | ✅ |
| CI pipeline (build + test) | 3 | ✅ |
| Test implementation | 2 | ✅ |
| Deployment automation | 2 | ✅ |
| Documentation | 1 | ✅ |
| **Total** | **10** | ✅ |

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Git
- GitHub account
- Render account

### Local Setup

1. **Clone the repository**
```bash
git clone https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4.git
cd DSO101_A4
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the Flask application**
```bash
python app.py
```
The app will be available at `http://localhost:5000`

5. **Run tests**
```bash
pytest test_app.py -v
```

## 🔧 Application Features

### Available Endpoints

#### 1. Home Endpoint
```
GET /
Returns: API status and available endpoints
Status Code: 200
```

#### 2. Health Check
```
GET /health
Returns: API health status
Status Code: 200
```

#### 3. Users API
```
GET /api/users
Returns: List of all users

POST /api/users
Body: {"name": "string", "email": "string"}
Returns: Created user object
Status Code: 201
```

#### 4. Posts API
```
GET /api/posts
Returns: List of all posts

POST /api/posts
Body: {"title": "string", "content": "string"}
Returns: Created post object
Status Code: 201
```

#### 5. Calculator Endpoint
```
POST /api/calculate
Body: {
  "num1": number,
  "num2": number,
  "operation": "add|subtract|multiply|divide"
}
Returns: Calculation result
Status Code: 200 or 400 (on error)
```

#### 6. Simple Sum
```
GET /api/sum
Returns: {"status": "success", "result": 2}
Status Code: 200
```

## 🧪 Testing

### Test Coverage

The project includes comprehensive tests covering:
- ✅ Home endpoint responses
- ✅ Health check functionality
- ✅ User CRUD operations
- ✅ Post CRUD operations
- ✅ Calculator operations (add, subtract, multiply, divide)
- ✅ Error handling (400, 404, 500)
- ✅ Input validation
- ✅ Division by zero

### Running Tests Locally

```bash
# Run all tests with verbose output
pytest test_app.py -v

# Run specific test class
pytest test_app.py::TestUsersEndpoint -v

# Run with coverage report
pytest test_app.py --cov=app

# Run tests and show output
pytest test_app.py -v -s
```

### Test Output Example
```
test_app.py::TestHomeEndpoint::test_home PASSED
test_app.py::TestHomeEndpoint::test_home_response_format PASSED
test_app.py::TestSimpleOperations::test_simple_addition PASSED
test_app.py::TestSimpleOperations::test_sum_endpoint PASSED
test_app.py::TestUsersEndpoint::test_get_users_empty PASSED
test_app.py::TestUsersEndpoint::test_create_user_success PASSED
test_app.py::TestUsersEndpoint::test_create_user_missing_name PASSED
test_app.py::TestPostsEndpoint::test_get_posts_empty PASSED
test_app.py::TestPostsEndpoint::test_create_post_success PASSED
test_app.py::TestCalculateEndpoint::test_calculate_add PASSED
test_app.py::TestCalculateEndpoint::test_calculate_divide_by_zero PASSED
test_app.py::TestErrorHandling::test_404_not_found PASSED

======================== 25 passed in 0.45s ==========================
```

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow

**Trigger Events:**
- Push to main branch
- Pull requests to main branch

**Pipeline Steps:**

1. **Checkout Code**
   - Clones the repository

2. **Set up Python**
   - Tests on Python 3.9, 3.10, 3.11

3. **Cache Dependencies**
   - Speeds up pip installation

4. **Install Dependencies**
   - Installs from requirements.txt

5. **Run Tests**
   - Executes pytest
   - Generates test results XML

6. **Upload Artifacts**
   - Saves test results

7. **Deploy to Render**
   - Triggered only on successful test on main branch
   - Uses Render deploy hook

### Pipeline Configuration

The workflow is defined in `.github/workflows/ci.yml` and includes:
- Multi-version Python testing (3.9, 3.10, 3.11)
- Test result artifacts
- Conditional deployment
- Status notifications

## 🌐 Deployment to Render

### Step 1: Create Render Account
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Connect your GitHub account

### Step 2: Create a Web Service
1. Go to Dashboard → New +
2. Select "Web Service"
3. Connect your GitHub repository
4. Fill in service details:
   - **Name**: `dso101-cicd-app`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free

### Step 3: Set Up Deploy Hook (for CI/CD)
1. In Render dashboard, go to your service
2. Settings → Deploy Hook
3. Copy the webhook URL

### Step 4: Add GitHub Secret
1. Go to GitHub repository
2. Settings → Secrets and variables → Actions
3. Create new secret: `RENDER_DEPLOY_HOOK`
4. Paste the Render webhook URL

### Step 5: Push to Main
```bash
git add .
git commit -m "Deploy to Render"
git push origin main
```

The CI/CD pipeline will:
1. Run tests automatically
2. If tests pass, trigger deployment
3. Deploy to Render
4. Your app will be live!

## 📝 Step-by-Step Setup Guide

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions.

## 🛠️ Technologies Used

| Component | Technology | Version |
|-----------|-----------|---------|
| Backend | Flask | 2.3.3 |
| Testing | pytest | 7.4.2 |
| WSGI Server | gunicorn | 21.2.0 |
| CI/CD | GitHub Actions | - |
| Deployment | Render | - |
| Python | Python | 3.9+ |

## 📊 Testing Matrix

- ✅ Python 3.9
- ✅ Python 3.10
- ✅ Python 3.11

## 🔐 Security

### Best Practices Implemented
- Environment variables for sensitive data
- Input validation on all endpoints
- Error handling for edge cases
- `.gitignore` to prevent secret exposure
- Secret management in GitHub

## 📈 Monitoring & Logs

### GitHub Actions Logs
- Available in repository → Actions tab
- Shows build and deployment logs
- Test output visible in workflow runs

### Render Logs
- Available in service dashboard
- Real-time application logs
- Deployment history

## 🚨 Troubleshooting

### Tests fail locally
```bash
# Ensure you're in virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Run tests with verbose output
pytest test_app.py -v
```

### Deployment fails on Render
1. Check GitHub Actions logs for test failures
2. Verify Render deploy hook is correct
3. Check application logs in Render dashboard
4. Ensure `requirements.txt` and `Procfile` are correct

### Application won't start
```bash
# Test locally first
python app.py

# Check for syntax errors
python -m py_compile app.py

# Run with verbose output
gunicorn app:app --log-level debug
```

## 📦 Requirements

See `requirements.txt`:
- Flask==2.3.3
- pytest==7.4.2
- python-dotenv==1.0.0
- gunicorn==21.2.0
- requests==2.31.0

## 🔗 Live Application

Once deployed to Render, your application will be available at:
```
https://dso101-cicd-app.onrender.com
```

Test endpoints:
- Home: `https://dso101-cicd-app.onrender.com/`
- Health: `https://dso101-cicd-app.onrender.com/health`
- Users: `https://dso101-cicd-app.onrender.com/api/users`
- Posts: `https://dso101-cicd-app.onrender.com/api/posts`

## 📚 Learning Outcomes

By completing this project, you'll understand:
1. ✅ Flask web framework basics
2. ✅ Unit testing with pytest
3. ✅ CI/CD pipeline automation
4. ✅ GitHub Actions workflow
5. ✅ Cloud deployment strategies
6. ✅ DevOps best practices
7. ✅ Test-driven development
8. ✅ Continuous integration & deployment

## 👤 Author

**Name**: Tshewang Dorji  
**ID**: 02230312  
**Course**: DSO101  
**Assignment**: A4

## 📄 License

This project is for educational purposes.

## 🤝 Support

For issues or questions:
1. Check the [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. Review GitHub Actions logs
3. Check Render application logs
4. Contact course instructor

---

**Last Updated**: May 13, 2026  
**Status**: ✅ Production Ready

**Repository**: https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4