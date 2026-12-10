# 沉浸式翻译

> 在沉浸式翻译浏览器扩展中用 TokenHub 的模型翻译网页、PDF 和字幕，按用量付费。

- 官网：[https://immersivetranslate.com](https://immersivetranslate.com)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`immersive-translate`
- 模型限制：翻译用 Haiku 即可，成本最低
- 额度上限：例如 $10（累计金额，不按月重置）。整页翻译会发出大量请求，建议设上限

## 2. 填写配置

1. 打开扩展设置 → **翻译服务**，在列表底部添加或启用 **OpenAI**（自定义）服务。
2. **API Key** 填入刚创建的 Key。
3. **自定义 API 接口地址** 填写完整地址。这里和其他工具不同，需要带上 `/chat/completions`：

    ```
    https://<your-tokenhub-domain>/v1/chat/completions
    ```

4. **模型** 选择「自定义模型」，填写模型名，例如 `claude-haiku-5-5`。
5. 把 **每秒最大请求数** 调低，例如 5，避免触发请求数限制。

## 3. 验证

在设置页点「点此测试服务」，或打开任意英文网页点翻译。译文正常显示，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| 404 | 接口地址不完整；需要写到 `/v1/chat/completions` |
| 429 或「您已达到请求数限制」 | 调低每秒最大请求数 |
| 费用比预期高 | 整页和 PDF 翻译会发送全文；换用 Haiku，并给 Key 设额度上限 |

更多问题见[使用 FAQ](../support/usage-faq.md)。
