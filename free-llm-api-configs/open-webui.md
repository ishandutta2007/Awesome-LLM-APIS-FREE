# Open WebUI — FREE LLM API & FREE AI Setup Guide

Run a self-hosted, ChatGPT-like interface locally with **Open WebUI**, connecting all your **FREE AI**, **FREE Models**, and **FREE APIs** in one unified dashboard.

---

## 💡 How It Works

Open WebUI supports multiple OpenAI-compatible API connections. You can plug in multiple **FREE LLM API** keys (Groq, OpenRouter, Google Gemini, Ollama, Hugging Face) and switch between dozens of **FREE Models** from a clean web UI.

---

## ⚡ Quick Setup with Docker

Run Open WebUI with Docker:

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

Then navigate to `http://localhost:3000`.

---

## 🛠️ Adding FREE AI Connections in Open WebUI

1. Go to **Admin Panel** → **Settings** → **Connections**.
2. Under **OpenAI API**, add your provider connections:

### Connection 1: Groq FREE AI API
- **URL:** `https://api.groq.com/openai/v1`
- **Key:** `gsk_your_groq_api_key`
- **Models:** `llama-3.3-70b-versatile`, `qwen-2.5-coder-32b`

### Connection 2: OpenRouter FREE Models
- **URL:** `https://openrouter.ai/api/v1`
- **Key:** `sk-or-v1-your_openrouter_key`
- **Models:** `meta-llama/llama-3.3-70b-instruct:free`, `google/gemini-2.5-flash:free`

### Connection 3: Local Offline FREE AI (Ollama)
- **URL:** `http://host.docker.internal:11434/v1`
- **Key:** `ollama` (or any string)

---

## 📊 Summary Comparison for Open WebUI Backends

| Provider | Endpoint Type | FREE Models Available | Pricing / Limits |
|---|---|---|---|
| **Groq** | OpenAI Compatible | Llama 3.3 70B, Qwen 2.5, DeepSeek Distill | **100% FREE** (30 RPM, 14,400 RPD) |
| **OpenRouter** | OpenAI Compatible | 35+ multi-provider FREE models | **FREE Tier** (No CC required) |
| **Google Gemini** | OpenAI Compatible / Gemini API | Gemini 2.5 Flash, Flash-Lite | **FREE Tier** (15 RPM, 1,500 RPD) |
| **Ollama (Local)** | Local REST API | Any GGUF model (Llama, Mistral, Qwen) | **100% FREE** & Unlimited offline |
