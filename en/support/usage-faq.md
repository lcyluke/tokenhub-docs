# Usage FAQ

> What to watch out for when you set up tools, call the API and manage spending, plus the causes and fixes for common errors. Administrators who run their own TokenHub should read the [FAQ](faq.md) instead.

## Getting started

### What API address do I enter?

It depends on which API format the tool uses. Unless a tool asks for the full endpoint (for example [Immersive Translate](../apps/immersive-translate.md)), do not add `/chat/completions` or `/messages` to the end.

| Tool type | Address | Example |
|---|---|---|
| Anthropic format (Claude Code and others) | Site root | `https://<your-tokenhub-domain>` |
| OpenAI-compatible format (Cursor, Chatbox, LobeChat, Obsidian Copilot, Hermes and others) | Site address plus `/v1` | `https://<your-tokenhub-domain>/v1` |

Cherry Studio and Fluent Read add `/v1` themselves, so give them the site root.

When a tool asks for a "Base URL", "API address" or "endpoint", it means this address. See [AI apps](../apps/README.md) for each tool's settings.

### What model name do I enter?

Use the model name shown on the console's **Pricing** page, with the same case and hyphens. A tool's built-in model list may not match TokenHub; if the model is missing, type the name in by hand.

### Is one key enough?

It works, but create a separate key for each tool and each bot. When you create a key on the **API Keys** page you can set:

- **Quota limit**: the most this key can spend. It stops when the limit is reached, without affecting your other keys.
- **Model Limits**: the only models this key may call.
- **Expiration**: a temporary key expires on its own.
- **IP Restriction**: if the key only runs on a fixed server, enter that server's IP.

With separate keys, **Usage logs** show what each tool spends, and if one key leaks you can delete it without breaking the others.

## Security and compliance

### Treat your API key like a password

- Never put a key in a code repository, screenshot, document or group chat. If it goes in a config file, make sure that file is not committed to Git.
- If a key leaks, delete or disable it on the **API Keys** page right away, create a new one, and check **Usage logs** for requests you don't recognise.
- Do not share or resell your key. Each person should register their own account.

### Chat bots: anyone who can message the bot spends your key

Once a key is set up in OpenClaw, Hermes, AstrBot, LangBot or another bot, every person who can message that bot uses this key's quota.

- Give each bot its own key with a quota limit and model limits.
- Turn on the bot's user allowlist or pairing so only the people you choose can use it:
  - Hermes denies users who are neither on the allowlist nor paired by direct message.
  - OpenClaw's WeChat plugin (version 2.4.8) does not use OpenClaw's pairing. If no allowed user IDs are configured, anyone who can message you can trigger the bot. Configure allowed users first.
- In group chats every message that mentions the bot is billed. Take extra care in large groups.

### WeChat bots

Hermes and OpenClaw both connect to WeChat through Tencent's **iLink Bot API**: you scan a QR code with WeChat on your phone to log in.

- Hermes: the official `weixin` plugin is installed by default. Run `hermes gateway setup`, choose Weixin and scan the code.
- OpenClaw: an external plugin, `@tencent-weixin/openclaw-weixin`, maintained by Tencent's WeChat team. It supports direct chats only. Log in on the same machine that runs the Gateway.

Tencent's rules for personal WeChat accounts apply. Test with an account that is not important to you first, and set a user allowlist. For use inside a company, consider a WeCom bot instead.

### Where you can use it

Claude and other models are only offered in the countries and regions their providers support. Use TokenHub from a supported region, and do not use proxies or other means to get around regional restrictions. If you run a bot for a team or customers, check where its users are, too.

### Content and use

Follow the model providers' usage policies. Do not send other people's personal information, account passwords or other sensitive data unless you are entitled to process it and need to.

## Common errors

| Error message | Common cause | What to do |
|---|---|---|
| Token not provided | The request has no key, or the key is in the wrong header | OpenAI format: `Authorization: Bearer <key>`. Anthropic format: `x-api-key: <key>` or `Authorization: Bearer <key>` |
| Invalid token | The key is wrong or incomplete; it was deleted or disabled; it has expired; or its own quota limit is used up | All of these return the same message. Check the key's status, expiration and remaining quota on the **API Keys** page |
| Your IP address is not on this token's allowlist | The key has an IP restriction | Add your current outbound IP to the key's **IP Restriction**, or clear it |
| This token has no access to model … | The key has model limits and the model is not included | Edit the key's **Model Limits**, or use another model |
| Model … is not configured for any group available to this request | The model name is misspelled, or the site does not offer that model | Check the name against the **Pricing** page |
| Insufficient user quota | Your balance is used up | Top up and try again |
| Not enough quota to pre-consume for this request | Before a request runs, part of the estimated cost is held (and settled when it finishes); your balance can't cover the hold | Top up, or lower `max_tokens` in the request |
| You have reached the request limit | Too many requests in a short time | Lower concurrency and retry later. Failed requests count too, so make sure the requests themselves are correct |
| No available channel for model … | No upstream is available for this model right now | Retry later; if it keeps happening, [report it](feedback-issues.md) |
| HTTP 404 | `/v1` is missing or doubled, or `/chat/completions` was added | Fix the address as described in "What API address do I enter?" |
| Connection timeout or certificate error | The address uses `http`, or a company network or proxy blocks it | Use the `https` address; try another network |

## Cost and usage

### How do I see what a request cost?

**Usage logs** show the model, tokens and cost of every request. You can filter by time, key and model.

### Why do the logs show cache reads and cache writes?

That is prompt caching. When long chats, long documents or coding tools resend the same opening content, later requests read it from the cache at a much lower price than normal input. Tools such as Claude Code use caching automatically.

### How do I avoid spending more than I meant to?

- Set a quota limit on every key.
- In **Personal Settings**, set a **Reminder threshold** to be notified when your balance drops below it.
- Test long-running agents and bots with a small amount first, check the daily spend, then add more.

### My real spend differs from the homepage estimate

The homepage estimate uses official list prices and typical usage for each scenario. Your real cost depends on your request volume, conversation length and cache hit rate. Click **Save as baseline** in the estimator, and the **Cost tracking** page compares the prediction with your real usage at 1 week, 1 month, 3 months and later checkpoints.

## Tools

### Will Claude Code still use my Claude subscription?

No. Once `ANTHROPIC_BASE_URL` is set, every Claude Code request goes to TokenHub and is billed from your TokenHub balance, not your official subscription. To switch back, remove the two environment variables and reopen the terminal. See [Claude Code](../apps/claude-code.md).

### The tool says the model does not exist, but the console lists it

Some tools add a prefix to model names or rewrite them. Enter the full model name by hand in the tool's custom model settings, turn off automatic model-list fetching, and try again.

### Can I use video and writing tools?

Yes, if the tool lets you set a custom OpenAI-compatible address and key, for example VideoLingo, pyVideoTrans, Novelcrafter, SiYuan or the Obsidian Copilot plugin. Apps that only use their own AI, such as CapCut, cannot connect.

## Account

### I forgot my password

Click **Forgot password?** on the sign-in page and reset it through your registered email.

### Didn't find your question?

Tell us on [Feedback](feedback-issues.md), with the error message, the tool you used and roughly when it happened. Never paste your full API key in feedback.
