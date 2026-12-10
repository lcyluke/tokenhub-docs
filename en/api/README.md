# API Reference

> TokenHub Complete API Documentation

## Overview

TokenHub provides a complete set of RESTful API interfaces, categorized into **AI Model APIs** and **Management APIs**. You can use these interfaces to invoke AI capabilities and perform system management functions.

> [!NOTE]
> **Online Debugging**
>
> You can visit the [Apifox Playground](https://apifox.newapi.ai/) to test and debug API interfaces online, or browse the API documentation below.

## AI Model APIs

AI Model APIs provide access to various AI capabilities and are compatible with the OpenAI API format.

  - [**Model List**](ai-model/models/list/listmodels.md) — Retrieve a list of available models.
  - [**Chat**](ai-model/chat/openai/createchatcompletion.md) — Conversation completion interface.
  - [**Completions**](ai-model/completions/createcompletion.md) — Traditional text completion interface.
  - [**Embeddings**](ai-model/embeddings/createembedding.md) — Text embedding vector generation interface.
  - [**Rerank**](ai-model/rerank/creatererank.md) — Document reranking interface.
  - [**Moderations**](ai-model/moderations/createmoderation.md) — Content safety moderation interface. The content safety moderation interface is one of the compliance tools and does not replace the deployer's own safety governance obligations and upstream content policy requirements. Public-facing services should establish abuse reporting, log auditing, and handling mechanisms.
  - [**Audio**](ai-model/audio/openai/createspeech.md) — Speech recognition and speech synthesis interfaces.
  - [**Real-time Speech**](ai-model/realtime/createrealtimesession.md) — Real-time audio streaming interface.
  - [**Images**](ai-model/images/openai/post-v1-images-generations.md) — AI image generation interface.
  - [**Video**](ai-model/videos/sora/createvideo.md) — AI video generation interface.
  - [**Unimplemented**](ai-model/unimplemented/files/listfiles.md) — Placeholder interface, not yet implemented.

## Management APIs

Management APIs are used for backend operations such as system configuration, user management, and business management.

  - [**System**](management/system/status-get.md) — System information and status interface.
  - [**System Settings**](management/system-settings/option-get.md) — System configuration management interface.
  - [**User Authentication**](management/user-auth/user-login-post.md) — User login, registration, password management, and other interfaces.
  - [**User Management**](management/user-management/user-self-get.md) — User information management interface.
  - [**Two-Factor Authentication**](management/two-factor-auth/user-2fa-status-get.md) — 2FA Two-Factor Authentication interface.
  - [**OAuth**](management/oauth/oauth-github-get.md) — Third-party OAuth login interface.
  - [**Channel Management**](management/channel-management/channel-get.md) — API channel configuration management interface.
  - [**Model Management**](management/model-management/models-get.md) — Model configuration management interface.
  - [**Token Management**](management/token-management/token-get.md) — API token management interface.
  - [**Redemption Codes**](management/redemption/redemption-get.md) — Redemption code management interface.
  - [**Payment**](management/payment/user-topup-info-get.md) — Payment and top-up interfaces.
  - [**Logs**](management/logs/log-get.md) — Usage log query interface.
  - [**Statistics**](management/statistics/data-get.md) — Data statistics interface.
  - [**Tasks**](management/tasks/task-get.md) — Asynchronous task management interface.
  - [**Groups**](management/groups/group-get.md) — User group management interface.
  - [**Vendors**](management/vendors/vendors-get.md) — Vendor management interface.
  - [**Security Verification**](management/security-verification/verify-status-get.md) — Security verification related interfaces.
