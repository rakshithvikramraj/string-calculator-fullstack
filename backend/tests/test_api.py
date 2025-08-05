"""
Tests for the FastAPI String Calculator API endpoints.
Following TDD methodology for API testing.

Author: Rakshith Vikramraj
Version: 1.0
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestStringCalculatorAPI:
    """Test cases for the String Calculator API endpoints."""

    def test_root_endpoint_returns_api_info(self):
        """Test that root endpoint returns API information."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "String Calculator API"
        assert data["version"] == "1.0.0"
        assert "endpoints" in data

    def test_health_check_endpoint(self):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "string-calculator-api"

    def test_calculate_empty_string(self):
        """Test calculate endpoint with empty string."""
        response = client.post("/calculate", json={"numbers": ""})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 0
        assert data["input"] == ""
        assert data["success"] is True

    def test_calculate_single_number(self):
        """Test calculate endpoint with single number."""
        response = client.post("/calculate", json={"numbers": "1"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 1
        assert data["input"] == "1"
        assert data["success"] is True

    def test_calculate_two_numbers(self):
        """Test calculate endpoint with two numbers."""
        response = client.post("/calculate", json={"numbers": "1,2"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 3
        assert data["input"] == "1,2"
        assert data["success"] is True

    def test_calculate_multiple_numbers(self):
        """Test calculate endpoint with multiple numbers."""
        response = client.post("/calculate", json={"numbers": "1,2,3,4,5"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 15
        assert data["input"] == "1,2,3,4,5"
        assert data["success"] is True

    def test_calculate_with_newlines(self):
        """Test calculate endpoint with newline delimiters."""
        response = client.post("/calculate", json={"numbers": "1\n2,3"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 6
        assert data["input"] == "1\n2,3"
        assert data["success"] is True

    def test_calculate_with_custom_delimiter(self):
        """Test calculate endpoint with custom delimiter."""
        response = client.post("/calculate", json={"numbers": "//;\n1;2"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 3
        assert data["input"] == "//;\n1;2"
        assert data["success"] is True

    def test_calculate_with_bracket_delimiter(self):
        """Test calculate endpoint with bracket notation delimiter."""
        response = client.post("/calculate", json={"numbers": "//[***]\n1***2***3"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 6
        assert data["input"] == "//[***]\n1***2***3"
        assert data["success"] is True

    def test_calculate_with_multiple_delimiters(self):
        """Test calculate endpoint with multiple delimiters."""
        response = client.post("/calculate", json={"numbers": "//[*][%]\n1*2%3"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 6
        assert data["input"] == "//[*][%]\n1*2%3"
        assert data["success"] is True

    def test_calculate_ignores_numbers_over_1000(self):
        """Test calculate endpoint ignores numbers >= 1000."""
        response = client.post("/calculate", json={"numbers": "2,1001,6"})
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 8
        assert data["input"] == "2,1001,6"
        assert data["success"] is True

    def test_calculate_negative_numbers_returns_error(self):
        """Test calculate endpoint returns error for negative numbers."""
        response = client.post("/calculate", json={"numbers": "1,-2,3"})
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
        detail = data["detail"]
        assert detail["success"] is False
        assert "negatives not allowed" in detail["error"]
        assert detail["input"] == "1,-2,3"

    def test_calculate_multiple_negative_numbers_returns_error(self):
        """Test calculate endpoint returns error for multiple negative numbers."""
        response = client.post("/calculate", json={"numbers": "1,-2,-3,4"})
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
        detail = data["detail"]
        assert detail["success"] is False
        assert "negatives not allowed" in detail["error"]
        assert "-2" in detail["error"]
        assert "-3" in detail["error"]
        assert detail["input"] == "1,-2,-3,4"

    def test_calculate_invalid_request_format(self):
        """Test calculate endpoint with invalid request format."""
        response = client.post("/calculate", json={"invalid": "data"})
        assert response.status_code == 422  # Validation error

    def test_calculate_missing_numbers_field(self):
        """Test calculate endpoint with missing numbers field."""
        response = client.post("/calculate", json={})
        assert response.status_code == 422  # Validation error

    def test_api_documentation_accessible(self):
        """Test that API documentation is accessible."""
        response = client.get("/docs")
        assert response.status_code == 200
        
        response = client.get("/redoc")
        assert response.status_code == 200
