# FREE AI & FREE LLM API Configuration Guides

Integrate **FREE AI**, **FREE Models**, and **FREE APIs** directly into your favorite coding assistants, IDEs, CLI tools, and developer workflows.

Since almost all modern **FREE LLM API** providers expose an OpenAI or Anthropic compatible endpoint, you can swap out expensive paid endpoints with high-performance **FREE AI APIs** in under a minute without modifying your application code.

---

## 🛠️ Supported Tools & Configurations

| Dev Tool / Agent | Protocol / Target | Quick Link | Supported FREE Models & FREE APIs | Pricing / Free Limits |
|---|---|---|---|---|
| **Cursor IDE** | OpenAI API Compatible | [Cursor FREE AI Guide](cursor.md) | Groq, NVIDIA NIM, OpenRouter, Cloudflare | Free core features / Paid Pro ($20/mo) |
| **Claude Code (cc)** | Anthropic API Compatible | [Claude Code FREE AI Guide](claude-code.md) | Groq, OpenRouter, NVIDIA NIM, SiliconFlow | Free CLI tool / Paid Anthropic API backend (bypassed with FREE APIs) |
| **OpenAI Codex CLI** | OpenAI API Compatible | [Codex CLI FREE AI Guide](codex.md) | Groq, Cerebras, OpenRouter, Google Gemini | Open source CLI / Free with FREE LLM API endpoints |
| **Aider CLI** | OpenAI / Anthropic Compatible | [Aider FREE AI Guide](aider.md) | DeepSeek R1, Llama 3.3 70B, Qwen 2.5 Coder | Open source CLI / 100% Free with FREE APIs |
| **Cline & Roo Code** | OpenAI / Custom Endpoint | [Cline FREE AI Guide](cline.md) | OpenRouter, Groq, NVIDIA NIM, Mistral AI | Free open-source extension / Uses FREE LLM APIs |
| **Open WebUI** | OpenAI Base URL | [Open WebUI FREE AI Guide](open-webui.md) | Ollama, Groq, Gemini, Hugging Face | Free self-hosted UI / 100% Free |
| **Python & OpenAI SDK** | Python SDK / HTTP API | [Python FREE LLM API Guide](python-openai-sdk.md) | All OpenAI-compatible FREE LLM APIs | Open source SDK / 100% Free with FREE APIs |

---

## ⚡ General Connection Principles

To connect any AI tool to a **FREE LLM API**:

1. **Obtain your FREE API Key** from your preferred provider (e.g. Groq, Google AI Studio, NVIDIA NIM, OpenRouter).
2. **Find the OpenAI/Anthropic Compatible Base URL** (e.g. `https://api.groq.com/openai/v1`).
3. **Select a supported FREE Model ID** (e.g. `llama-3.3-70b-versatile`, `gemini-2.5-flash`, `deepseek-r1`).
4. **Set your environment variables or IDE settings** (`OPENAI_BASE_URL` + `OPENAI_API_KEY` or `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN`).

---

## 🔗 Quick Navigation

- 📖 [Explore FREE AI Provider Breakdown](../free-ai-providers/README.md)
- 🧪 [Test FREE LLM APIs using our Python test script](../scripts/README.md)
- 🏠 [Return to Main README Hub](../README.md)
