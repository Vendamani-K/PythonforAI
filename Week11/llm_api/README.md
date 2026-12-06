# Week 11 – AI Engineering and Deployment

## Project Overview

This project deploys a product information extraction application using a Large Language Model (LLM).

The application accepts product descriptions and extracts structured information:
- Product name
- Product price
- Product category

It uses the Ollama `llama3.2:3b` model.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Ollama
- Docker
- Pytest

## Project Features

1. REST API using FastAPI.
2. Interactive API documentation using Swagger UI.
3. Input validation using Pydantic.
4. Structured product extraction using Ollama.
5. Request logging and monitoring.
6. Automated tests using Pytest.
7. Docker containerization.
8. Docker health check.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the API is running |
| GET | `/health` | Checks API health |
| POST | `/extract-product` | Extracts product information |

## Example Request

```json
{
  "text": "Apple iPhone 16 costs 80000 INR."
}
```

## Example Response

```json
{
  "product": "Apple iPhone 16",
  "price": 80000,
  "category": "Electronics"
}
```

## Run Locally

Install dependencies:

```powershell
pip install -r requirements.txt
```

Start the API:

```powershell
uvicorn main:app --reload
```

Open Swagger UI:

http://localhost:8000/docs

Make sure Ollama is running and the `llama3.2:3b` model is available.

## Run Tests

```powershell
python -m pytest -v
```

## Run with Docker

Build the image:

```powershell
docker build -t llm-product-api:1.1 .
```

Start the container:

```powershell
docker run -d --name llm-product-container -p 8000:8000 llm-product-api:1.1
```

Check the container:

```powershell
docker ps
```

View application logs:

```powershell
docker logs llm-product-container
```

The Docker container connects to Ollama running on the host machine through `host.docker.internal:11434`.

## Monitoring

The application logs:
- HTTP request method
- API endpoint
- HTTP response status
- Request processing duration

Docker health checks monitor the `/health` endpoint.

## Learning Outcomes

- Exposed an AI model through a REST API.
- Implemented request validation.
- Added automated API tests.
- Containerized an AI application using Docker.
- Implemented application logging and health monitoring.