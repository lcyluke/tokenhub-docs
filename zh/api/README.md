# API 参考

> TokenHub 完整接口文档

## 概述

TokenHub 提供完整的 RESTful API 接口，分为 **AI 模型接口** 和 **管理接口** 两大类。您可以通过这些接口实现 AI 能力调用和系统管理功能。

> [!NOTE]
> **在线调试**
>
> 您可以访问 [Apifox 操练场](https://apifox.newapi.ai/) 在线测试和调试 API 接口，或浏览下方的 API 文档。

## AI 模型接口

AI 模型接口提供各种 AI 能力的调用，兼容 OpenAI API 格式。

  - [**模型列表**](ai-model/models/list/listmodels.md) — 获取可用的模型列表。
  - [**聊天**](ai-model/chat/openai/createchatcompletion.md) — 对话补全接口。
  - [**补全**](ai-model/completions/createcompletion.md) — 传统文本补全接口。
  - [**嵌入**](ai-model/embeddings/createembedding.md) — 文本嵌入向量生成接口。
  - [**重排序**](ai-model/rerank/creatererank.md) — 文档重排序接口。
  - [**审查**](ai-model/moderations/createmoderation.md) — 内容安全审核接口。内容安全审核接口是合规工具之一，不替代部署方自身安全治理义务和上游内容政策要求。面向公众服务应建立滥用举报、日志审计和处置机制。
  - [**音频**](ai-model/audio/openai/createspeech.md) — 语音识别和语音合成接口。
  - [**实时语音**](ai-model/realtime/createrealtimesession.md) — 实时音频流接口。
  - [**图像**](ai-model/images/openai/post-v1-images-generations.md) — AI图像生成接口。
  - [**视频**](ai-model/videos/sora/createvideo.md) — AI视频生成接口。
  - [**未实现**](ai-model/unimplemented/files/listfiles.md) — 占位接口，暂未实现。

## 管理接口

管理接口用于系统配置、用户管理、业务管理等后台操作。

  - [**系统**](management/system/status-get.md) — 系统信息和状态接口。
  - [**系统设置**](management/system-settings/option-get.md) — 系统配置管理接口。
  - [**用户认证**](management/user-auth/user-login-post.md) — 用户登录、注册、密码管理等接口。
  - [**用户管理**](management/user-management/user-self-get.md) — 用户信息管理接口。
  - [**双因素认证**](management/two-factor-auth/user-2fa-status-get.md) — 2FA 双因素认证接口。
  - [**OAuth**](management/oauth/oauth-github-get.md) — 第三方 OAuth 登录接口。
  - [**渠道管理**](management/channel-management/channel-get.md) — API 渠道配置管理接口。
  - [**模型管理**](management/model-management/models-get.md) — 模型配置管理接口。
  - [**令牌管理**](management/token-management/token-get.md) — API 令牌管理接口。
  - [**兑换码**](management/redemption/redemption-get.md) — 兑换码管理接口。
  - [**支付**](management/payment/user-topup-info-get.md) — 支付和充值接口。
  - [**日志**](management/logs/log-get.md) — 使用日志查询接口。
  - [**统计**](management/statistics/data-get.md) — 数据统计接口。
  - [**任务**](management/tasks/task-get.md) — 异步任务管理接口。
  - [**分组**](management/groups/group-get.md) — 用户分组管理接口。
  - [**供应商**](management/vendors/vendors-get.md) — 供应商管理接口。
  - [**安全验证**](management/security-verification/verify-status-get.md) — 安全验证相关接口。
