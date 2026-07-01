import pytest
from fastapi.testclient import TestClient

# Import your FastAPI app instance from your main entry point
from main import app 

# Initialize the TestClient with your app
client = TestClient(app)

def test_read_root():
    """Test a basic GET request (e.g., a home or health check endpoint)."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_short_url():
    """Test a POST request with a JSON payload (simulating shortening a URL)."""
    payload = {
        "url": "https://www.google.com"
    }
    response = client.post("/short/", json=payload)
    
    assert response.status_code == 201  # Created
    
    data = response.json()
    assert "short_code" in data
    assert data["original_url"] == "https://www.google.com"

def test_redirect_invalid_url():
    """Test behavior when a resource isn't found."""
    response = client.get("/thiscode-doesnot-exist")
    assert response.status_code == 404
    assert response.json()["detail"] == "URL Not Found"