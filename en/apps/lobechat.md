# LobeChat / LobeHub

> Use Claude and other models through TokenHub in LobeChat.

- Website: [https://lobehub.com](https://lobehub.com)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `lobechat`
- **Quota limit**: for example $20 (a running total, not reset monthly)

## 2. Enter the settings

1. Open LobeChat settings → **AI Service Provider** → **OpenAI**.
2. In **API Key**, enter the key you just created.
3. In **API proxy address**, enter:

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. Click **Fetch model list**, or add a model name to the model list by hand, for example `claude-sonnet-5-5`.

If you host LobeChat yourself, you can also set the same values with the environment variables `OPENAI_API_KEY` and `OPENAI_PROXY_URL`.

## 3. Verify

In the provider settings, click **Connectivity check**, or start a new chat with the model you added and send a message. If the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| 404 | The proxy address is missing `/v1` |
| The model list is empty | Add model names by hand. Use the names shown on the console's **Pricing** page |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
