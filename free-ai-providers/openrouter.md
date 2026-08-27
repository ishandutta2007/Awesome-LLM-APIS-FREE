# OpenRouter FREE Models & FREE LLM APIs Guide

**OpenRouter** acts as an aggregator providing unified API access to hundreds of LLMs, including a large catalog of 35+ permanently **FREE Models** labeled with the `:free` suffix.

---

## ⚡ Overview & Features

- **Base URL:** `https://openrouter.ai/api/v1`
- **Protocol:** 100% OpenAI API Compatible
- **Credit Card Required:** **No** (Email / OAuth signup)
- **Signup / Key Link:** [openrouter.ai/keys](https://openrouter.ai/workspaces/default/keys)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Daily Free Quota | Model Routing | Pricing Details |
|---|---|---|---|---|
| **Free Tier** | **$0.00 / mo** | 50 - 1,000 Requests / Day (RPD) depending on activity | Access to all 35+ `:free` models | Completely free; community-supported providers |
| **Paid Top-Up Tier** | Pre-paid ($5 - $10+) | Higher rate limits (e.g. 1K RPD for free models with $10 balance) | Access to paid proprietary models (Claude 3.7, GPT-4.5) | Pay-as-you-go per token |

---

## 🧠 Top FREE Models on OpenRouter

| Model Name | OpenRouter Model ID | Context Window | Best For |
|---|---|---|---|
| **Llama 3.3 70B Instruct (Free)** | `meta-llama/llama-3.3-70b-instruct:free` | 128k | Code refactoring, general chat |
| **Gemini 2.5 Flash (Free)** | `google/gemini-2.5-flash:free` | 1M | Large context queries, reasoning |
| **DeepSeek R1 (Free)** | `deepseek/deepseek-r1:free` | 128k | Math, logical deductions |
| **Qwen 2.5 Coder 32B (Free)** | `qwen/qwen-2.5-coder-32b-instruct:free` | 32k | Multi-language code completion |
| **Nemotron 3 Ultra 550B (Free)** | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | Enterprise reasoning tasks |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="sk-or-v1-your_openrouter_key",
)

response = client.chat.completions.create(
    model="meta-llama/llama-3.3-70b-instruct:free",
    messages=[{"role": "user", "content": "What makes OpenRouter free models convenient for developers?"}],
)

print(response.choices[0].message.content)
```
