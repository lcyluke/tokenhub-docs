# 即时通讯机器人

> 把 TokenHub 接到微信、飞书、钉钉、企业微信、Slack 和 Microsoft Teams。机器人由 OpenClaw、Hermes、AstrBot 或 LangBot 运行，TokenHub 只作为模型来源。

## 先做这三件事

1. **单独建一把 Key**：在控制台「API 密钥」页新建，名称写平台名（例如 `feishu-bot`），设模型限制和额度上限（累计金额，用完即停）。能给机器人发消息的人，都会消耗这把 Key 的额度。
2. **只允许指定的人使用**：在机器人里打开用户白名单或配对。群聊里每条 @机器人 的消息都会计费。
3. **确认使用地区**：Claude 只在官方支持的国家和地区提供。面向团队或客户的机器人，要确认使用者所在地区在支持范围内。

地址统一填 `https://<your-tokenhub-domain>/v1`，具体填法见 [OpenClaw](openclaw.md)、[Hermes](hermes.md)、[AstrBot](astrbot.md)、[LangBot](langbot.md)。

| 平台 | 可选的运行方式 |
|---|---|
| 微信 | Hermes、OpenClaw |
| 飞书 | OpenClaw、Hermes、AstrBot |
| 钉钉 | Hermes、AstrBot、LangBot |
| 企业微信 | Hermes、AstrBot、LangBot |
| Slack | OpenClaw、Hermes |
| Microsoft Teams | OpenClaw、Hermes |

## 微信 {#wechat}

Hermes 和 OpenClaw 都通过腾讯的 **iLink Bot API** 接入个人微信，用手机微信扫码登录。

- **Hermes**：官方 `weixin` 插件默认安装。运行 `hermes gateway setup`，选择 Weixin，用微信扫码。见 [Hermes 微信文档](https://hermesagent.com/docs/user-guide/messaging/weixin)。
- **OpenClaw**：安装腾讯微信团队维护的外部插件 `@tencent-weixin/openclaw-weixin`，在运行 Gateway 的同一台机器上执行 `openclaw channels login --channel openclaw-weixin` 扫码。目前只支持私聊。见 [OpenClaw 微信文档](https://docs.openclaw.ai/channels/wechat)。

注意：OpenClaw 微信插件 2.4.8 版没有接入 OpenClaw 的配对功能，没有配置允许的用户 ID 时，任何能给你发消息的人都能触发机器人。一定要先配置允许的用户。微信个人号的使用规则以腾讯的规定为准，建议先用不重要的账号测试。

## 飞书 {#feishu}

1. 在[飞书开放平台](https://open.feishu.cn)创建企业自建应用，开启机器人能力，记下 App ID 和 App Secret。
2. 选择一种运行方式：
    - OpenClaw：飞书官方插件，见 [OpenClaw 飞书文档](https://docs.openclaw.ai/channels)。
    - Hermes：运行 `hermes gateway setup` 选择 Feishu/Lark。
    - AstrBot：在 AstrBot 中添加飞书平台，填 App ID 和 App Secret，见 [AstrBot](astrbot.md)。
3. 发布应用版本，把机器人拉进群，@机器人 发一句话测试。

## 钉钉 {#dingtalk}

1. 在[钉钉开放平台](https://open.dingtalk.com)创建应用，添加机器人，记下 Client ID 和 Client Secret。
2. 选择一种运行方式：Hermes（Labs 插件，运行 `hermes gateway setup` 选择 DingTalk），或 [AstrBot](astrbot.md)、[LangBot](langbot.md)。
3. 把机器人加入群，@机器人 测试。

## 企业微信 {#wecom}

1. 在企业微信管理后台创建应用或智能机器人，记下所需的 ID 和密钥。
2. 选择一种运行方式：Hermes（Labs 插件 `wecom`），或 [AstrBot](astrbot.md)、[LangBot](langbot.md)。
3. 在企业微信里给机器人发消息测试。

企业内部使用时，企业微信比个人微信更适合：成员由企业管理，离职即失去访问。

## Slack {#slack}

1. 在 [Slack API](https://api.slack.com/apps) 创建应用，添加机器人权限，安装到工作区，记下 Bot Token。
2. 用 OpenClaw（官方插件）或 Hermes（`hermes gateway setup` 选择 Slack）连接。
3. 邀请机器人进频道，@机器人 测试。

## Microsoft Teams {#teams}

1. 在 Azure 门户注册一个 Azure Bot，记下应用 ID 和密码。
2. 用 OpenClaw（官方插件）或 Hermes（`hermes gateway setup` 选择 Microsoft Teams）连接。
3. 在 Teams 中添加机器人并发消息测试。

## 验证

在聊天里给机器人发一句话。收到回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

更多问题见[使用 FAQ](../support/usage-faq.md)。
