# Chatbox

> 在 Chatbox（桌面、手机、网页）中通过 TokenHub 使用 Claude 等模型。

- 官网：[https://chatboxai.app](https://chatboxai.app)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`chatbox`
- 额度上限：例如 $20（累计金额，不按月重置）

## 2. 填写配置

1. 打开 Chatbox 设置 → **模型提供方** → **添加**。
2. 名称填 `TokenHub`，API 模式选择 **OpenAI API Compatible**。
3. **API Host** 填写：

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. **API Path** 保持默认的 `/chat/completions`。两栏合起来应是 `https://<your-tokenhub-domain>/v1/chat/completions`。
5. **API Key** 填入刚创建的 Key，点「获取模型列表」或手动添加模型名，例如 `claude-sonnet-5-5`。

## 3. 验证

新建对话，选择 TokenHub 下的模型发一条消息。有回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| 每条消息都 404 | `/v1` 或 `/chat/completions` 在两栏里重复了；按上面的写法改正 |
| 获取不到模型列表 | 手动添加模型名，模型名以控制台「定价」页为准 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
