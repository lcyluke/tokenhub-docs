# Cursor

> 在 Cursor 的对话和 Agent 中通过 TokenHub 使用 Claude 等模型，约 3 分钟完成配置。

- 官网：[https://cursor.com](https://cursor.com)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`cursor`
- 模型限制：只勾选要在 Cursor 里使用的模型
- 额度上限：例如 $30（累计金额，不按月重置），这把 Key 累计花到这个数就停用

## 2. 填写配置

1. 打开 Cursor 设置 → **Models**。
2. 在 **OpenAI API Key** 中填入刚创建的 Key。
3. 打开 **Override OpenAI Base URL**，填写：

    ```
    https://<your-tokenhub-domain>/v1
    ```

4. 点 **Add model**，输入模型名，例如 `claude-sonnet-5-5`。模型名以控制台「定价」页为准。

## 3. 验证

点 **Verify**，出现绿色提示即配置成功。然后在对话或 Agent 中选择刚添加的模型发一条消息，到控制台「使用日志」里能看到这把 Key 的请求。

## 常见问题

| 现象 | 处理 |
|---|---|
| 401 | Key 复制不完整，或 Key 已删除、过期、额度用完。到「API 密钥」页查看状态 |
| 404 | 地址少了 `/v1`，或多写了 `/chat/completions` |
| Tab 补全没有走 TokenHub | Cursor 的 Tab 补全等功能使用 Cursor 自己的模型，自定义 Key 只用于对话和 Agent |
| 模型不存在 | 模型名与「定价」页不一致；手动输入完整模型名 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
