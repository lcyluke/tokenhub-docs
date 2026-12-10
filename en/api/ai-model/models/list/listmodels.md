# Native OpenAI Format

Get a list of currently available models.

Automatically identify the return format based on the request headers:
- Returns Anthropic format when `x-api-key` and `anthropic-version` headers are present
- Returns Gemini format when `x-goog-api-key` header or `key` query parameter is present
- Returns OpenAI format in other cases

**API:** `GET /v1/models` — [OpenAPI](../../../../../openapi/generated/ai-model/%E6%A8%A1%E5%9E%8B%EF%BC%88Models%EF%BC%89/%E5%88%97%E5%87%BA%E6%A8%A1%E5%9E%8B/get-v1-models-listmodels-383826468.json)
