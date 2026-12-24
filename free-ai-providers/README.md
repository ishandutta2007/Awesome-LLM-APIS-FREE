# FREE AI & FREE LLM API Providers Directory

Explore detailed breakdowns, free limits, pricing transparency, and endpoint instructions for the top **FREE AI** and **FREE LLM API** platforms.

---

## ⚡ Master Comparison of FREE AI Providers

| Provider | Category | Best FREE Models | Base URL | Credit Card Required? | Pricing / Free Limits | Provider Guide |
|---|---|---|---|---|---|---|
| **Groq** | Cloud LPU | `llama-3.3-70b-versatile`<br>`qwen-2.5-coder-32b` | `https://api.groq.com/openai/v1` | **No** | **100% Free** (30 RPM, 14,400 RPD) | [Groq Guide](groq.md) |
| **NVIDIA NIM** | Cloud GPU | `meta/llama-3.3-70b-instruct`<br>`deepseek-ai/deepseek-r1` | `https://integrate.api.nvidia.com/v1` | **No** (Phone Auth) | **Free Credits** (40 RPM, 1,000 API credits) | [NVIDIA NIM Guide](nvidia-nim.md) |
| **Google Gemini** | Cloud TPU | `gemini-2.5-flash`<br>`gemini-2.5-flash-lite` | `https://generativelanguage.googleapis.com/v1beta` | **No** | **Free Tier** (15 RPM, 1,500 RPD, 1M context) / Paid Pay-as-you-go | [Google Gemini Guide](google-gemini.md) |
| **OpenRouter** | Multi-Provider Aggregator | `meta-llama/llama-3.3-70b-instruct:free`<br>`google/gemini-2.5-flash:free` | `https://openrouter.ai/api/v1` | **No** | **Free Tier** (35+ free models, 50-1000 RPD) / Paid credits | [OpenRouter Guide](openrouter.md) |
| **Cloudflare Workers AI** | Global Edge | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`<br>`@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | **No** | **Free Tier** (10,000 requests / 10k neurons daily free) / Paid Workers plan | [Cloudflare Guide](cloudflare-workers-ai.md) |
| **Mistral AI** | Cloud EU | `mistral-medium-3.5-128b`<br>`open-mistral-7b` | `https://api.mistral.ai/v1` | **No** | **Free Experimentation Tier** (~1 RPS, 500K TPM) / Paid commercial | [Mistral AI Guide](mistral-ai.md) |
| **Cerebras** | Wafer-Scale Engine | `llama3.1-70b`<br>`llama3.1-8b` | `https://api.cerebras.ai/v1` | **No** | **100% Free** (30 RPM, 1M TPD, ~2,000 tps) | [Cerebras Guide](cerebras.md) |
| **Cohere** | Enterprise AI | `command-a-218b`<br>`command-r` | `https://api.cohere.com/v2` | **No** | **Trial Key Free Tier** (20 RPM, 1,000 calls/month) / Paid Production | [Cohere Guide](cohere.md) |
| **MartLLM** | Model marketplace (MCP) | `black-forest-labs/flux-2-flash-text-to-image`<br>`list_models` | `https://api.martllm.com/mcp/public` | **No** to browse / **Yes** to generate | **Keyless MCP** (`tools/list`, `list_models`, `quote`) / Paid from $0.0102 | [MartLLM Guide](martllm.md) |
| **Hugging Face** | Serverless Inference | `meta-llama/Meta-Llama-3.1-8B-Instruct`<br>`Qwen/Qwen2.5-Coder-7B-Instruct` | `https://router.huggingface.co/v1` | **No** | **Free Community Tier** (Credit-metered rate limits) / Paid PRO ($9/mo) | [Hugging Face Guide](huggingface.md) |
| **DeepSeek** | Cloud / Distills | `deepseek-chat`<br>`deepseek-reasoner` | `https://api.deepseek.com/v1` | **No** | **Free Initial Grant** / Ultra-cheap $0.14-0.55/M tokens | [DeepSeek Guide](deepseek.md) |
| **Local & Offline AI** | Self-Hosted | Ollama, LM Studio, llama.cpp | `http://localhost:11434/v1` | **No** | **100% Free Forever** (Unlimited, Zero Cost, Private) | [Local AI Guide](local-offline-ai.md) |

---

## 🧭 Selecting the Right FREE AI Provider

- **For raw speed (<100ms latency):** Groq or Cerebras
- **For massive 1M - 2M context windows:** Google Gemini or NVIDIA NIM
- **For complex mathematical reasoning & coding:** DeepSeek R1 or Qwen 2.5 Coder
- **For multi-model variety in a single API:** OpenRouter
- **For maximum privacy & offline safety:** Ollama or LM Studio
