# Cloudflare Workers AI FREE Tier & FREE AI APIs Guide

**Cloudflare Workers AI** provides serverless, GPU-accelerated **FREE AI API** inference distributed across Cloudflare's global edge network.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/v1`
- **Protocol:** OpenAI API Compatible endpoint + REST API + Workers Binding
- **Credit Card Required:** **No** (Free Cloudflare account)
- **Signup / Key Link:** [dash.cloudflare.com/profile/api-tokens](https://dash.cloudflare.com/profile/api-tokens)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Daily Free Limit | Free Neurons Quota | Pricing Details |
|---|---|---|---|---|
| **Free Tier** | **$0.00 / mo** | 10,000 requests / day | 10,000 Neurons / day | 100% Free forever; renews daily |
| **Paid Workers Plan** | $5.00 / mo + usage | Unlimited requests | $0.011 per 1,000 additional neurons | Custom fine-tuning, higher concurrency |

---

## 🧠 Top FREE Models on Cloudflare Workers AI

| Model Name | Cloudflare Model ID | Context Window | Best For |
|---|---|---|---|
| **Llama 3.3 70B Instruct Fast** | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 128k | Fast general intelligence & reasoning |
| **DeepSeek R1 Distill Qwen 32B** | `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` | 128k | Math, coding logic, and deduction |
| **Llama 3.1 8B Instruct** | `@cf/meta/llama-3.1-8b-instruct` | 128k | Ultra-low latency edge completions |
| **Qwen 2.5 7B Chat** | `@cf/qwen/qwen2.5-7b-chat` | 32k | Multi-lingual lightweight chatting |

---

## 🚀 Quick Code Example (OpenAI SDK Compatible)

```python
import os
from openai import OpenAI

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID", "your_account_id")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN", "your_token")

client = OpenAI(
    base_url=f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/v1",
    api_key=API_TOKEN,
)

response = client.chat.completions.create(
    model="@cf/meta/llama-3.3-70b-instruct-fp8-fast",
    messages=[{"role": "user", "content": "How does Cloudflare edge compute speed up FREE AI models?"}],
)

print(response.choices[0].message.content)
```
