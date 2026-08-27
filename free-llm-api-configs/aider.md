# Aider CLI — FREE LLM API & FREE AI Pair Programming Guide

Pair program in your terminal with **Aider CLI** using the best **FREE AI**, **FREE Models**, and **FREE APIs** without any paid subscriptions.

---

## 💡 How It Works

Aider supports OpenAI and Anthropic compatible base URLs out of the box via CLI arguments or configuration files. You can connect it to **FREE LLM API** endpoints like Groq, OpenRouter, Google Gemini, and DeepSeek.

---

## ⚡ One-Liner Quick Starts

### 1. Groq (Fastest FREE LLM API)

```bash
export GROQ_API_KEY="gsk_your_groq_key"
aider --model openai/llama-3.3-70b-versatile --openai-api-base https://api.groq.com/openai/v1 --openai-api-key $GROQ_API_KEY
```

### 2. Google Gemini (1M+ Token Context FREE AI API)

```bash
export GEMINI_API_KEY="AIzaSy..."
aider --model gemini/gemini-2.5-flash
```

### 3. OpenRouter (Access 35+ FREE Models)

```bash
export OPENROUTER_API_KEY="sk-or-v1-..."
aider --model openrouter/meta-llama/llama-3.3-70b-instruct:free
```

### 4. DeepSeek & Reasoning FREE Models

```bash
export OPENAI_API_BASE="https://api.deepseek.com/v1"
export OPENAI_API_KEY="sk-your_deepseek_key"
aider --model openai/deepseek-reasoner
```

---

## ⚙️ Persistent Configuration (`.aider.conf.yml`)

Create an `.aider.conf.yml` file in your project or home directory:

```yaml
# Aider FREE AI API Configuration
model: openai/llama-3.3-70b-versatile
openai-api-base: https://api.groq.com/openai/v1
openai-api-key: gsk_your_groq_key
edit-format: diff
auto-commits: true
```

---

## 📊 Recommended FREE Models for Aider Pair Programming

| Model | Provider | Strengths | Free Limit & Pricing |
|---|---|---|---|
| `llama-3.3-70b-versatile` | Groq | Ultra-fast diff edits, zero lag | **FREE** (30 RPM, 14,400 RPD, No CC) |
| `gemini-2.5-flash` | Google AI Studio | Huge 1M context for large codebases | **FREE** (15 RPM, 1,500 RPD, No CC) |
| `deepseek-r1` / `deepseek-reasoner` | OpenRouter / DeepSeek | Advanced multi-step logic & bug fixes | **FREE Tier** (40 RPM / Free tokens) |
| `qwen-2.5-coder-32b` | Groq / ModelScope | Clean syntax, multi-language mastery | **FREE** (30 RPM, No CC) |
