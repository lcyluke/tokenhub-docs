# Immersive Translate

> Translate web pages, PDFs and subtitles with TokenHub models in the Immersive Translate browser extension, and pay for what you use.

- Website: [https://immersivetranslate.com](https://immersivetranslate.com)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `immersive-translate`
- **Model Limits**: Haiku is enough for translation and costs the least
- **Quota limit**: for example $10 (a running total, not reset monthly). Translating whole pages sends many requests, so set a limit

## 2. Enter the settings

1. Open the extension settings → **Translation Services**. At the bottom of the list, add or turn on the **OpenAI** (custom) service.
2. In **API Key**, enter the key you just created.
3. In **Custom API endpoint**, enter the full address. Unlike other tools, this one needs `/chat/completions` at the end:

    ```
    https://<your-tokenhub-domain>/v1/chat/completions
    ```

4. Under **Model**, choose **Custom model** and enter a model name, for example `claude-haiku-5-5`.
5. Lower **Max requests per second**, for example to 5, so you don't hit the request limit.

## 3. Verify

On the settings page, click **Click to test service**, or open any English web page and click translate. If the translation shows up and the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| 404 | The endpoint address is incomplete. It must go all the way to `/v1/chat/completions` |
| 429 or "You have reached the request limit" | Lower **Max requests per second** |
| Costs are higher than expected | Whole-page and PDF translation send the full text. Switch to Haiku and set a quota limit on the key |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
