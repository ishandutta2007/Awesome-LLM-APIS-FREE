# DeepSeek FREE AI & Reasoning Models Guide

**DeepSeek** provides ground-breaking open reasoning models (DeepSeek R1 and DeepSeek V3) with native and partner-hosted **FREE AI APIs**.

---

## ⚡ Overview & Features

- **Direct Base URL:** `https://api.deepseek.com/v1`
- **Partner Free Endpoints:** Groq, NVIDIA NIM, OpenRouter, Cloudflare, SiliconFlow
- **Protocol:** 100% OpenAI API Compatible
- **Credit Card Required:** **No**

---

## 📊 FREE Tier Limits & Pricing

| SaaS Platform / Tier | Price | Rate Limits | Included Free Quota | Pricing Details |
|---|---|---|---|---|
| **Direct DeepSeek Free Trial** | **$0.00 / mo** | Dynamic concurrency | Free initial token grant (~5M tokens upon registration) | Direct API charges an ultra-low $0.14 - $0.55 / 1M tokens once free grant expires |
| **Partner FREE APIs (Groq, NIM, OpenRouter)** | **$0.00 / mo** | 30-40 RPM free | Up to 14.4k requests/day | Permanently 100% Free through partner inference providers |

---

## 🧠 Top DeepSeek FREE Models

| Model Name | Endpoint Identifier | Strengths |
|---|---|---|
| **DeepSeek R1 (Full 671B MoE)** | `deepseek-ai/deepseek-r1` | Complex mathematical deduction, competitive with proprietary SOTA models |
| **DeepSeek R1 Distill Llama 70B** | `deepseek-r1-distill-llama-70b` | Ultra-fast reasoning & code logic on Groq |
| **DeepSeek V3 / Chat** | `deepseek-chat` | General writing, coding, multi-turn dialogue |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

# Query DeepSeek R1 reasoning model via Groq's FREE LLM API
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key="gsk_your_groq_key",
)

response = client.chat.completions.create(
    model="deepseek-r1-distill-llama-70b",
    messages=[{"role": "user", "content": "Explain the math behind self-attention in transformers."}],
)

print(response.choices[0].message.content)
```
