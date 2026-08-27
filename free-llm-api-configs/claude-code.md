# Claude Code (cc) — FREE LLM API & FREE AI Config Guide

Point **Claude Code** (`cc`) at any **FREE LLM API** or **FREE AI** backend in 30 seconds to bypass expensive paid Anthropic tokens using top-tier **FREE Models**.

---

## 💡 How It Works

Claude Code reads `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` from your environment. When you set these variables to point at a **FREE AI API** or OpenAI/Anthropic bridge, Claude Code routes coding requests through high-speed **FREE LLM** endpoints.

---

## ⚡ Quick FREE API Configurations

### 1. Groq (Ultra-Fast Inference, No Credit Card)

```bash
export ANTHROPIC_BASE_URL="https://api.groq.com/openai/v1"
export ANTHROPIC_AUTH_TOKEN="gsk_your_groq_api_key"
export ANTHROPIC_API_KEY=""
```
- **Get FREE API Key:** [console.groq.com/keys](https://console.groq.com/keys)
- **Top FREE Models:** `llama-3.3-70b-versatile`, `qwen-2.5-coder-32b`, `deepseek-r1-distill-llama-70b`
- **FREE Limits:** 30 RPM, 14,400 RPD (Zero cost, no CC required)

---

### 2. NVIDIA NIM (Enterprise Speed, High Rate Limits)

```bash
export ANTHROPIC_BASE_URL="https://integrate.api.nvidia.com/v1"
export ANTHROPIC_AUTH_TOKEN="nvapi-your_nvidia_key"
export ANTHROPIC_API_KEY=""
```
- **Get FREE API Key:** [build.nvidia.com](https://build.nvidia.com/settings/api-keys)
- **Top FREE Models:** `meta/llama-3.3-70b-instruct`, `deepseek-ai/deepseek-r1`, `z-ai/glm-5.2`
- **FREE Limits:** 40 RPM, 1,000+ API credits upon registration

---

### 3. OpenRouter (35+ FREE Models with Single FREE API Key)

```bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api/v1"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your_openrouter_key"
export ANTHROPIC_API_KEY=""
```
- **Get FREE API Key:** [openrouter.ai/keys](https://openrouter.ai/workspaces/default/keys)
- **Top FREE Models:** `meta-llama/llama-3.3-70b-instruct:free`, `google/gemini-2.5-flash:free`, `deepseek/deepseek-r1:free`
- **FREE Limits:** Daily free tier allowances, up to 1,000 RPD

---

### 4. Cloudflare Workers AI (Global Edge FREE AI APIs)

```bash
export ANTHROPIC_BASE_URL="https://api.cloudflare.com/client/v4/accounts/YOUR_ACCOUNT_ID/ai/v1"
export ANTHROPIC_AUTH_TOKEN="your_cloudflare_api_token"
export ANTHROPIC_API_KEY=""
```
- **Get FREE API Key:** [dash.cloudflare.com](https://dash.cloudflare.com/profile/api-tokens)
- **Top FREE Models:** `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b`
- **FREE Limits:** 10,000 requests / 10k neurons daily free

---

### 5. SiliconFlow (Low Latency FREE LLM Models)

```bash
export ANTHROPIC_BASE_URL="https://api.siliconflow.cn/v1"
export ANTHROPIC_AUTH_TOKEN="sk-your_siliconflow_key"
export ANTHROPIC_API_KEY=""
```
- **Get FREE API Key:** [cloud.siliconflow.cn](https://cloud.siliconflow.cn/account/ak)
- **Top FREE Models:** `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, `Qwen/Qwen2.5-Coder-7B-Instruct`
- **FREE Limits:** 30 RPM, 60K TPM free credits

---

## 🔒 Persistent Shell Configuration

To make your **FREE AI API** configuration permanent, add the following to `~/.bashrc`, `~/.zshrc`, or PowerShell `$PROFILE`:

**Bash / Zsh (`~/.zshrc`):**
```bash
# Permanent FREE LLM API backend for Claude Code
export ANTHROPIC_BASE_URL="https://api.groq.com/openai/v1"
export ANTHROPIC_AUTH_TOKEN="gsk_your_groq_api_key_here"
export ANTHROPIC_API_KEY=""
```

**PowerShell (`$PROFILE`):**
```powershell
$env:ANTHROPIC_BASE_URL="https://api.groq.com/openai/v1"
$env:ANTHROPIC_AUTH_TOKEN="gsk_your_groq_api_key_here"
$env:ANTHROPIC_API_KEY=""
```

---

## ⚠️ Key Tips & Caveats

- **Tool Calling:** Claude Code utilizes tool calling for multi-step edits. For best results, use reasoning or coding **FREE Models** such as Llama 3.3 70B, Qwen 2.5 Coder 32B, or DeepSeek R1.
- **Provider Switching:** If you hit rate limits on one **FREE API**, switch `ANTHROPIC_BASE_URL` to an alternate **FREE LLM API** in seconds.
