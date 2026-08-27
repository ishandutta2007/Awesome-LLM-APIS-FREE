# Google Gemini FREE AI API & FREE LLM Models Guide

**Google AI Studio** delivers generous **FREE AI API** access for **Google Gemini** models with native multimodal support and 1M+ token context windows.

---

## ⚡ Overview & Features

- **Base URL:** `https://generativelanguage.googleapis.com/v1beta/openai/` (or native Google GenAI SDK)
- **Protocol:** OpenAI API Compatible endpoint & Native SDK
- **Credit Card Required:** **No** (Google Account required)
- **Signup / Key Link:** [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Free Daily Quota | Pricing Details |
|---|---|---|---|---|
| **Google AI Studio Free Tier** | **$0.00 / mo** | 15 RPM (Gemini Flash)<br>30 RPM (Flash-Lite) | 1,500 Requests / Day (RPD) free | 100% Free with rate limits; user data used to improve Google products per terms |
| **Pay-as-you-go (Vertex AI / Cloud)** | Token-based pricing | Higher / custom quotas | Unlimited paid requests | No data training on paid tier, enterprise SLAs |

---

## 🧠 Top FREE Models on Google AI Studio

| Model Name | Model ID (OpenAI / Native) | Max Context | Modalities | Best For |
|---|---|---|---|---|
| **Gemini 2.5 Flash** | `gemini-2.5-flash` | 1,000,000 tokens | Text, Audio, Images, Video, PDF | High speed, large repository analysis, complex docs |
| **Gemini 2.5 Flash-Lite** | `gemini-2.5-flash-lite` | 1,000,000 tokens | Text, Multimodal | Maximum throughput, high RPM lightweight tasks |
| **Gemini 2.5 Pro (Free Preview)** | `gemini-2.5-pro` | 2,000,000 tokens | Text, Code, Multimodal | Hard coding benchmarks & in-depth reasoning |

---

## 🚀 Quick Code Example (OpenAI SDK Compatible)

```python
from openai import OpenAI

# Google Gemini OpenAI-compatible FREE AI endpoint
client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key="AIzaSy_your_gemini_api_key",
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[{"role": "user", "content": "List the advantages of 1M token context in FREE AI models."}],
)

print(response.choices[0].message.content)
```
