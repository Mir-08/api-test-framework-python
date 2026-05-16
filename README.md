# API Test Automation Framework - Python

## Overview
Complete API testing framework for medidores (meters) CRUD operations with 26 comprehensive tests including CRUD, error handling, schema validation, and performance testing.

What this framework does:

Automatically sends HTTP requests (GET, POST, PUT, DELETE) to a REST API

Validates that API responses are correct (status codes, data structure, values)

Generates realistic test data automatically so no hardcoded values

Catches bugs like missing fields, wrong data types, slow responses, and broken endpoints

## Test Coverage
| Category | Tests |
|----------|-------|
| CRUD Operations | 8 tests |
| Error Handling | 7 tests |
| Schema Validation | 6 tests |
| Performance | 4 tests |
| **Total** | **25+ tests** |

## Tech Stack
- Python 3.9+
- Requests library
- Pytest framework
- Faker (dynamic test data)
- JSonschema (validation)
- Pytest plugins (HTML, xdist, timeout)

## Quick Start

```bash
# Clone
git clone https://github.com/Mir-08/api-test-framework-python

cd api-test-framework-python

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run with HTML report
pytest --html=reports/report.html

# Run specific test class
pytest tests/test_medidores_crud.py

# Run in parallel (4 cores)
pytest -n 4