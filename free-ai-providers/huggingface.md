# Hugging Face Serverless Inference FREE AI API Guide

**Hugging Face** hosts tens of thousands of open-source models with a serverless **FREE AI API** allowing direct OpenAI-compatible querying of top **FREE Models**.

---

## ⚡ Overview & Features

- **Base URL:** `https://router.huggingface.co/v1`
- **Protocol:** OpenAI API Compatible
- **Credit Card Required:** **No**
- **Signup / Key Link:** [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Rate Limits | Monthly Quota | Pricing Details |
|---|---|---|---|---|
| **Free Community Tier** | **$0.00 / mo** | Dynamic rate-limiting (~1-5 RPS) | Fair-use community credits | Free serverless cold-start inference across popular models |
| **PRO Account** | $9.00 / mo | Higher concurrency & priority queues | Increased monthly allowances | Dedicated endpoints discount, zero cold starts |
| **Dedicated Inference Endpoints** | From $0.06 / hour | Unlimited dedicated GPU/CPU | Dedicated hardware | Pay per GPU hour |

---

## 🧠 Top FREE Models on Hugging Face Serverless

| Model Name | Hugging Face Model ID | Context Window | Best For |
|---|---|---|---|
| **Meta Llama 3.1 8B Instruct** | `meta-llama/Meta-Llama-3.1-8B-Instruct` | 128k | General instruction following |
| **Qwen 2.5 Coder 7B Instruct** | `Qwen/Qwen2.5-Coder-7B-Instruct` | 131k | Code generation & lightweight script writing |
| **Gemma 2 9B IT** | `google/gemma-2-9b-it` | 8k | Mathematical reasoning and concise QA |

---

## 🚀 Quick Code Example (OpenAI SDK Compatible)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key="hf_your_free_token",
)

response = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-8B-Instruct",
    messages=[{"role": "user", "content": "How do open source FREE AI models foster innovation?"}],
)

print(response.choices[0].message.content)
```
