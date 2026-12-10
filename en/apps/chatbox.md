# Chatbox

> Use Claude and other models through TokenHub in Chatbox (desktop, mobile and web).

- Website: [https://chatboxai.app](https://chatboxai.app)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `chatbox`
- **Quota limit**: for example $20 (a running total, not reset monthly)

## 2. Enter the settings

1. Open Chatbox settings → **Model Provider** → **Add**.
2. Enter `TokenHub` as the name and set the API mode to **OpenAI API Compatible**.
3. In **API Host**, enter:

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. Leave **API Path** at the default `/chat/completions`. Together the two fields should read `https://<your-tokenhub-domain>/v1/chat/completions`.
5. In **API Key**, enter the key you just created. Click **Fetch model list** or add a model name by hand, for example `claude-sonnet-5-5`.

## 3. Verify

Start a new chat, pick a model under TokenHub and send a message. If it replies and the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| Every message returns 404 | `/v1` or `/chat/completions` appears in both fields. Fix them as shown above |
| The model list won't load | Add model names by hand. Use the names shown on the console's **Pricing** page |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
