# 安装部署

> 选择适合您的部署方式

> [!IMPORTANT]
> TokenHub 的代码仓库 `github.com/lcyluke/tokenhub` 和镜像 `ghcr.io/lcyluke/tokenhub` 目前仅团队成员可访问。
> 拉取镜像前先登录：`echo <GitHub 个人令牌> | docker login ghcr.io -u <GitHub 用户名> --password-stdin`（令牌需要 `read:packages` 权限）。

## 概述

TokenHub 支持多种部署方式，您可以根据自己的技术背景和使用场景选择最合适的方案。

## 部署方式

  - [**Docker Compose 部署**](deployment-methods/docker-compose-installation.md) — 使用 Docker Compose 编排多个服务，适合生产环境。
  - [**Docker 单容器部署**](deployment-methods/docker-installation.md) — 使用 Docker 镜像快速部署，适合个人使用。
  - [**1Panel 面板部署**](deployment-methods/1panel-installation.md) — 通过 1Panel 图形化界面快速部署。
  - [**宝塔面板部署**](deployment-methods/bt-docker-installation.md) — 通过宝塔面板图形化界面快速部署。
  - [**集群部署模式**](deployment-methods/cluster-deployment.md) — 多节点分布式部署，实现高可用和负载均衡。
  - [**本地开发部署**](deployment-methods/local-development.md) — 适合开发者进行代码贡献和功能定制。

## 配置与维护

  - [**docker-compose.yml 配置**](config-maintenance/docker-compose-yml.md) — 详细了解 Docker Compose 配置文件的各项参数。
  - [**环境变量配置**](config-maintenance/environment-variables.md) — 完整的环境变量配置说明和最佳实践。
  - [**系统更新**](config-maintenance/system-update.md) — 了解如何安全地更新 TokenHub 到最新版本。
