# Gemini Media Recognition

Gemini Image, PDF, Audio, Video Recognition Request

⚠️Note: Native Gemini format requests support passing media via inlineData (base64) or fileData.fileUri (a publicly accessible URL, YouTube links included). Accessibility of file URIs uploaded via the Gemini File API depends on the permissions of the upstream channel key, so the use of a publicly accessible URL is recommended. When an OpenAI format (chat/completions) request is converted to Gemini, media is uniformly downloaded and passed as inlineData (base64).

**API:** `POST /v1beta/models/{model}:generateContent` — [OpenAPI](../../../../../openapi/generated/ai-model/%E8%81%8A%E5%A4%A9%EF%BC%88Chat%EF%BC%89/%E5%8E%9F%E7%94%9FGemini%E6%A0%BC%E5%BC%8F/post-v1beta-models-model-generatecontent-geminirelayv1beta-391536411-391536411.json)
