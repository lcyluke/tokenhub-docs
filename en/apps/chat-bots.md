# Chat bots

> Connect TokenHub to WeChat, Feishu, DingTalk, WeCom, Slack and Microsoft Teams. The bot runs on OpenClaw, Hermes, AstrBot or LangBot. TokenHub only provides the models.

## Do these three things first

1. **Create a separate key**: create it on the console's **API Keys** page, name it after the platform (for example `feishu-bot`), and set **Model Limits** and a **Quota limit** (a running total; the key stops when it is reached). Everyone who can message the bot spends this key's quota.
2. **Allow only the people you choose**: turn on the bot's user allowlist or pairing. In group chats, every message that @mentions the bot is billed.
3. **Check where it is used**: Claude is only offered in the countries and regions its provider supports. If the bot serves a team or customers, make sure its users are in a supported region.

Always use the address `https://<your-tokenhub-domain>/v1`. For the exact settings, see [OpenClaw](openclaw.md), [Hermes](hermes.md), [AstrBot](astrbot.md) and [LangBot](langbot.md).

| Platform | Ways to run it |
|---|---|
| WeChat | Hermes, OpenClaw |
| Feishu | OpenClaw, Hermes, AstrBot |
| DingTalk | Hermes, AstrBot, LangBot |
| WeCom | Hermes, AstrBot, LangBot |
| Slack | OpenClaw, Hermes |
| Microsoft Teams | OpenClaw, Hermes |

## WeChat {#wechat}

Hermes and OpenClaw both connect to personal WeChat through Tencent's **iLink Bot API**. You log in by scanning a QR code with WeChat on your phone.

- **Hermes**: the official `weixin` plugin is installed by default. Run `hermes gateway setup`, choose Weixin and scan the code with WeChat. See the [Hermes WeChat docs](https://hermesagent.com/docs/user-guide/messaging/weixin).
- **OpenClaw**: install the external plugin `@tencent-weixin/openclaw-weixin`, maintained by Tencent's WeChat team. On the same machine that runs the Gateway, run `openclaw channels login --channel openclaw-weixin` and scan the code. It supports direct chats only for now. See the [OpenClaw WeChat docs](https://docs.openclaw.ai/channels/wechat).

Note: version 2.4.8 of the OpenClaw WeChat plugin does not use OpenClaw's pairing. If no allowed user IDs are configured, anyone who can message you can trigger the bot. Always configure allowed users first. Tencent's rules for personal WeChat accounts apply. Test with an account that is not important to you first.

## Feishu {#feishu}

1. On the [Feishu Open Platform](https://open.feishu.cn), create a custom app for your organization, turn on its bot capability, and note the App ID and App Secret.
2. Choose how to run it:
    - OpenClaw: the official Feishu plugin. See the [OpenClaw Feishu docs](https://docs.openclaw.ai/channels).
    - Hermes: run `hermes gateway setup` and choose Feishu/Lark.
    - AstrBot: add the Feishu platform in AstrBot and enter the App ID and App Secret. See [AstrBot](astrbot.md).
3. Publish a version of the app, add the bot to a group, and @mention it with a message to test.

## DingTalk {#dingtalk}

1. On the [DingTalk Open Platform](https://open.dingtalk.com), create an app, add a bot, and note the Client ID and Client Secret.
2. Choose how to run it: Hermes (Labs plugin; run `hermes gateway setup` and choose DingTalk), or [AstrBot](astrbot.md) or [LangBot](langbot.md).
3. Add the bot to a group and @mention it to test.

## WeCom {#wecom}

1. In the WeCom admin console, create an app or a smart bot, and note the IDs and secrets it needs.
2. Choose how to run it: Hermes (Labs plugin `wecom`), or [AstrBot](astrbot.md) or [LangBot](langbot.md).
3. Send the bot a message in WeCom to test.

For use inside a company, WeCom is a better fit than personal WeChat: the company manages its members, and people lose access when they leave.

## Slack {#slack}

1. Create an app at [Slack API](https://api.slack.com/apps), add bot permissions, install it to your workspace, and note the Bot Token.
2. Connect it with OpenClaw (official plugin) or Hermes (run `hermes gateway setup` and choose Slack).
3. Invite the bot to a channel and @mention it to test.

## Microsoft Teams {#teams}

1. Register an Azure Bot in the Azure portal and note the app ID and password.
2. Connect it with OpenClaw (official plugin) or Hermes (run `hermes gateway setup` and choose Microsoft Teams).
3. Add the bot in Teams and send it a message to test.

## Verify

Send the bot a message in chat. If it replies and the console's **Usage logs** show a request from this key, the setup works.

For more questions, see the [Usage FAQ](../support/usage-faq.md).
