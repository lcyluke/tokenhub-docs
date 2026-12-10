# Hermes Agent

> 让 Nous Research 的 Hermes Agent 通过 TokenHub 调用 Claude，再连到微信、飞书、钉钉、Telegram、Slack 等即时通讯工具。

- 文档：[https://hermesagent.com/docs](https://hermesagent.com/docs)

Hermes 由你自己运行，TokenHub 只作为模型来源。

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`hermes`
- 模型限制：只勾选要用的模型
- 额度上限：例如 $20（累计金额，不按月重置）。连到群聊后，每条消息都从这把 Key 扣费

## 2. 填写配置

**方式一：交互式（推荐）**

1. 运行 `hermes model`。
2. 选择 **Custom endpoint (self-hosted / VLLM / etc.)**。
3. 依次填写：
    - API base URL：`https://<your-tokenhub-domain>/v1`
    - API key：刚创建的 Key
    - Model name：例如 `claude-sonnet-5-5`

**方式二：编辑配置文件**

在 `~/.hermes/config.yaml` 中写入：

```yaml
model:
  provider: custom
  base_url: https://<your-tokenhub-domain>/v1
  default: claude-sonnet-5-5
  key_env: TOKENHUB_API_KEY
```

再在 `~/.hermes/.env` 中写入 `TOKENHUB_API_KEY=<你的 Key>`。Key 放在 `.env` 里，不要直接写进 `config.yaml`。

注意：`.env` 里的 `OPENAI_BASE_URL` 只对 Hermes 内置的 OpenAI 服务商生效，自定义端点要用上面的设置。

## 3. 验证

在终端里和 Hermes 说一句话。有回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

已经在运行的消息网关会在下一次新会话使用新配置；要让所有会话立即生效，运行 `hermes gateway restart`。

## 连接即时通讯

运行 `hermes gateway setup` 选择平台。各平台的注意事项见[即时通讯机器人](chat-bots.md)。

## 常见问题

| 现象 | 处理 |
|---|---|
| 仍在调用其他服务商 | 视觉、压缩等辅助任务默认跟随主模型；如果在 `auxiliary.*` 里单独设置过服务商，改为 `auto` 或指向 TokenHub |
| 404 | `base_url` 少了 `/v1` |
| 群里有人刷消息，费用上涨 | 给 Key 设额度上限，并在 Hermes 里只允许白名单用户 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
