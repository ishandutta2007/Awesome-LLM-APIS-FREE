#!/usr/bin/env python3
"""
Test and validate connectivity to FREE LLM APIs and FREE AI Models.
Works with OpenAI-compatible endpoints across top FREE API providers.
"""

import os
import sys
import time
import argparse
import urllib.request
import json

FREE_PROVIDERS = {
    "groq": {
        "name": "Groq FREE LLM API",
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "env_key": "GROQ_API_KEY",
        "model": "llama-3.3-70b-versatile",
    },
    "nvidia": {
        "name": "NVIDIA NIM FREE AI API",
        "url": "https://integrate.api.nvidia.com/v1/chat/completions",
        "env_key": "NVIDIA_API_KEY",
        "model": "meta/llama-3.3-70b-instruct",
    },
    "openrouter": {
        "name": "OpenRouter FREE Models Hub",
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "env_key": "OPENROUTER_API_KEY",
        "model": "meta-llama/llama-3.3-70b-instruct:free",
    },
    "cerebras": {
        "name": "Cerebras FREE AI API",
        "url": "https://api.cerebras.ai/v1/chat/completions",
        "env_key": "CEREBRAS_API_KEY",
        "model": "llama3.1-70b",
    },
    "mistral": {
        "name": "Mistral FREE AI API",
        "url": "https://api.mistral.ai/v1/chat/completions",
        "env_key": "MISTRAL_API_KEY",
        "model": "open-mistral-7b",
    },
    "ollama": {
        "name": "Local Ollama FREE AI",
        "url": "http://localhost:11434/v1/chat/completions",
        "env_key": "OLLAMA_API_KEY",
        "default_key": "ollama",
        "model": "llama3.2",
    },
}

def test_provider(provider_key: str) -> bool:
    provider = FREE_PROVIDERS.get(provider_key.lower())
    if not provider:
        print(f"[-] Unknown provider '{provider_key}'. Available: {', '.join(FREE_PROVIDERS.keys())}")
        return False

    api_key = os.environ.get(provider["env_key"], provider.get("default_key", ""))
    if not api_key:
        print(f"[!] Warning: Environment variable '{provider['env_key']}' is not set. Skipping {provider['name']}.")
        return False

    print(f"\n[+] Testing {provider['name']}...")
    print(f"    Endpoint : {provider['url']}")
    print(f"    FREE Model: {provider['model']}")

    payload = {
        "model": provider["model"],
        "messages": [
            {"role": "user", "content": "Respond with: 'FREE AI API is functional!' in 5 words."}
        ],
        "max_tokens": 30,
        "temperature": 0.2,
    }

    req = urllib.request.Request(
        provider["url"],
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "Awesome-LLM-APIS-FREE-Validator/1.0",
        },
        method="POST"
    )

    start_time = time.time()
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            elapsed = time.time() - start_time
            result = json.loads(response.read().decode("utf-8"))
            answer = result["choices"][0]["message"]["content"].strip()
            print(f"    Latency  : {elapsed:.2f}s")
            print(f"    Response : {answer}")
            print(f"    Status   : SUCCESS [200 OK]")
            return True
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="ignore")
        print(f"    Status   : FAILED [HTTP {e.code}] - {error_body[:200]}")
        return False
    except Exception as e:
        print(f"    Status   : FAILED - {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Test and validate FREE LLM APIs and FREE AI Models.")
    parser.add_argument("--provider", type=str, help="Specific provider to test (groq, nvidia, openrouter, cerebras, mistral, ollama)")
    parser.add_argument("--all", action="store_true", help="Test all configured FREE AI API providers")
    args = parser.parse_args()

    print("=" * 60)
    print(" FREE LLM APIs & FREE AI Models Connection Validator ")
    print("=" * 60)

    if args.provider:
        test_provider(args.provider)
    else:
        tested_any = False
        for p in FREE_PROVIDERS:
            if os.environ.get(FREE_PROVIDERS[p]["env_key"]) or p == "ollama":
                test_provider(p)
                tested_any = True
        if not tested_any:
            print("\nNo API keys detected in environment variables.")
            print("Set at least one key (e.g. GROQ_API_KEY, NVIDIA_API_KEY, OPENROUTER_API_KEY) and rerun.")
            print("Example: export GROQ_API_KEY='gsk_...' && python scripts/test_free_apis.py --provider groq")

if __name__ == "__main__":
    main()
