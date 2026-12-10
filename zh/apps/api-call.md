# 代码调用（curl / Python / Node.js）

> 在自己的程序里调用 TokenHub。同一把 Key 同时支持 OpenAI 兼容格式和 Anthropic 原生格式。

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key，名称写应用名（例如 `api`），设额度上限。每个应用单独一把 Key，便于按应用看费用。

把 Key 放在环境变量里，不要写进代码：

```bash
export TOKENHUB_API_KEY="<你的 Key>"
```

## 2. OpenAI 兼容格式

地址：`https://<your-tokenhub-domain>/v1`

```bash
curl https://<your-tokenhub-domain>/v1/chat/completions \
  -H "Authorization: Bearer $TOKENHUB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-5-5", "messages": [{"role": "user", "content": "你好"}]}'
```

Python（`pip install openai`）：

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://<your-tokenhub-domain>/v1", api_key=os.environ["TOKENHUB_API_KEY"])
reply = client.chat.completions.create(
    model="claude-sonnet-5-5",
    messages=[{"role": "user", "content": "你好"}],
)
print(reply.choices[0].message.content)
```

Node.js（`npm install openai`）：

```js
import OpenAI from 'openai'

const client = new OpenAI({ baseURL: 'https://<your-tokenhub-domain>/v1', apiKey: process.env.TOKENHUB_API_KEY })
const reply = await client.chat.completions.create({
  model: 'claude-sonnet-5-5',
  messages: [{ role: 'user', content: '你好' }],
})
console.log(reply.choices[0].message.content)
```

## 3. Anthropic 原生格式

地址：站点根地址 `https://<your-tokenhub-domain>`，SDK 会自己加上 `/v1/messages`。

```bash
curl https://<your-tokenhub-domain>/v1/messages \
  -H "x-api-key: $TOKENHUB_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model": "claude-sonnet-5-5", "max_tokens": 1024, "messages": [{"role": "user", "content": "你好"}]}'
```

Python（`pip install anthropic`）：

```python
import os
import anthropic

client = anthropic.Anthropic(base_url="https://<your-tokenhub-domain>", api_key=os.environ["TOKENHUB_API_KEY"])
message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "你好"}],
)
print(message.content[0].text)
```

模型名以控制台「定价」页为准。

## 4. 验证

运行上面任一示例，收到回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| 404 | OpenAI 格式的地址要带 `/v1`；Anthropic SDK 的地址不带 `/v1` |
| 未提供令牌 | OpenAI 格式用 `Authorization: Bearer`，Anthropic 格式用 `x-api-key` |
| 预扣费额度失败 | 余额不足以按 `max_tokens` 预扣；充值或调小 `max_tokens` |

更多报错见[使用 FAQ](../support/usage-faq.md#常见报错)。
