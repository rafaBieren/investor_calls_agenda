"""Tests for health check endpoint"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check_returns_200():
    """Test that the health check endpoint returns status code 200"""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_check_response_content():
    """Test that the health check endpoint returns correct content"""
    response = client.get("/health")
    data = response.json()
    
    assert "status" in data
    assert data["status"] == "healthy"
    assert "message" in data


def test_root_endpoint():
    """Test that the root endpoint is accessible"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "health_check" in data
