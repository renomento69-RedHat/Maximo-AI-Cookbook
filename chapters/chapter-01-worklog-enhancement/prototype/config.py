"""
Configuration settings.

Start with Ollama locally.

Later we can create:
- bedrock_client.py
- openai_client.py
- watsonx_client.py

without changing the rest of the code.
"""

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "llama3"