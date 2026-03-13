# secure-embeddings-proxy

A lightweight proxy for running HuggingFace text embeddings models locally, with **API key protection**.  
It allows you to securely expose your local embedding models to clients while keeping the GPU backend hidden.  

---

## Features

- Supports HuggingFace `text-embeddings-inference` models.
- Secures endpoints with API key authentication.
- Fully compatible with OpenAI-style requests (LangChain, OpenAI SDK, etc.).

---

## Requirements

- Docker
- Docker Compose
- HuggingFace Hub token to download the model

---

## Quick Start

1. Clone the repository:

```bash
git clone https://github.com/Davidoff2103/secure-embeddings-proxy.git
cd secure-embeddings-proxy
```
2. Create a .env file with your configuration:
```bash
HF_TOKEN=hf_xxx_your_huggingface_token
MODEL_ID=sentence-transformers/all-mpnet-base-v2
API_KEY=your_secret_api_key
```
3. Start the services:
```bash
docker-compose up --build
```
4. Test your proxy with curl:
```bash
curl -X POST http://{SERVER_IP}:8081/v1/embeddings \
     -H "x-api-key: your_secret_api_key" \
     -H "Content-Type: application/json" \
     -d '{"input": "Hello world"}'
```

---

### Usage in Python
```python
import os
from langchain.embeddings import OpenAIEmbeddings

embedder = OpenAIEmbeddings(
    model=os.getenv("MODEL_ID"),
    base_url=f"{os.getenv('EMBEDDER_SERVER_URL')}/v1",
    api_key=os.getenv("API_KEY"),
    check_embedding_ctx_length=False,
    chunk_size=32
)

vector = embedder.embed_query("Hello world")
print(len(vector))
```

Where `MODEL_ID` and `API_KEY` are the ones defined previously and `EMBEDDER_SERVER_URL` is `http://{SERVER_IP}:8081`

---

### Notes

- The proxy validates the API key before forwarding requests to the embeddings container.

- You can change the exposed port by editing the ports mapping in docker-compose.yml.
