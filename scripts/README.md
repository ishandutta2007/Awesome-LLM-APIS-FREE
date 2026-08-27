# FREE AI & FREE LLM API Test Utilities

Test, benchmark, and validate connectivity to any **FREE AI**, **FREE Models**, and **FREE APIs** using our lightweight test scripts.

---

## 🛠️ Included Utilities

### 1. `test_free_apis.py`
A zero-dependency (or standard `openai` library) test script that validates your configured **FREE LLM API** keys and measures real-time response latency and token streaming.

### Usage:

```bash
# Test with environment variables
export GROQ_API_KEY="gsk_..."
python scripts/test_free_apis.py --provider groq

# Test all configured FREE APIs
python scripts/test_free_apis.py --all
```
