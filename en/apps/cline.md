# Cline / Roo Code

> Use Claude through TokenHub in the Cline or Roo Code extension for VS Code, with the native Anthropic format.

- Cline: [https://cline.bot](https://cline.bot)
- Roo Code: [https://roocode.com](https://roocode.com)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `cline`
- **Model Limits**: select only Claude models
- **Quota limit**: for example $30 (a running total, not reset monthly). A coding agent can send dozens of requests for one task, so test with a small amount first

## 2. Enter the settings

1. Open the extension settings and set **API Provider** to **Anthropic**.
2. In **Anthropic API Key**, enter the key you just created.
3. Check **Use custom base URL** and enter the site root address, without `/v1`:

    ```
    https://<your-tokenhub-domain>
    ```

4. Under **Model**, choose or enter a model name, for example `claude-sonnet-5-5`.

Roo Code's settings have the same or similar names. Enter the values above.

## 3. Verify

Ask the extension to do something small, for example "list the files in the current directory". If it replies and the console's **Usage logs** show a request from this key, the setup works.

## Common issues

| Symptom | What to do |
|---|---|
| 404 | The address has an extra `/v1`. For the Anthropic format, enter only the site root address |
| 400 | Update the extension to the latest version and try again |
| Costs are higher than expected | Coding agents read many files. Check in **Usage logs** that cache reads are working, and set a quota limit on the key |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
