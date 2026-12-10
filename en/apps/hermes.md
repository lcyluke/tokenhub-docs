# Hermes Agent

> Let Nous Research's Hermes Agent call Claude through TokenHub, then connect it to WeChat, Feishu, DingTalk, Telegram, Slack and other messaging apps.

- Docs: [https://hermesagent.com/docs](https://hermesagent.com/docs)

You run Hermes yourself. TokenHub only provides the models.

## 1. Create an API key

Create a new key on the **API Keys** page of the TokenHub console:

- Name: `hermes`
- **Model Limits**: select only the models you will use
- **Quota limit**: for example $20 (a running total, not reset monthly). Once the bot is in group chats, every message is billed to this key

## 2. Enter the settings

**Option 1: Interactive (recommended)**

1. Run `hermes model`.
2. Choose **Custom endpoint (self-hosted / VLLM / etc.)**.
3. Enter, in order:
    - API base URL: `https://<your-tokenhub-domain>/v1`
    - API key: the key you just created
    - Model name: for example `claude-sonnet-5-5`

**Option 2: Edit the config file**

Add this to `~/.hermes/config.yaml`:

```yaml
model:
  provider: custom
  base_url: https://<your-tokenhub-domain>/v1
  default: claude-sonnet-5-5
  key_env: TOKENHUB_API_KEY
```

Then add `TOKENHUB_API_KEY=<your key>` to `~/.hermes/.env`. Keep the key in `.env`. Do not put it in `config.yaml`.

Note: `OPENAI_BASE_URL` in `.env` only applies to Hermes's built-in OpenAI provider. A custom endpoint needs the settings above.

## 3. Verify

Say something to Hermes in the terminal. If it replies and the console's **Usage logs** show a request from this key, the setup works.

A messaging gateway that is already running uses the new settings from the next new session. To apply them to all sessions right away, run `hermes gateway restart`.

## Connect messaging apps

Run `hermes gateway setup` and choose a platform. For notes on each platform, see [Chat bots](chat-bots.md).

## Common issues

| Symptom | What to do |
|---|---|
| It still calls another provider | Auxiliary tasks such as vision and compression follow the main model by default. If you set a separate provider for any of them under `auxiliary.*`, change it to `auto` or point it at TokenHub |
| 404 | `base_url` is missing `/v1` |
| Someone floods a group with messages and costs go up | Set a quota limit on the key, and allow only allowlisted users in Hermes |

For more questions, see the [Usage FAQ](../support/usage-faq.md).
