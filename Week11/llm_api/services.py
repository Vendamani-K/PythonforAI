
import ollama

from schemas import ProductResponse


MODEL_NAME = "llama3.2:3b"


def extract_product_details(text: str) -> ProductResponse:

    prompt = f"""
    Extract product information from the following text.

    Return exactly these three fields:
    - product: Product name
    - price: Approximate price in INR
    - category: One of Electronics, Furniture, Clothing, Books, Sports

    Rules:
    - Price must be a positive number.
    - Do not invent information.
    - Return structured JSON only.

    Input text:
    {text}
    """

    # Connect to Ollama running on the host machine
    client = ollama.Client(
        host="http://host.docker.internal:11434"
    )

    # Send the prompt to the LLM
    response = client.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=ProductResponse.model_json_schema()
    )

    # Validate the generated JSON
    result = ProductResponse.model_validate_json(
        response["message"]["content"]
    )

    return result
