# Cline & Roo Code — FREE LLM API & FREE AI Config Guide

Turn your VS Code editor into an autonomous coding agent using **Cline** (or **Roo Code**) powered by **FREE AI**, **FREE Models**, and **FREE APIs**.

---

## 💡 How It Works

Cline and Roo Code allow developers to select custom API providers using standard OpenAI, OpenRouter, or Anthropic compatible endpoints. By connecting Cline to **FREE LLM API** providers, you unlock autonomous terminal execution, file editing, and testing without any token costs.

---

## 🛠️ Configuration Steps in VS Code

1. Install the **Cline** (or **Roo Code**) extension from the VS Code Marketplace.
2. Click the Cline icon in the activity bar and open **Settings** (gear icon).
3. Under **API Provider**, select **OpenAI Compatible** or **OpenRouter**.
4. Configure your chosen **FREE AI** provider details:
   - **Base URL:** Enter provider base URL (e.g. `https://api.groq.com/openai/v1` or `https://openrouter.ai/api/v1`).
   - **API Key:** Paste your **FREE API Key**.
   - **Model ID:** Enter the desired **FREE Model ID** (e.g. `llama-3.3-70b-versatile` or `meta-llama/llama-3.3-70b-instruct:free`).

---

## ⚡ Recommended FREE Providers for Cline

| Provider | Provider Type Setting | Base URL | Recommended FREE Models | Pricing / Free Limits |
|---|---|---|---|---|
| **Groq** | OpenAI Compatible | `https://api.groq.com/openai/v1` | `llama-3.3-70b-versatile`<br>`qwen-2.5-coder-32b` | **100% FREE** (30 RPM, 14.4k RPD, No CC) |
| **OpenRouter** | OpenRouter | `https://openrouter.ai/api/v1` | `meta-llama/llama-3.3-70b-instruct:free`<br>`deepseek/deepseek-r1:free` | **FREE Tier** (35+ free models) |
| **NVIDIA NIM** | OpenAI Compatible | `https://integrate.api.nvidia.com/v1` | `meta/llama-3.3-70b-instruct`<br>`deepseek-ai/deepseek-r1` | **FREE Tier** (40 RPM, 1M context) |
| **Mistral AI** | OpenAI Compatible | `https://api.mistral.ai/v1` | `mistral-medium-3.5-128b`<br>`open-mistral-7b` | **FREE Tier** (~1 RPS, 500K TPM, No CC) |

---

## 💡 Best Practices for Agentic FREE AI

- **Model Intelligence:** Autonomous agents perform complex tool loops (reading files, listing directories, executing tests). Ensure you choose 70B+ or reasoning **FREE Models** (`llama-3.3-70b-versatile`, `deepseek-r1`).
- **Context Management:** Enable auto-context pruning in Cline settings to stay well within token limits.
