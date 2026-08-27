# Cerebras FREE AI & Fast FREE LLM API Guide

**Cerebras Inference** powers ultra-high-speed **FREE AI** inference (up to ~2,000 tokens/sec) utilizing its revolutionary Wafer-Scale Engine (WSE-3) hardware.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.cerebras.ai/v1`
- **Protocol:** 100% OpenAI API Compatible
- **Credit Card Required:** **No**
- **Signup / Key Link:** [cloud.cerebras.ai](https://cloud.cerebras.ai/)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Token Quotas | Pricing Details |
|---|---|---|---|---|
| **Free Developer Tier** | **$0.00 / mo** | 30 Requests / Minute (RPM) | 1,000,000 Tokens / Day (TPD)<br>60,000 TPM | 100% Free; instant ~2000 tokens/sec throughput |
| **Pro Tier** | Usage-based | Higher RPM/TPM | Unlimited daily tokens | Priority queue, dedicated hardware capacity |

---

## 🧠 Top FREE Models on Cerebras

| Model Name | Cerebras Model ID | Context Window | Throughput | Best For |
|---|---|---|---|---|
| **Llama 3.3 70B** | `llama-3.3-70b` | 128k | ~1,800 tokens/s | Ultra-fast agent reasoning |
| **Llama 3.1 70B** | `llama3.1-70b` | 128k | ~2,100 tokens/s | Real-time voice & coding tools |
| **Llama 3.1 8B** | `llama3.1-8b` | 128k | ~2,500 tokens/s | Sub-50ms instant completions |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.cerebras.ai/v1",
    api_key="csk_your_cerebras_api_key",
)

response = client.chat.completions.create(
    model="llama3.1-70b",
    messages=[{"role": "user", "content": "How fast is Cerebras wafer-scale FREE AI inference?"}],
)

print(response.choices[0].message.content)
```
