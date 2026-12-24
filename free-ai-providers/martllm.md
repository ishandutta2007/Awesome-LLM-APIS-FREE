# MartLLM FREE AI & FREE LLM API Guide

**MartLLM** is a marketplace rather than a model vendor: several sellers offer each model and a request is served by one of their offers at the price it quotes. Its public **MCP server** needs no key and no card, so listing and quoting work with zero sign-up.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.martllm.com/mcp/public` (keyless) · `https://api.martllm.com/mcp` (Bearer)
- **Protocol:** MCP over JSON-RPC; `/v1/models` and `/v1/chat/completions` are OpenAI-shaped
- **Credit Card Required:** **No** to browse, list and quote. **Yes** to generate (no free tier, $5 minimum top-up)
- **Signup / Key Link:** [martllm.com/dashboard](https://martllm.com/dashboard)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Token / Daily Limits | Features & Notes |
|---|---|---|---|---|
| **Public MCP endpoint** | **$0.00** | Not published | Not published | No key, no card: `tools/list`, `list_models` and `quote` only, nothing generated |
| **Pay-as-you-go** | Usage-based from $0.0102 | Per seller | Per model | Chat, image, video, music and speech; failed calls cost nothing |

`quote` returns the price of one call before anything is charged. `max_cost` is a plain number in USD and bounds **that call**, not a monthly budget.

---

## 🧠 Top FREE Models on MartLLM

Nothing is free to generate here, so this is the cheapest useful set. All three were checked live and returned real results on the keyless endpoint.

| Model Name | Exact Model ID | Context Window | Best For |
|---|---|---|---|
| **FLUX 2 Flash (text to image)** | `black-forest-labs/flux-2-flash-text-to-image` | n/a (image) | Quoted $0.0255 for a 1k image |
| **Any model, price first** | any id from `list_models` | n/a | Quote before you spend |
| **Abliterated Large Flash** | `abliteration-ai/abliteration-abliterated-model-large-flash` | 1,000,000 | Long-context chat |

Free LLMs are reachable *through* it: pick a seller offering a `:free` variant and the call still costs nothing.

---

## 🔑 Getting a Key and Testing

1. Optional for browse: `curl -s https://api.martllm.com/mcp/public -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'`
2. For generation, create a key at [martllm.com/dashboard](https://martllm.com/dashboard), then `Authorization: Bearer $MARTLLM_API_KEY`.
3. Ask for a price first: `"name":"quote"`, `"arguments":{"model":"black-forest-labs/flux-2-flash-text-to-image","prompt":"a red bicycle","max_cost":0.05}`.

```python
import requests

r = requests.post(
    "https://api.martllm.com/mcp/public",
    json={"jsonrpc": "2.0", "id": 1, "method": "tools/call",
          "params": {"name": "quote", "arguments": {
              "model": "black-forest-labs/flux-2-flash-text-to-image",
              "prompt": "a red bicycle leaning on a brick wall", "max_cost": 0.05}}},
    headers={"Accept": "application/json, text/event-stream"}, timeout=30)
print(r.json())
```

---

## ⚠️ Honest Notes

- **No free tier.** The card is needed before the first image, which is why this entry lives on the keyless browse and quote side.
- Interface is English only; top-up is card only, no Alipay or WeChat.
- Prices and availability are per seller and move; always quote first.
