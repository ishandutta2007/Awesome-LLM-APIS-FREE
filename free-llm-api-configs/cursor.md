# Cursor IDE — FREE LLM API & FREE AI Config Guide

Supercharge your **Cursor IDE** workflow with high-performance **FREE AI**, **FREE Models**, and **FREE APIs** without paying a dime for proprietary model tokens.

---

## 💡 How It Works

Cursor natively supports custom OpenAI-compatible API endpoints. By pointing Cursor to a **FREE LLM API** base URL and providing a free provider key, you can run chat, inline edits, and agent workflows on top **FREE Models**.

---

## 🛠️ Step-by-Step Setup

1. **Get a FREE API Key** from one of the free providers listed below.
2. Open **Cursor Settings** (`Ctrl+,` or `Cmd+,` → click gear icon at top right) → **Models**.
3. Under the **OpenAI API Key** section:
   - Toggle **Override OpenAI Base URL** to ON.
   - Enter the **FREE API Base URL** (e.g. `https://api.groq.com/openai/v1`).
   - Enter your **FREE API Key** (e.g. `gsk_...`).
4. Click **Save** and under **Model Names / Add Custom Model**, type the exact model ID and enable it.

---

## ⚡ Recommended FREE LLM API Providers for Cursor

| Provider | Base URL | Top FREE Models | FREE Limits & Pricing |
|---|---|---|---|
| **Groq** | `https://api.groq.com/openai/v1` | `llama-3.3-70b-versatile`<br>`qwen-2.5-coder-32b`<br>`deepseek-r1-distill-llama-70b` | **100% FREE** (30 RPM, 14,400 RPD, No Credit Card) |
| **NVIDIA NIM** | `https://integrate.api.nvidia.com/v1` | `meta/llama-3.3-70b-instruct`<br>`deepseek-ai/deepseek-r1`<br>`z-ai/glm-5.2` | **FREE Developer Tier** (40 RPM, 1M context) |
| **OpenRouter** | `https://openrouter.ai/api/v1` | `meta-llama/llama-3.3-70b-instruct:free`<br>`google/gemini-2.5-flash:free`<br>`deepseek/deepseek-r1:free` | **FREE Tier** (35+ free models, up to 1K RPD) |
| **Cloudflare Workers AI** | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`<br>`@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` | **FREE Tier** (10,000 requests/day free, No CC) |
| **Cerebras** | `https://api.cerebras.ai/v1` | `llama3.1-70b`<br>`llama3.1-8b` | **100% FREE** (Ultra fast ~2000 tps, 30 RPM, No CC) |

---

## 🎯 Best FREE Models for Cursor Workflows

- **Cursor Agent Mode / Multi-file Editing:** `llama-3.3-70b-versatile` or `deepseek-ai/deepseek-r1` (Supports complex reasoning & tool calls).
- **Inline Tab Completions & Fast Edits:** `llama-3.1-8b-instant` or `gemini-2.5-flash` (Sub-second response latency).
- **Deep Refactoring & Code Reviews:** `qwen-2.5-coder-32b` or `deepseek-r1` (Excels at syntax generation and logic synthesis).

---

## ⚠️ Important Configuration Notes

- **Exact Model IDs:** Ensure the model name you type in Cursor matches the provider's exact identifier (e.g. `llama-3.3-70b-versatile`).
- **Zero Cost Strategy:** Combine multiple **FREE APIs** (e.g., Groq for day-to-day coding and NVIDIA NIM / OpenRouter for heavy reasoning) for unlimited **FREE AI** programming.
