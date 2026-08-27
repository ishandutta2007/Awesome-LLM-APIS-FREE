# Mistral AI FREE Experimentation Tier Guide

**Mistral AI** offers state-of-the-art open and commercial LLMs with an official **FREE AI API** tier for developers to build prototypes and evaluate **FREE Models**.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.mistral.ai/v1`
- **Protocol:** OpenAI API Compatible / Native Mistral Client
- **Credit Card Required:** **No**
- **Signup / Key Link:** [console.mistral.ai/api-keys](https://console.mistral.ai/api-keys)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Free Token Limits | Pricing Details |
|---|---|---|---|---|
| **Free Experimentation Tier** | **$0.00 / mo** | ~1 Request / Second (RPS) | Up to 500,000 Tokens / Minute (TPM) | Free access to open and selected commercial models |
| **Commercial Tier** | Pay-as-you-go | Custom RPM/TPM | Scaled by volume | Higher rate limits, dedicated enterprise SLA |

---

## 🧠 Top FREE Models on Mistral AI

| Model Name | Mistral Model ID | Context Window | Best For |
|---|---|---|---|
| **Mistral Medium 3.5 (128B)** | `mistral-medium-3-5-128b` | 256k | Complex reasoning, multilingual summarization |
| **Open Mistral 7B** | `open-mistral-7b` | 32k | Fast text classification, entity extraction |
| **Open Mixtral 8x7B** | `open-mixtral-8x7b` | 32k | General coding and generation tasks |
| **Codestral** | `codestral-latest` | 32k | Dedicated programming & code autocompletion |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.mistral.ai/v1",
    api_key="your_mistral_api_key",
)

response = client.chat.completions.create(
    model="open-mistral-7b",
    messages=[{"role": "user", "content": "Explain European AI model advantages."}],
)

print(response.choices[0].message.content)
```
