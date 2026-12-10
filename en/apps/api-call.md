# Call from code (curl / Python / Node.js)

> Call TokenHub from your own programs. The same key works with both the OpenAI-compatible format and the native Anthropic format.

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console. Name it after your app (for example `api`) and set a **Quota limit**. Use a separate key for each app so you can see costs per app.

Keep the key in an environment variable. Do not write it into your code:

```bash
export TOKENHUB_API_KEY="<your key>"
```

## 2. OpenAI-compatible format

Address: `https://<your-tokenhub-domain>/v1`

```bash
curl https://<your-tokenhub-domain>/v1/chat/completions \
  -H "Authorization: Bearer $TOKENHUB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-5-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

Python (`pip install openai`):

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://<your-tokenhub-domain>/v1", api_key=os.environ["TOKENHUB_API_KEY"])
reply = client.chat.completions.create(
    model="claude-sonnet-5-5",
    messages=[{"role": "user", "content": "Hello"}],
)
print(reply.choices[0].message.content)
```

Node.js (`npm install openai`):

```js
import OpenAI from 'openai'

const client = new OpenAI({ baseURL: 'https://<your-tokenhub-domain>/v1', apiKey: process.env.TOKENHUB_API_KEY })
const reply = await client.chat.completions.create({
  model: 'claude-sonnet-5-5',
  messages: [{ role: 'user', content: 'Hello' }],
})
console.log(reply.choices[0].message.content)
```

## 3. Native Anthropic format

Address: the site root `https://<your-tokenhub-domain>`. The SDK adds `/v1/messages` itself.

```bash
curl https://<your-tokenhub-domain>/v1/messages \
  -H "x-api-key: $TOKENHUB_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-5-5", "max_tokens": 1024, "messages": [{"role": "user", "content": "Hello"}]}'
```

Python (`pip install anthropic`):

```python
import os
import anthropic

client = anthropic.Anthropic(base_url="https://<your-tokenhub-domain>", api_key=os.environ["TOKENHUB_API_KEY"])
message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello"}],
)
print(message.content[0].text)
```

Use the model names shown on the console's **Pricing** page.

## 4. Verify

Run any of the examples above. If you get a reply and the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| 404 | The OpenAI-format address needs `/v1`. The Anthropic SDK address has no `/v1` |
| Token not provided | The OpenAI format uses `Authorization: Bearer`. The Anthropic format uses `x-api-key` |
| Not enough quota to pre-consume for this request | Your balance can't cover the amount held based on `max_tokens`. Top up, or lower `max_tokens` |

For more errors, see the [Usage FAQ](../support/usage-faq.md#common-errors).
