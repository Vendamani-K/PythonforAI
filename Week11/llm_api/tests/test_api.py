from fastapi.testclient import TestClient
from unittest.mock import patch

from main import app

client = TestClient(app)


# Test 1: Home endpoint
def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "LLM Product Extraction API is running!"


# Test 2: Health endpoint
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# Test 3: Successful product extraction
@patch("main.extract_product_details")
def test_extract_product_success(mock_extract):

    mock_extract.return_value = {
        "product": "Dell laptop",
        "price": 75000,
        "category": "Electronics"
    }

    response = client.post(
        "/extract-product",
        json={
            "text": "Dell laptop costs 75000 INR."
        }
    )

    assert response.status_code == 200
    assert response.json()["product"] == "Dell laptop"
    assert response.json()["price"] == 75000
    assert response.json()["category"] == "Electronics"


# Test 4: Empty input validation
def test_empty_input():

    response = client.post(
        "/extract-product",
        json={"text": ""}
    )

    assert response.status_code == 422


# Test 5: Missing input validation
def test_missing_input():

    response = client.post(
        "/extract-product",
        json={}
    )

    assert response.status_code == 422


# Test 6: Input exceeding maximum length
def test_long_input():

    response = client.post(
        "/extract-product",
        json={"text": "A" * 2001}
    )

    assert response.status_code == 422


# Test 7: Ollama connection failure
@patch("main.extract_product_details")
def test_ollama_connection_error(mock_extract):

    mock_extract.side_effect = ConnectionError(
        "Ollama is unavailable"
    )

    response = client.post(
        "/extract-product",
        json={"text": "Samsung phone costs 25000 INR."}
    )

    assert response.status_code == 503
    assert response.json()["detail"] == "Cannot connect to the Ollama service."