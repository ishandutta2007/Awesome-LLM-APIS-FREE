# Groq FREE LLM API & FREE AI Models Guide

**Groq** provides the world's fastest **FREE LLM API** inference powered by custom LPU (Language Processing Unit) hardware. It delivers sub-second response times with zero credit card requirements.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.groq.com/openai/v1`
- **Protocol:** 100% OpenAI API Compatible
- **Credit Card Required:** **No** (Email signup only)
- **Signup / Key Link:** [console.groq.com/keys](https://console.groq.com/keys)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Token Limits | Features |
|---|---|---|---|---|
| **Free Tier** | **$0.00 / mo** | 30 Requests / Minute (RPM)<br>14,400 Requests / Day (RPD) | Up to 30,000 TPM per model | Full access to all hosted FREE Models, JSON mode, tool calling |
| **Pay-as-you-go** | Usage-based | Higher rate limits (custom) | Flexible TPM limits | Priority inference, enterprise SLA |

---

## 🧠 Top FREE Models on Groq

| Model Name | Model Identifier | Max Context | Best For |
|---|---|---|---|
| **Llama 3.3 70B Versatile** | `llama-3.3-70b-versatile` | 128k tokens | General coding, reasoning, agentic tasks |
| **Llama 3.1 8B Instant** | `llama-3.1-8b-instant` | 128k tokens | Blazing fast autocomplete, summaries |
| **Qwen 2.5 Coder 32B** | `qwen-2.5-coder-32b` | 128k tokens | Code generation, syntax analysis, refactoring |
| **DeepSeek R1 Distill Llama 70B** | `deepseek-r1-distill-llama-70b` | 128k tokens | Mathematical problem solving, complex logic |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key="gsk_your_groq_api_key",
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "How do FREE LLM APIs improve developer productivity?"}],
)

print(response.choices[0].message.content)
```
