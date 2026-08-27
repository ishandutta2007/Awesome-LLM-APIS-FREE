# NVIDIA NIM FREE AI & FREE LLM API Guide

**NVIDIA NIM** (Inference Microservices) offers access to leading open-weights **FREE AI** and **FREE Models** hosted on enterprise-grade NVIDIA TensorRT-LLM infrastructure.

---

## ⚡ Overview & Features

- **Base URL:** `https://integrate.api.nvidia.com/v1`
- **Protocol:** OpenAI API Compatible
- **Credit Card Required:** **No** (Phone verification required)
- **Signup / Key Link:** [build.nvidia.com](https://build.nvidia.com/settings/api-keys)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Included Credits & Limits | Features |
|---|---|---|---|---|
| **Free Developer Tier** | **$0.00 / mo** | Up to 40 Requests / Minute (RPM) | 1,000 free API credits upon signup | Access to 120+ FREE Models, multimodal & vision endpoints, 1M+ context |
| **Enterprise NIM** | Custom / License | Unlimited private instances | Self-hosted or cloud dedicated | Enterprise support, fine-tuning |

---

## 🧠 Top FREE Models on NVIDIA NIM

| Model Name | Model Identifier | Max Context | Modalities | Best For |
|---|---|---|---|---|
| **Llama 3.3 70B Instruct** | `meta/llama-3.3-70b-instruct` | 128k | Text | Production AI agents, code refactoring |
| **DeepSeek R1** | `deepseek-ai/deepseek-r1` | 128k | Text, Reasoning | Multi-step mathematical reasoning |
| **Z-AI GLM 5.2** | `z-ai/glm-5.2` | 1M | Text, Multimodal | Massive context reasoning & document synthesis |
| **Nemotron 3 Ultra 550B** | `nvidia/nemotron-3-ultra-550b-a55b` | 1M | Text, Reasoning | State-of-the-art enterprise scale benchmarks |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="nvapi-your_nvidia_api_key",
)

response = client.chat.completions.create(
    model="meta/llama-3.3-70b-instruct",
    messages=[{"role": "user", "content": "Explain how NVIDIA NIM accelerates FREE AI inference."}],
)

print(response.choices[0].message.content)
```
