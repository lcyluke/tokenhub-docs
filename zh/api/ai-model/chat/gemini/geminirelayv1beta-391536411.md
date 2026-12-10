# Gemini媒体识别

Gemini图像、PDF、音频、视频识别请求

⚠️注意：原生 Gemini 格式请求支持通过 inlineData（base64）或 fileData.fileUri（可公开访问的 URL，支持 YouTube 链接）传递媒体。通过 Gemini File API 上传的文件 URI 能否访问，取决于上游渠道 Key 的权限，建议优先使用可公开访问的 URL。OpenAI 格式（chat/completions）请求转换为 Gemini 时，媒体将统一下载并转换为 inlineData（base64）传递。

**API:** `POST /v1beta/models/{model}:generateContent` — [OpenAPI](../../../../../openapi/generated/ai-model/%E8%81%8A%E5%A4%A9%EF%BC%88Chat%EF%BC%89/%E5%8E%9F%E7%94%9FGemini%E6%A0%BC%E5%BC%8F/post-v1beta-models-model-generatecontent-geminirelayv1beta-391536411-391536411.json)
