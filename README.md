<p align="center">
  <img src="assets/tokenhub-logo.svg" alt="TokenHub" width="96" />
</p>

# TokenHub 文档 / TokenHub Docs

TokenHub 的使用指南、部署安装、API 参考与应用接入文档。

Guides, installation, API reference and app integrations for TokenHub.

- 在线文档 / Docs site: https://lcyluke.github.io/tokenhub-docs/
- 平台 / Platform: https://github.com/lcyluke/tokenhub
- [中文文档](zh/) · [English](en/)

## 中文

- [使用指南](zh/guide/) — 快速开始和基础使用教程
- [部署安装](zh/installation/) — 选择适合您的部署方式
- [API 参考](zh/api/) — TokenHub 完整接口文档
- [AI 应用](zh/apps/) — 支持的 AI 应用和集成方案
- [插件](zh/plugins/) — 通过任务插件扩展 TokenHub 的图片、视频、音乐及其他任务能力，了解安装、配置与开发流程
- [帮助支持](zh/support/) — 常见问题与问题反馈
- [合规与使用政策](zh/legal/) — 合规声明与可接受使用政策

## English

- [User Guide](en/guide/) — Quick start and basic usage
- [Installation](en/installation/) — Choose the deployment method that suits you
- [API Reference](en/api/) — Complete TokenHub API documentation
- [AI Applications](en/apps/) — Supported AI applications and integrations
- [Plugins](en/plugins/) — Extend TokenHub's image, video, music and other task capabilities with task plugins
- [Help & Support](en/support/) — FAQ and issue reporting
- [Legal](en/legal/) — Compliance statement and acceptable use policy

## 维护 / Maintenance

- 本地预览 / Local preview: `npm ci && npm run docs:dev`
- 名称与链接规则 / Naming and link rules: `python3 tools/rebrand.py`（改动后运行，可重复执行 / safe to re-run）
- 页面推送到 `main` 后由 GitHub Actions 自动发布 / Pushing to `main` publishes the site through GitHub Actions
