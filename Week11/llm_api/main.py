import logging
from datetime import datetime, timezone

from fastapi import Request
import time

import ollama
from pydantic import ValidationError

from fastapi import FastAPI, HTTPException

from schemas import ProductRequest, ProductResponse
from services import extract_product_details

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="LLM Product Extraction API",
    description="API for extracting product information using Ollama",
    version="1.0.0"
)

@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    logger.info(
        "%s %s - Status: %s - Duration: %.4f seconds",
        request.method,
        request.url.path,
        response.status_code,
        duration
    )

    return response


@app.get("/")
def home():
    return {
        "message": "LLM Product Extraction API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/extract-product", response_model=ProductResponse)
def extract_product(request: ProductRequest):

    logger.info("Received product extraction request")

    try:
        result = extract_product_details(request.text)

        logger.info("Product extraction completed successfully")

        return result

    except ollama.ResponseError:
        logger.exception("Ollama returned an error")

        raise HTTPException(
            status_code=503,
            detail="The LLM service is currently unavailable."
        )

    except ConnectionError:
        logger.exception("Could not connect to Ollama")

        raise HTTPException(
            status_code=503,
            detail="Cannot connect to the Ollama service."
        )

    except ValidationError:
        logger.exception("LLM returned invalid structured data")

        raise HTTPException(
            status_code=500,
            detail="The generated product information was invalid."
        )

    except Exception:
        logger.exception("Unexpected error during product extraction")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred."
        )