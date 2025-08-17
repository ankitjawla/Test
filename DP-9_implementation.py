Got it ✅.  
You want a **Python script** to test whether your **OpenAI API key** works correctly with the OpenAI LLM API.

Here’s a **clean, production-ready Python example** for testing your OpenAI API key:

```python
"""
Test OpenAI API Key with a simple request.

Requirements:
    pip install openai

Usage:
    1. Set your API key in the environment variable:
       export OPENAI_API_KEY="your_api_key_here"
    2. Run:
       python test_openai_key.py
"""

import os
from openai import OpenAI
from openai.error import AuthenticationError, APIConnectionError, RateLimitError, OpenAIError

def test_openai_api_key():
    # Get API key from environment variable
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OPENAI_API_KEY environment variable not set.")
        print("Set it with: export OPENAI_API_KEY='your_api_key_here'")
        return

    client = OpenAI(api_key=api_key)

    try:
        print("🔍 Testing OpenAI API key...")
        # Make a simple request to verify the API key works
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello! Can you confirm my API key works?"}],
            max_tokens=10
        )

        message = response.choices[0].message.content.strip()
        print("✅ API key works! Model replied:", message)

    except AuthenticationError:
        print("❌ Authentication failed: Invalid API key.")
    except APIConnectionError:
        print("❌ Network error: Unable to connect to OpenAI API.")
    except RateLimitError:
        print("⚠️ Rate limit reached: Too many requests.")
    except OpenAIError as e:
        print(f"❌ OpenAI API error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    test_openai_api_key()
```

---

### How It Works
1. **Reads API key** from the environment variable `OPENAI_API_KEY`.
2. **Sends a small test prompt** to `gpt-3.5-turbo`.
3. **Handles errors** for:
   - Invalid key
   - Network issues
   - Rate limits
   - Other API errors
4. Prints a **success message** if the key works.

---

### Example Run
```bash
$ export OPENAI_API_KEY="sk-..."
$ python test_openai_key.py
🔍 Testing OpenAI API key...
✅ API key works! Model replied: Hello!
```

---

Do you want me to also make a **version that doesn’t cost tokens** by using the `models.list()` endpoint instead of making a chat request? That would check the key without generating text.