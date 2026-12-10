# Cursor

> Use Claude and other models through TokenHub in Cursor's chat and Agent. Setup takes about 3 minutes.

- Website: [https://cursor.com](https://cursor.com)

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `cursor`
- **Model Limits**: select only the models you will use in Cursor
- **Quota limit**: for example $30 (a running total, not reset monthly). The key stops once it has spent that much in total

## 2. Enter the settings

1. Open Cursor settings → **Models**.
2. In **OpenAI API Key**, enter the key you just created.
3. Turn on **Override OpenAI Base URL** and enter:

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. Click **Add model** and enter a model name, for example `claude-sonnet-5-5`. Use the model names shown on the console's **Pricing** page.

## 3. Verify

Click **Verify**. A green message means the setup works. Then pick the model you added in chat or Agent and send a message. The console's **Usage logs** show the request from this key.

## Common issues

| Symptom | What to do |
|---|---|
| 401 | The key was copied incompletely, or it was deleted, expired or used up its quota. Check its status on the **API Keys** page |
| 404 | The address is missing `/v1`, or `/chat/completions` was added |
| Tab completion doesn't go through TokenHub | Tab completion and some other Cursor features use Cursor's own models. A custom key only applies to chat and Agent |
| Model does not exist | The model name doesn't match the **Pricing** page. Type the full model name by hand |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
