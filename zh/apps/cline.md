# Cline / Roo Code

> 在 VS Code 的 Cline 或 Roo Code 扩展中通过 TokenHub 使用 Claude，用 Anthropic 原生格式接入。

- Cline：[https://cline.bot](https://cline.bot)
- Roo Code：[https://roocode.com](https://roocode.com)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`cline`
- 模型限制：只勾选 Claude 模型
- 额度上限：例如 $30（累计金额，不按月重置）。编程智能体一次任务可能发出几十个请求，建议先小额测试

## 2. 填写配置

1. 打开扩展设置，**API Provider** 选择 **Anthropic**。
2. **Anthropic API Key** 填入刚创建的 Key。
3. 勾选 **Use custom base URL**，填写站点根地址，不要带 `/v1`：

    ```
    https://<your-tokenhub-domain>
    ```

4. **Model** 选择或输入模型名，例如 `claude-sonnet-5-5`。

Roo Code 的设置项名称相同或相近，按上面的值填写即可。

## 3. 验证

在扩展里让它做一件小事，例如「列出当前目录的文件」。有回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| 404 | 地址多写了 `/v1`。Anthropic 格式只填站点根地址 |
| 400 | 先升级扩展到最新版本再试 |
| 费用比预期高 | 编程智能体会读大量文件；在「使用日志」看缓存读取是否生效，并给 Key 设额度上限 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
