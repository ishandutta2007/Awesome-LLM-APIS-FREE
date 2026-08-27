# Contributing to Awesome FREE LLM APIs & FREE AI Models Directory

Welcome to the **Awesome FREE LLM APIs** community! Thank you for taking the time to contribute.

Our mission is to maintain the world's most comprehensive, reliable, and up-to-date open developer directory for **FREE AI**, **FREE Models**, and **FREE APIs**. Whether you are discovering a new **FREE LLM API**, fixing changed rate limits, writing integration guides for developer tools, or optimizing test scripts, your contributions empower thousands of developers worldwide to build without paywalls.

---

## 📑 Table of Contents

- [🌟 Our Mission & Community Vision](#-our-mission--community-vision)
- [🎯 Criteria for Inclusion (What Qualifies?)](#-criteria-for-inclusion-what-qualifies)
  - [✅ Allowed FREE AI & FREE API Services](#-allowed-free-ai--free-api-services)
  - [❌ Disallowed & Rejected Submissions](#-disallowed--rejected-submissions)
- [📊 SaaS Products & Pricing Transparency Rules](#-saas-products--pricing-transparency-rules)
- [🛠️ Contribution Categories & Workflows](#️-contribution-categories--workflows)
  - [1. Adding a New FREE AI Provider Breakdown](#1-adding-a-new-free-ai-provider-breakdown)
  - [2. Adding a New FREE AI Tool / IDE Configuration](#2-adding-a-new-free-ai-tool--ide-configuration)
  - [3. Updating Quotas, Endpoints, or Model Deprecations](#3-updating-quotas-endpoints-or-model-deprecations)
  - [4. Improving Validation Scripts & Test Utilities](#4-improving-validation-scripts--test-utilities)
  - [5. Synchronizing Multi-Language Translations](#5-synchronizing-multi-language-translations)
- [📝 Markdown Templates & Boilerplates](#-markdown-templates--boilerplates)
  - [A. Provider Documentation Template](#a-provider-documentation-template)
  - [B. Tool Config Template](#b-tool-config-template)
- [🚀 Step-by-Step Pull Request Guide](#-step-by-step-pull-request-guide)
  - [Git Workflow](#git-workflow)
  - [Commit Message Conventions](#commit-message-conventions)
  - [Pre-Submission PR Checklist](#pre-submission-pr-checklist)
- [🧪 Testing Your Submission with Validation Scripts](#-testing-your-submission-with-validation-scripts)
- [📜 Code of Conduct](#-code-of-conduct)

---

## 🌟 Our Mission & Community Vision

Access to state-of-the-art **FREE LLM APIs** accelerates open-source innovation, lowers barriers for students and independent builders, and democratizes **FREE AI** research. We uphold high data-quality standards so developers never waste time debugging expired keys, deceptive trial credit traps, or broken endpoints.

---

## 🎯 Criteria for Inclusion (What Qualifies?)

### ✅ Allowed FREE AI & FREE API Services

A service or model belongs in this repository if it satisfies **at least one** of these categories:

1. **Permanent FREE Tier:** The provider explicitly provides ongoing, non-expiring access to **FREE Models** without requiring payment details (e.g. Groq, Google AI Studio, Cloudflare Workers AI, Mistral AI).
2. **Developer Grant / Renewable Credits:** The provider offers renewable monthly or initial free developer quotas of at least $1+ value or equivalent requests without hidden auto-billing (e.g. OpenRouter free model catalog, xAI free developer credits, DeepSeek starter grant).
3. **Open-Source Local / Self-Hosted Engines:** 100% free, offline, private AI execution engines exposing OpenAI/REST endpoints (e.g. Ollama, LM Studio, llama.cpp, Jan.ai).
4. **Public & Accessible:** The **FREE AI API** endpoint must be publicly accessible (no closed private beta, manual sales approval, or invite-only waitlists).

---

### ❌ Disallowed & Rejected Submissions

To protect our community, pull requests containing the following will be **immediately closed**:

- ❌ **Pure Advertising / Paid-Only Services:** Commercial SaaS platforms with zero free tier or trial periods that require credit cards upfront.
- ❌ **Reverse-Engineered / Scraped APIs:** Endpoints that impersonate official services, use unauthorized token interception, or violate platform terms of service.
- ❌ **Affiliate & Referral Links:** Submissions containing affiliate tracking IDs, URL shorteners, or spam referral codes.
- ❌ **Dead / Defunct Models:** Models that have been deprecated or decommissioned by the upstream provider.

---

## 📊 SaaS Products & Pricing Transparency Rules

Whenever adding or updating any SaaS provider, aggregator, or hosted platform in tables or guides, **you MUST provide explicit pricing and free tier limits in tabular format**.

### Mandatory Table Schema for Provider Submissions:

```markdown
| SaaS Tier | Price | Request / Rate Limits | Token / Daily Quotas | Features & Restrictions |
|---|---|---|---|---|
| **Free Developer Tier** | **$0.00 / mo** | 30 RPM / 14,400 RPD | 30,000 TPM | Free access to hosted FREE Models, no CC required |
| **Commercial / Paid Tier** | Usage-based | Higher rate limits | Custom TPM | Priority SLAs, fine-tuning |
```

### Table Column Requirements:
1. **SaaS Tier:** Name of the plan (e.g. *Free Tier*, *Developer Trial*, *Pay-as-you-go*).
2. **Price:** Transparent cost (e.g. `$0.00 / mo`, `$5.00 min deposit`, or usage rate per 1M tokens).
3. **Request / Rate Limits:** Expressed in Requests Per Minute (**RPM**) or Requests Per Second (**RPS**).
4. **Token / Daily Quotas:** Expressed in Tokens Per Minute (**TPM**) or Requests Per Day (**RPD**).
5. **Features & Restrictions:** Credit card requirement, phone verification, context window cap, etc.

---

## 🛠️ Contribution Categories & Workflows

### 1. Adding a New FREE AI Provider Breakdown

When introducing a new **FREE LLM API** provider:
1. Create a dedicated markdown document under [`free-ai-providers/`](free-ai-providers/) (e.g., `free-ai-providers/your-provider.md`).
2. Include Base URL, supported **FREE Models**, exact model IDs, authentication instructions, code snippets (Python/cURL), and SaaS pricing table.
3. Update the master comparison table in [`free-ai-providers/README.md`](free-ai-providers/README.md).
4. Add the provider to the primary [`README.md`](README.md) directory table.

---

### 2. Adding a New FREE AI Tool / IDE Configuration

When documenting a new coding agent, CLI tool, or IDE workflow (e.g., Continue.dev, Zed, OpenCode):
1. Create a dedicated setup guide under [`free-llm-api-configs/`](free-llm-api-configs/) (e.g., `free-llm-api-configs/your-tool.md`).
2. Provide step-by-step configuration steps, environment variables, screenshot/UI instructions, and recommended **FREE Models**.
3. Link the new guide in [`free-llm-api-configs/README.md`](free-llm-api-configs/README.md) and [`README.md`](README.md).

---

### 3. Updating Quotas, Endpoints, or Model Deprecations

- If a provider updates rate limits, changes base URLs, or releases newer **FREE Models**, update both the specific provider guide under `free-ai-providers/` and the main `README.md` tables.
- If a provider permanently terminates its free tier, submit an issue or PR to move the provider to an archive section or remove it.

---

### 4. Improving Validation Scripts & Test Utilities

- Enhance [`scripts/test_free_apis.py`](scripts/test_free_apis.py) to support additional provider headers, latency benchmarks, or streaming verifications.
- Ensure all scripts remain dependency-light or use standard libraries where possible.

---

### 5. Synchronizing Multi-Language Translations

- We maintain localized README files (`README.zh-CN.md`, `README.zh-TW.md`, `README.ja.md`, `README.ko.md`).
- If you are fluent in these languages, translations and synchronizations with the main English `README.md` are enthusiastically welcomed!

---

## 📝 Markdown Templates & Boilerplates

### A. Provider Documentation Template

Use this structure when creating a file under `free-ai-providers/<provider-name>.md`:

````markdown
# [Provider Name] FREE LLM API & FREE AI Models Guide

Brief 2-3 sentence overview explaining what [Provider Name] offers in terms of **FREE AI**, **FREE Models**, and **FREE APIs**.

---

## ⚡ Overview & Features

- **Base URL:** `https://api.provider.com/v1`
- **Protocol:** OpenAI API Compatible / Native SDK
- **Credit Card Required:** **No** (or specify registration requirements)
- **Signup / Key Link:** [provider.com/keys](https://provider.com/keys)

---

## 📊 FREE Tier Limits & Pricing

| SaaS Tier | Price | Request Limits | Token / Daily Limits | Features & Notes |
|---|---|---|---|---|
| **Free Tier** | **$0.00 / mo** | 30 RPM | 100,000 TPM / 10,000 RPD | 100% Free; access to hosted FREE Models |
| **Paid Tier** | Usage-based | Custom SLA | Unlimited | Dedicated compute |

---

## 🧠 Top FREE Models on [Provider Name]

| Model Name | Exact Model ID | Context Window | Best For |
|---|---|---|---|
| **Model Name 1** | `model-id-1` | 128k | General reasoning, coding |
| **Model Name 2** | `model-id-2` | 32k | Fast completions, summaries |

---

## 🚀 Quick Code Example (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.provider.com/v1",
    api_key="your_free_api_key",
)

response = client.chat.completions.create(
    model="model-id-1",
    messages=[{"role": "user", "content": "Hello FREE AI!"}],
)

print(response.choices[0].message.content)
```
````

---

### B. Tool Config Template

Use this structure when creating a file under `free-llm-api-configs/<tool-name>.md`:

````markdown
# [Tool Name] — FREE LLM API & FREE AI Setup Guide

Learn how to connect **[Tool Name]** with high-performance **FREE AI**, **FREE Models**, and **FREE APIs**.

---

## 💡 How It Works

Brief explanation of how [Tool Name] handles custom endpoints, environment variables, or config files.

---

## 🛠️ Step-by-Step Configuration

1. Obtain your **FREE API Key** from your preferred provider (Groq, NVIDIA NIM, OpenRouter).
2. Configure your environment or tool settings:

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_your_groq_key"
```

---

## 📊 Recommended FREE Models for [Tool Name]

| Model Name | Provider | Strengths | Pricing / Free Limits |
|---|---|---|---|
| `llama-3.3-70b-versatile` | Groq | Ultra-fast inline edits | **100% Free** (30 RPM, No CC) |
| `deepseek-r1` | OpenRouter | Complex reasoning & logic | **Free Tier** |
````

---

## 🚀 Step-by-Step Pull Request Guide

### Git Workflow

1. **Fork the Repository:** Click the **Fork** button at the top right of the GitHub repository.
2. **Clone Your Fork:**
   ```bash
   git clone https://github.com/YOUR-USERNAME/Awesome-LLM-APIS-FREE.git
   cd Awesome-LLM-APIS-FREE
   ```
3. **Create a Feature Branch:**
   ```bash
   git checkout -b feat/add-groq-models
   ```
4. **Make Your Edits:** Add or modify files following the formatting guidelines above.
5. **Commit Your Changes:**
   ```bash
   git commit -m "feat(provider): add Cerebras FREE AI inference guide"
   ```
6. **Push to GitHub:**
   ```bash
   git push origin feat/add-groq-models
   ```
7. **Open a Pull Request:** Navigate to the original repository on GitHub and click **New Pull Request**.

---

### Commit Message Conventions

We follow standard Conventional Commits:

| Prefix | Use Case | Example |
|---|---|---|
| `feat:` | Adding a new **FREE AI** provider, model, or tool guide | `feat(providers): add Aion Labs FREE API guide` |
| `fix:` | Correcting inaccurate rate limits, broken URLs, or typos | `fix(gemini): update free tier RPM quota` |
| `docs:` | Documentation refactoring or translation updates | `docs(readme): improve FREE Models quickstart section` |
| `refactor:` | Reorganizing files, directories, or tables | `refactor(configs): standardize IDE config guides` |
| `test:` | Updating validation scripts | `test(scripts): add latency check in test_free_apis.py` |

---

### Pre-Submission PR Checklist

Before submitting your pull request, please verify:

- [ ] The service provides a genuine **FREE tier** or recurring free credits.
- [ ] All URLs, endpoints, and model identifiers are verified and active.
- [ ] SaaS platforms include complete **pricing and free limit information** in tabular format.
- [ ] All markdown links use clean relative paths (`free-ai-providers/`, `free-llm-api-configs/`).
- [ ] The change has been cross-referenced in the root [`README.md`](README.md).

---

## 🧪 Testing Your Submission with Validation Scripts

Before opening a PR for a new **FREE LLM API**, test its OpenAI compatibility using our bundled test script:

```bash
# Export your free API key
export TEST_API_KEY="your_key_here"

# Test endpoint response
python scripts/test_free_apis.py --provider groq
```

---

## 📜 Code of Conduct

We are committed to providing a welcoming, inclusive, and harassment-free environment for all contributors regardless of experience level, background, or identity. Please be respectful, constructive, and helpful when reviewing PRs and participating in discussions.

Thank you for contributing to the **FREE AI** and open developer ecosystem!
