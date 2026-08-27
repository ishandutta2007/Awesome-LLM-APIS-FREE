# Python & OpenAI SDK — FREE LLM API & FREE AI Developer Guide

Use the official `openai` Python SDK with any **FREE LLM API** or **FREE AI** endpoint without altering your code structure. Swap backends, test **FREE Models**, and deploy AI applications with zero API fees.

---

## 📦 Installation

```bash
pip install openai
```

---

## 🚀 Quick Code Examples

### 1. Basic Chat Completion with Groq FREE API

```python
import os
from openai import OpenAI

# Initialize client pointing to Groq's FREE AI API
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY", "gsk_your_groq_key"),
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a helpful AI assistant."},
        {"role": "user", "content": "Explain how FREE LLM APIs empower open source developers."},
    ],
    temperature=0.7,
)

print(response.choices[0].message.content)
```

---

### 2. Streaming Responses with NVIDIA NIM FREE Models

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ.get("NVIDIA_API_KEY", "nvapi-your_nvidia_key"),
)

stream = client.chat.completions.create(
    model="meta/llama-3.3-70b-instruct",
    messages=[{"role": "user", "content": "Write a quick Python script to calculate Fibonacci numbers."}],
    stream=True,
)

for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
```

---

### 3. Multi-Provider FREE AI Fallback Function

Build resilience by automatically failing over across multiple **FREE AI APIs**:

```python
import os
from openai import OpenAI

PROVIDERS = [
    {
        "name": "Groq",
        "base_url": "https://api.groq.com/openai/v1",
        "api_key": os.getenv("GROQ_API_KEY"),
        "model": "llama-3.3-70b-versatile",
    },
    {
        "name": "OpenRouter",
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "model": "meta-llama/llama-3.3-70b-instruct:free",
    },
    {
        "name": "Cerebras",
        "base_url": "https://api.cerebras.ai/v1",
        "api_key": os.getenv("CEREBRAS_API_KEY"),
        "model": "llama3.1-70b",
    },
]

def query_free_ai(prompt: str) -> str:
    """Queries FREE LLM APIs with automatic fallback."""
    for provider in PROVIDERS:
        if not provider["api_key"]:
            continue
        try:
            print(f"Connecting to {provider['name']} using model {provider['model']}...")
            client = OpenAI(base_url=provider["base_url"], api_key=provider["api_key"])
            response = client.chat.completions.create(
                model=provider["model"],
                messages=[{"role": "user", "content": prompt}],
                timeout=15.0,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Provider {provider['name']} failed: {e}. Trying next FREE API...")
    raise RuntimeError("All FREE LLM APIs failed. Check your API keys and quotas.")

if __name__ == "__main__":
    result = query_free_ai("What is the speed of light?")
    print("\nResponse:\n", result)
```

---

## 📊 Summary of Python-Compatible FREE AI APIs

| Provider | Base URL | Supported FREE Models | Pricing / Free Tier Limits |
|---|---|---|---|
| **Groq** | `https://api.groq.com/openai/v1` | Llama 3.3 70B, Qwen 2.5, DeepSeek R1 Distill | **100% FREE** (30 RPM, 14,400 RPD, No CC) |
| **NVIDIA NIM** | `https://integrate.api.nvidia.com/v1` | Llama 3.3 70B, GLM-5.2, DeepSeek R1 | **FREE Tier** (40 RPM, 1,000 credits) |
| **OpenRouter** | `https://openrouter.ai/api/v1` | 35+ free models (:free suffix) | **FREE Tier** (Generous rate limits, No CC) |
| **Google Gemini** | `https://generativelanguage.googleapis.com/v1beta/openai/` | Gemini 2.5 Flash, Flash-Lite | **FREE Tier** (15 RPM, 1,500 RPD, 1M context) |
| **Cerebras** | `https://api.cerebras.ai/v1` | Llama 3.1 70B, Llama 3.1 8B | **100% FREE** (Ultra fast ~2000 tps, No CC) |
| **Cloudflare Workers AI** | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | Llama 3.3 70B, DeepSeek R1 Distill | **FREE Tier** (10,000 req/day free, No CC) |
