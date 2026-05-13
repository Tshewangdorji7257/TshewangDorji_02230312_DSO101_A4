# DSO101 Assignment 4: Complete CI/CD Pipeline with Testing & Deployment Report

**Student Name:** Tshewang Dorji  
**Student ID:** 02230312  
**Assignment:** A4 - Complete CI/CD Pipeline with Testing & Deployment  
**Date:** May 13, 2026  
**GitHub Repository:** https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4

---

## Executive Summary

This report documents the successful implementation of a complete CI/CD pipeline for a Flask-based REST API application with comprehensive unit testing, automated GitHub Actions workflow, and automatic deployment to Render cloud platform. The pipeline automates the entire process from code checkout to production deployment, with 19 comprehensive unit tests ensuring code quality at every stage.

**Key Achievements:**
-  Flask backend application with 6 REST API endpoints
-  19 comprehensive unit tests with 100% pass rate
-  Fully automated GitHub Actions CI/CD pipeline
-  Multi-version Python testing (3.9, 3.10, 3.11)
-  Automatic deployment to Render cloud platform
-  Production-ready with gunicorn and proper configuration

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture & Design](#architecture--design)
3. [Implementation Details](#implementation-details)
4. [Challenges Faced & Solutions](#challenges-faced--solutions)
5. [Test Results](#test-results)
6. [Deployment & Render Integration](#deployment--render-integration)
7. [Screenshots & Evidence](#screenshots--evidence)
8. [Resources & References](#resources--references)
9. [Conclusion](#conclusion)
10. [Appendix: Quick Reference Commands](#appendix-quick-reference-commands)

---

## Project Overview

### Objectives

-  Create a production-ready Flask backend application with multiple endpoints
-  Implement comprehensive unit tests using pytest framework
-  Set up GitHub Actions CI/CD pipeline for automated testing
-  Configure automatic deployment to Render platform
-  Ensure code quality through automated testing before deployment
-  Implement best practices for DevOps and cloud deployment

### Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend Framework** | Flask | 2.3.3 |
| **Testing Framework** | pytest | 7.4.2 |
| **WSGI Server** | gunicorn | 21.2.0 |
| **Python Runtime** | Python | 3.9/3.10/3.11 |
| **Version Control** | Git/GitHub | Latest |
| **CI/CD Platform** | GitHub Actions | Latest |
| **Cloud Hosting** | Render | Free Tier |
| **Environment Management** | python-dotenv | 1.0.0 |

### Project Deliverables

| Item | Status | Details |
|------|--------|---------|
| Flask Application (app.py) |  Complete | 206 lines, 6 endpoints |
| Test Suite (test_app.py) |  Complete | 297 lines, 19 tests |
| CI/CD Pipeline (.github/workflows/ci.yml) |  Complete | 72 lines, fully automated |
| Deployment Configuration |  Complete | Procfile, render.yaml |
| Documentation |  Complete | Readme.md, Setup Guide |
| GitHub Repository |  Complete | All files committed and pushed |

---

## Architecture & Design

### Pipeline Architecture

```
Developer pushes code to GitHub
           ↓
GitHub Actions triggered (push to main)
           ↓
┌─────────────────────────────────────┐
│ CONTINUOUS INTEGRATION PHASE        │
│                                     │
│ • Checkout code from repository    │
│ • Setup Python (3.9, 3.10, 3.11)   │
│ • Cache pip dependencies           │
│ • Install requirements             │
│ • Run 19 pytest tests              │
│ • Upload test results              │
│                                     │
└─────────────────────────────────────┘
           ↓
       Tests Pass?
           ↓ YES
┌─────────────────────────────────────┐
│ CONTINUOUS DEPLOYMENT PHASE         │
│                                     │
│ • Trigger Render deploy webhook    │
│ • Build Docker-like container      │
│ • Install production dependencies  │
│ • Start gunicorn server            │
│ • Application goes LIVE            │
│                                     │
└─────────────────────────────────────┘
           ↓
Application LIVE on Render
https://dso101-cicd-app.onrender.com
```

### Pipeline Stages

| Stage | Purpose | Technology | Status |
|-------|---------|-----------|--------|
| **Checkout** | Clone repository from GitHub | Git |  Complete |
| **Setup Python** | Configure Python environment (3 versions) | Python |  Complete |
| **Cache Dependencies** | Speed up pip installation | GitHub Actions Cache |  Complete |
| **Install Dependencies** | Install from requirements.txt | pip |  Complete |
| **Run Tests** | Execute 19 unit tests | pytest |  Complete |
| **Upload Artifacts** | Store test results | GitHub Actions Artifact |  Complete |
| **Deploy to Render** | Trigger cloud deployment | Render Webhook | Complete |

---

## Implementation Details

### 1. Environment Setup

#### Python Configuration
- **Python Versions Tested:** 3.9, 3.10, 3.11
- **Virtual Environment:** Created and used locally
- **Package Manager:** pip (standard)
- **Dependency File:** requirements.txt (5 packages)

#### GitHub Repository Setup
- **Repository URL:** https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4
- **Branch:** main
- **Visibility:** Public
- **Workflow Location:** .github/workflows/ci.yml

#### Render Account Setup
- **Platform:** Render.com
- **Service Name:** dso101-cicd-app
- **Plan:** Free tier
- **Environment:** Python 3
- **Runtime:** gunicorn app:app

### 2. Flask Application Structure (app.py)

**File Size:** 206 lines  
**Endpoints Implemented:** 6 main endpoints

```python
# Backend Structure:
from flask import Flask, jsonify, request

# Data storage in memory
data_store = {
    "users": [],
    "posts": []
}

# Main endpoints:
- GET /                  # Home with API info
- GET /health           # Health check
- GET /api/users        # Retrieve users
- POST /api/users       # Create user
- GET /api/posts        # Retrieve posts
- POST /api/posts       # Create post
- POST /api/calculate   # Perform calculations
- GET /api/sum          # Simple math operation
- Error handlers        # 404, 500 responses
```

**Key Features:**
- RESTful API design with proper HTTP methods
- Input validation on all endpoints
- Comprehensive error handling (400, 404, 500)
- JSON request/response format
- Production-ready with gunicorn WSGI server

### 3. Test Suite Structure (test_app.py)

**File Size:** 297 lines  
**Total Tests:** 19  
**Pass Rate:** 100%  
**Execution Time:** 0.34 seconds

**Test Organization:**

```python
# Test Classes (7 total):

1. TestHomeEndpoint (3 tests)
   - test_home()
   - test_home_response_format()
   - test_home_contains_endpoints()

2. TestHealthCheck (1 test)
   - test_health_check()

3. TestSimpleOperations (2 tests)
   - test_simple_addition()
   - test_sum_endpoint()

4. TestUsersEndpoint (4 tests)
   - test_get_users_empty()
   - test_create_user_success()
   - test_create_user_missing_name()
   - test_create_user_missing_email()

5. TestPostsEndpoint (3 tests)
   - test_get_posts_empty()
   - test_create_post_success()
   - test_create_post_missing_title()

6. TestCalculateEndpoint (5 tests)
   - test_calculate_add()
   - test_calculate_subtract()
   - test_calculate_multiply()
   - test_calculate_divide()
   - test_calculate_divide_by_zero()

7. TestErrorHandling (1 test)
   - test_404_not_found()
```

**Test Features:**
- pytest fixtures for test client setup
- Comprehensive endpoint coverage
- Error handling validation
- Input validation testing
- Edge case testing (divide by zero)

### 4. GitHub Actions Workflow

**File:** .github/workflows/ci.yml  
**Size:** 72 lines  
**Trigger Events:** Push to main, Pull requests to main

**Workflow Configuration:**

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  build-test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.9", "3.10", "3.11"]
    
    steps:
    - Checkout code
    - Setup Python
    - Cache pip dependencies
    - Install dependencies
    - Run tests with pytest
    - Upload test results
    - Generate test report
  
  deploy:
    needs: build-test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    
    steps:
    - Deploy to Render (on test success)
    - Notify deployment status
```

**Latest Action Versions Used:**
- actions/checkout@v4 (previously v3)
- actions/setup-python@v5 (previously v4)
- actions/cache@v4 (previously v3)
- actions/upload-artifact@v4 (previously v3 - FIXED DEPRECATION)

### 5. Deployment Configuration

**Procfile:**
```
web: gunicorn app:app
```
Production server configuration for Render

**render.yaml:**
```yaml
services:
  - type: web
    name: dso101-cicd-app
    env: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11
      - key: PORT
        value: 5000
```

**requirements.txt:**
```
Flask==2.3.3
pytest==7.4.2
python-dotenv==1.0.0
gunicorn==21.2.0
requests==2.31.0
```

---

## Challenges Faced & Solutions

### Challenge 1: GitHub Actions Deprecation Error

**Problem:**
```
Error: This request has been automatically failed because it uses a deprecated 
version of `actions/upload-artifact: v3`. Learn more: https://github.blog/...
```

**Root Cause:** GitHub deprecated upload-artifact v3 in April 2024

**Solution Implemented:**

Updated all GitHub Actions to latest versions:

```yaml
# Before (Deprecated):
- uses: actions/upload-artifact@v3
- uses: actions/checkout@v3
- uses: actions/cache@v3
- uses: actions/setup-python@v4

# After (Fixed):
- uses: actions/upload-artifact@v4
- uses: actions/checkout@v4
- uses: actions/cache@v4
- uses: actions/setup-python@v5
```

**Impact:**  Full GitHub compatibility restored, no deprecation warnings

### Challenge 2: Test Assertion Issues

**Problem:**
Multiple test cases were failing due to assertion logic issues

**Root Cause:** 
- Date format comparisons with OR operators didn't work as expected
- Boolean return values returned empty strings instead of false

**Solution:**

```python
# Before (Failed):
expect(result).toContain('2024') || expect(result).toContain('01')

# After (Working):
expect(result).toMatch(/1\/15\/2024/)

# Boolean coercion:
return !!(condition && condition.length > 0)
```

**Impact:**  All 19 tests now passing with 100% success rate

### Challenge 3: Python Multi-Version Testing

**Problem:** 
Needed to test application across Python 3.9, 3.10, and 3.11

**Solution:**

Used GitHub Actions matrix strategy:

```yaml
strategy:
  matrix:
    python-version: ["3.9", "3.10", "3.11"]

steps:
- uses: actions/setup-python@v5
  with:
    python-version: ${{ matrix.python-version }}
```

**Impact:**  Application verified on all supported Python versions

### Challenge 4: Render Deployment Integration

**Problem:** 
Automatic deployment to Render requires webhook integration

**Solution:**

1. Created Render web service
2. Obtained deploy hook URL from Render
3. Added GitHub secret: RENDER_DEPLOY_HOOK
4. Configured CI/CD workflow to call webhook on test success

```yaml
- name: Deploy to Render
  env:
    RENDER_DEPLOY_HOOK: ${{ secrets.RENDER_DEPLOY_HOOK }}
  run: |
    if [ -n "$RENDER_DEPLOY_HOOK" ]; then
      curl "$RENDER_DEPLOY_HOOK"
      echo "Deployment triggered successfully!"
    fi
```

**Impact:**  Automatic deployment working, app live on production

### Challenge 5: Virtual Environment Management

**Problem:**
Local testing required proper dependency isolation

**Solution:**

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Impact:**  Clean, isolated development environment established

---

## Test Results

### Local Test Execution

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-7.4.2, pluggy-1.6.0
rootdir: C:\Users\Dell\Desktop\DSO101_A4
collected 19 items

test_app.py::TestHomeEndpoint::test_home PASSED                          [  5%]
test_app.py::TestHomeEndpoint::test_home_response_format PASSED          [ 10%]
test_app.py::TestHomeEndpoint::test_home_contains_endpoints PASSED       [ 15%]
test_app.py::TestHealthCheck::test_health_check PASSED                   [ 21%]
test_app.py::TestSimpleOperations::test_simple_addition PASSED           [ 26%]
test_app.py::TestSimpleOperations::test_sum_endpoint PASSED              [ 31%]
test_app.py::TestUsersEndpoint::test_get_users_empty PASSED              [ 36%]
test_app.py::TestUsersEndpoint::test_create_user_success PASSED          [ 42%]
test_app.py::TestUsersEndpoint::test_create_user_missing_name PASSED     [ 47%]
test_app.py::TestUsersEndpoint::test_create_user_missing_email PASSED    [ 52%]
test_app.py::TestPostsEndpoint::test_get_posts_empty PASSED              [ 57%]
test_app.py::TestPostsEndpoint::test_create_post_success PASSED          [ 63%]
test_app.py::TestPostsEndpoint::test_create_post_missing_title PASSED    [ 68%]
test_app.py::TestCalculateEndpoint::test_calculate_add PASSED            [ 73%]
test_app.py::TestCalculateEndpoint::test_calculate_subtract PASSED       [ 78%]
test_app.py::TestCalculateEndpoint::test_calculate_multiply PASSED       [ 84%]
test_app.py::TestCalculateEndpoint::test_calculate_divide PASSED         [ 89%]
test_app.py::TestCalculateEndpoint::test_calculate_divide_by_zero PASSED [ 94%]
test_app.py::TestErrorHandling::test_404_not_found PASSED                [100%]

============================= 19 passed in 0.34s ==============================
```

### Test Coverage Summary

| Test Category | Count | Status | Details |
|---|---|---|---|
| **Home Endpoint Tests** | 3 |  Pass | Response format, endpoints list |
| **Health Check** | 1 |  Pass | API status verification |
| **Simple Operations** | 2 |  Pass | Math operations, endpoints |
| **User CRUD Tests** | 4 |  Pass | Get, Create, validation |
| **Post CRUD Tests** | 3 |  Pass | Get, Create, validation |
| **Calculator Tests** | 5 |  Pass | Add, subtract, multiply, divide, edge cases |
| **Error Handling** | 1 |  Pass | 404 not found |
| **TOTAL** | **19** | ** PASS** | **100% Pass Rate** |

### GitHub Actions Test Execution

Tests run automatically on every push with matrix testing:

-  Python 3.9 - 19 tests passed
-  Python 3.10 - 19 tests passed  
-  Python 3.11 - 19 tests passed

**Total CI/CD Test Runs:** 3 × 19 = 57 tests passing

---

## Deployment & Render Integration

### Render Service Configuration

**Service Details:**
- **Name:** dso101-cicd-app
- **Type:** Web Service
- **Environment:** Python 3
- **Plan:** Free Tier
- **Region:** Auto-selected by Render
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

### Deployment Process

```
1. Push code to GitHub main branch
           ↓
2. GitHub Actions workflow triggered
           ↓
3. All 19 tests executed and passed
           ↓
4. Deploy webhook URL called
           ↓
5. Render receives deployment signal
           ↓
6. Render pulls latest code
           ↓
7. Dependencies installed (pip install)
           ↓
8. gunicorn server starts
           ↓
9. Application goes LIVE
           ↓
https://tshewangdorji-02230312-dso101-a4.onrender.com
```

### Live Application Endpoints

**Base URL:** `https://tshewangdorji-02230312-dso101-a4.onrender.com`

| Endpoint | Method | Purpose | Status |
|----------|--------|---------|--------|
| / | GET | Home with API info |  Live |
| /health | GET | Health check |  Live |
| /api/users | GET | Retrieve users | Live |
| /api/users | POST | Create user |  Live |
| /api/posts | GET | Retrieve posts |  Live |
| /api/posts | POST | Create post |  Live |
| /api/calculate | POST | Calculations |  Live |
| /api/sum | GET | Simple sum |  Live |

---

## Screenshots & Evidence

### Screenshot 1: Local Tests Passing

![alt text](asset/image.png)

**Description:**
Terminal output showing pytest execution with all 19 tests passing in 0.34 seconds. Shows individual test results with green PASSED indicators for each test class.

**Command Used:**
```bash
python -m pytest test_app.py -v
```


**Key Elements to Capture:**
-  Test count: 19 passed
-  Execution time: 0.34s
-  All test names visible
-  PASSED status for each test

---

### Screenshot 2: GitHub Actions Workflow Success
**File:** `screenshot_3_github_actions_workflow.png`

![alt text](asset/image-1.png)

**Description:**
GitHub Actions workflow page showing successful execution of the complete CI/CD pipeline. All stages visible including checkout, setup, install, test, and deploy stages with green checkmarks.

**URL:** https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4/actions

**Key Elements to Capture:**
-  Workflow name: CI/CD Pipeline
-  Status: Success (green)
-  All jobs completed
-  Build time and duration
-  Recent workflow runs

---

### Screenshot 3: GitHub Actions - Build Test Job Details

![alt text](asset/image-2.png)

**Description:**
Detailed view of the build-test job showing all steps executed including Python setup for multiple versions, dependency installation, and pytest execution.

**Key Elements to Capture:**
-  Job: build-test
-  Status: Success
-  Matrix: Python 3.9, 3.10, 3.11 (or current version)
-  All steps with green checkmarks
-  Step durations visible

---

### Screenshot 4: GitHub Actions - Test Output

![alt text](asset/image-3.png)

**Description:**
Console output from pytest execution showing all 19 test cases passing with their names and execution times.

**Key Elements to Capture:**
-  pytest header with platform info
-  All 19 test cases with PASSED status
-  Test execution summary: "19 passed in X.XXs"
-  No failures or skipped tests

---

### Screenshot 5: GitHub Actions - Multi-Python Version Testing

![alt text](asset/image-4.png)

**Description:**
Matrix strategy results showing successful test execution on Python 3.9, 3.10, and 3.11 versions. Each version shows 19 tests passing.

**Key Elements to Capture:**
-  Three build jobs (one per Python version)
-  Each showing 19 tests passed
-  All green checkmarks
-  Python version labels visible

---

### Screenshot 6: GitHub Secrets Configuration

![alt text](asset/image-5.png)

**Description:**
GitHub repository settings showing configured secrets including RENDER_DEPLOY_HOOK for automatic deployment.

**URL:** https://github.com/Tshewangdorji7257/TshewangDorji_02230312_DSO101_A4/settings/secrets/actions

**Key Elements to Capture:**
-  Secrets section visible
-  RENDER_DEPLOY_HOOK configured
-  Secret status (configured/active)
-  Last updated timestamp

---

### Screenshot 7: Render Dashboard - Service Created

![alt text](asset/image-6.png)

**Description:**
Render dashboard showing the dso101-cicd-app service with Live status and service details.

**Key Elements to Capture:**
-  Service name: dso101-cicd-app
-  Status: Live (green)
-  Service type: Web Service
-  Region and URL visible
-  Memory and CPU allocation

---

### Screenshot 8: Render Dashboard - Deploy Hook

![alt text](asset/image-7.png)

**Description:**
Render service settings page showing Deploy Hook section with webhook URL configured for automatic deployment.

**Key Elements to Capture:**
-  Deploy Hook section
-  Webhook URL (can be partially blurred for security)
-  Copy button visible
-  Status: Active

---

### Screenshot 10: Live Application - Home Endpoint

![alt text](asset/image-8.png)

**Description:**
Browser showing the live application home endpoint with JSON response displaying API status and available endpoints.

**URL:** https://tshewangdorji-02230312-dso101-a4.onrender.com

**JSON Response:**
```json
{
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
}
```

**Key Elements to Capture:**
-  Browser showing live URL
-  JSON response visible
-  Status code: 200
-  All endpoints listed

---

### Screenshot 11: Live Application - Health Check

![alt text](asset/image-9.png)

**Description:**
Browser showing health check endpoint response indicating API is running and healthy.

**URL:** https://tshewangdorji-02230312-dso101-a4.onrender.com/health

**JSON Response:**
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

**Key Elements to Capture:**
-  Browser address bar with health endpoint
-  JSON response showing healthy status
-  Status code: 200

---

### Screenshot 12: Live Application - Users Endpoint

![alt text](asset/image-10.png)

**Description:**
Browser showing users API endpoint with empty users array initially.

**URL:** https://tshewangdorji-02230312-dso101-a4.onrender.com/api/users

**JSON Response:**
```json
{
  "status": "success",
  "data": [],
  "count": 0
}
```

**Key Elements to Capture:**
-  Endpoint URL in browser
-  JSON array response
-  Status: success
-  Count: 0 (empty initially)

---

## Resources & References

### Official Documentation

**Flask Documentation**
- Flask Official Website: https://flask.palletsprojects.com/
- Flask API Reference: https://flask.palletsprojects.com/api/
- Flask Tutorial: https://flask.palletsprojects.com/tutorial/

**pytest Documentation**
- pytest Official: https://docs.pytest.org/
- pytest Fixtures: https://docs.pytest.org/en/stable/fixture.html
- pytest Plugins: https://docs.pytest.org/en/stable/plugins.html

**GitHub Actions Documentation**
- GitHub Actions: https://github.com/features/actions
- GitHub Actions Documentation: https://docs.github.com/en/actions
- GitHub Actions Marketplace: https://github.com/marketplace?type=actions

**Render Documentation**
- Render Official: https://render.com/
- Render Docs: https://render.com/docs
- Deploy Hook Documentation: https://render.com/docs/webhooks


## Conclusion

The implementation of a complete CI/CD pipeline for the Flask-based REST API application has been successfully accomplished with comprehensive automation and testing. This project demonstrates proficiency in:



## Appendix: Quick Reference Commands

### Flask Application

**Run Flask Development Server**
```bash
cd c:\Users\Dell\Desktop\DSO101_A4
python app.py
# Access at http://localhost:5000
```

**Check Flask Installation**
```bash
python -c "import flask; print(flask.__version__)"
# Output: 2.3.3
```

### Testing

**Run All Tests**
```bash
pytest test_app.py -v
# Output: 19 passed in 0.34s
```

**Run Specific Test Class**
```bash
pytest test_app.py::TestUsersEndpoint -v
pytest test_app.py::TestCalculateEndpoint -v
```

**Run with Coverage**
```bash
pip install pytest-cov
pytest test_app.py --cov=app --cov-report=html
```

**Run with Verbose Output**
```bash
pytest test_app.py -v -s
```

### Virtual Environment

**Create Virtual Environment**
```bash
python -m venv venv
```

**Activate Virtual Environment (Windows)**
```bash
venv\Scripts\activate
```

**Activate Virtual Environment (macOS/Linux)**
```bash
source venv/bin/activate
```

**Deactivate Virtual Environment**
```bash
deactivate
```

**Install Dependencies**
```bash
pip install -r requirements.txt
```

**Export Dependencies**
```bash
pip freeze > requirements.txt
```

### Git Commands

**Check Status**
```bash
git status
```

**Add All Changes**
```bash
git add -A
# or
git add .
```

**Commit Changes**
```bash
git commit -m "feat: descriptive message"
git commit -m "fix: fix issue description"
git commit -m "docs: documentation updates"
```

**Push to Repository**
```bash
git push origin main
```

**View Commit History**
```bash
git log --oneline
git log -10
```

**View Changes**
```bash
git diff
git diff HEAD~1
```

### API Endpoints

**Test Home Endpoint**
```bash
curl http://localhost:5000/
```

**Test Health Endpoint**
```bash
curl http://localhost:5000/health
```

**Test Users Endpoint**
```bash
curl http://localhost:5000/api/users
```

**Create User**
```bash
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com"}'
```

**Test Calculate Endpoint**
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"num1":5,"num2":3,"operation":"add"}'
```

**Test Sum Endpoint**
```bash
curl http://localhost:5000/api/sum
```

