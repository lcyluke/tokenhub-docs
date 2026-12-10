# Obsidian Copilot

> Use Claude through TokenHub in Obsidian's Copilot plugin to ask questions about your notes, summarise them and rewrite them.

- Plugin: [https://github.com/logancyang/obsidian-copilot](https://github.com/logancyang/obsidian-copilot)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `obsidian`
- **Quota limit**: for example $10 (a running total, not reset monthly)

## 2. Enter the settings

1. In Obsidian's community plugins, install and enable **Copilot**.
2. Open Copilot settings → **Model** → **Add Custom Model**.
3. Set **Provider** to **3rd party (openai-format)**.
4. In **Base URL**, enter the address below. It ends in `/v1`. Do not add `/chat/completions`:

    ```
    https://<your-tokenhub-domain>/v1
    ```

5. In **API Key**, enter the key you just created. In **Model Name**, enter a model name, for example `claude-sonnet-5-5`.
6. Click **Verify**. When it passes, click **Add Model**, then set it as the default model and save.

## 3. Verify

In the Copilot panel, ask a question about the current note. If it replies and the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| Verify fails with a cross-origin (CORS) error | Turn on the CORS option in the model settings. With it on, replies no longer stream word by word; they appear all at once |
| 404 | The Base URL is missing `/v1`, or has `/chat/completions` added |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
