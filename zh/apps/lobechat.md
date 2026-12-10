# LobeChat / LobeHub

> 在 LobeChat 中通过 TokenHub 使用 Claude 等模型。

- 官网：[https://lobehub.com](https://lobehub.com)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`lobechat`
- 额度上限：例如 $20（累计金额，不按月重置）

## 2. 填写配置

1. 打开 LobeChat 设置 → **AI 服务商** → **OpenAI**。
2. **API Key** 填入刚创建的 Key。
3. **API 代理地址** 填写：

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. 点「获取模型列表」，或在模型列表里手动添加模型名，例如 `claude-sonnet-5-5`。

自部署的 LobeChat 也可以用环境变量 `OPENAI_API_KEY` 和 `OPENAI_PROXY_URL` 设置同样的值。

## 3. 验证

在服务商设置里点「连通性检查」，或新建对话选择刚添加的模型发一条消息。控制台「使用日志」里出现这把 Key 的请求即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| 404 | 代理地址少了 `/v1` |
| 模型列表为空 | 手动添加模型名，模型名以控制台「定价」页为准 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
