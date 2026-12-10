# 原生OpenAI格式

获取当前可用的模型列表。

根据请求头自动识别返回格式：
- 包含 `x-api-key` 和 `anthropic-version` 头时返回 Anthropic 格式
- 包含 `x-goog-api-key` 头或 `key` 查询参数时返回 Gemini 格式
- 其他情况返回 OpenAI 格式

**API:** `GET /v1/models` — [OpenAPI](../../../../../openapi/generated/ai-model/%E6%A8%A1%E5%9E%8B%EF%BC%88Models%EF%BC%89/%E5%88%97%E5%87%BA%E6%A8%A1%E5%9E%8B/get-v1-models-listmodels-383826468.json)
