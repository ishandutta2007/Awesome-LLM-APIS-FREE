# Codex CLI — FREE LLM API & FREE AI Config Guide

Use **Codex CLI** with any OpenAI-compatible **FREE LLM API** or **FREE AI** provider — run coding agent workflows with zero subscription fees using state-of-the-art **FREE Models**.

---

## 💡 How It Works

Codex CLI queries standard OpenAI environment variables `OPENAI_BASE_URL` and `OPENAI_API_KEY`. When configured to point to a **FREE AI API**, Codex dispatches terminal commands and code completions without hitting paid OpenAI tiers.

---

## ⚡ Quick Start with FREE APIs

### 1. Groq (Ultra-Fast FREE LPU Inference)

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_your_groq_api_key"

codex --model "llama-3.3-70b-versatile"
```
- **Get FREE Key:** [console.groq.com/keys](https://console.groq.com/keys)
- **Top FREE Models:** `llama-3.3-70b-versatile`, `qwen-2.5-coder-32b`

---

### 2. NVIDIA NIM (Deep Reasoning & Massive Context)

```bash
export OPENAI_BASE_URL="https://integrate.api.nvidia.com/v1"
export OPENAI_API_KEY="nvapi-your_nvidia_key"

codex --model "meta/llama-3.3-70b-instruct"
```
- **Get FREE Key:** [build.nvidia.com](https://build.nvidia.com/settings/api-keys)
- **Top FREE Models:** `meta/llama-3.3-70b-instruct`, `deepseek-ai/deepseek-r1`

---

### 3. OpenRouter (Multi-Provider FREE Models)

```bash
export OPENAI_BASE_URL="https://openrouter.ai/api/v1"
export OPENAI_API_KEY="sk-or-v1-your_openrouter_key"

codex --model "meta-llama/llama-3.3-70b-instruct:free"
```
- **Get FREE Key:** [openrouter.ai/keys](https://openrouter.ai/workspaces/default/keys)
- **Top FREE Models:** `meta-llama/llama-3.3-70b-instruct:free`, `google/gemini-2.5-flash:free`

---

### 4. Cerebras (Ultra High Speed FREE AI)

```bash
export OPENAI_BASE_URL="https://api.cerebras.ai/v1"
export OPENAI_API_KEY="csk_your_cerebras_key"

codex --model "llama3.1-70b"
```
- **Get FREE Key:** [cloud.cerebras.ai](https://cloud.cerebras.ai/)
- **Top FREE Models:** `llama3.1-70b`, `llama3.1-8b`

---

## 🎯 Model Recommendation Matrix for Codex

| Capability Required | Recommended FREE Models | Provider | Pricing / Limits |
|---|---|---|---|
| **Ultra-Fast Generation** | `llama-3.3-70b-versatile`, `llama3.1-70b` | Groq / Cerebras | 100% FREE (30 RPM, No CC) |
| **Complex Logic & Algorithms** | `deepseek-r1`, `z-ai/glm-5.2` | NVIDIA NIM / OpenRouter | 100% FREE (40 RPM) |
| **Huge Context Windows** | `gemini-2.5-flash` (1M tokens) | Google AI Studio | 100% FREE (15 RPM, 1500 RPD) |
| **Code Architecture & Refactoring** | `qwen-2.5-coder-32b` | Groq / SiliconFlow | 100% FREE (30 RPM) |

---

## 🔒 Persistent Shell Export

Save your preferred **FREE LLM API** setup in `~/.bashrc` or `~/.zshrc`:

```bash
# Set default FREE LLM API for Codex CLI
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_your_free_groq_api_key"
```
