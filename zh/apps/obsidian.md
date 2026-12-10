# Obsidian Copilot

> 在 Obsidian 的 Copilot 插件中通过 TokenHub 使用 Claude，对笔记提问、总结和改写。

- 插件：[https://github.com/logancyang/obsidian-copilot](https://github.com/logancyang/obsidian-copilot)

## 1. 创建 API Key

在 TokenHub 控制台「API 密钥」页新建一把 Key：

- 名称：`obsidian`
- 额度上限：例如 $10（累计金额，不按月重置）

## 2. 填写配置

1. 在 Obsidian 社区插件中安装并启用 **Copilot**。
2. 打开 Copilot 设置 → **Model** → **Add Custom Model**。
3. **Provider** 选择 **3rd party (openai-format)**。
4. **Base URL** 填写，末尾是 `/v1`，不要带 `/chat/completions`：

    ```
    https://<your-tokenhub-domain>/v1
    ```

5. **API Key** 填入刚创建的 Key，**Model Name** 填模型名，例如 `claude-sonnet-5-5`。
6. 点 **Verify**，通过后点 **Add Model**，再把它设为默认模型并保存。

## 3. 验证

在 Copilot 面板里对当前笔记提一个问题。有回复，并且控制台「使用日志」里出现这把 Key 的请求，即配置成功。

## 常见问题

| 现象 | 处理 |
|---|---|
| Verify 失败，提示跨域（CORS） | 在模型设置里打开 CORS 选项；打开后回复不再逐字显示，而是一次性出现 |
| 404 | Base URL 少了 `/v1` 或多了 `/chat/completions` |

更多问题见[使用 FAQ](../support/usage-faq.md)。
