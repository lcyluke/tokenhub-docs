# Installation & Deployment

> Choose the deployment method that suits you

> [!IMPORTANT]
> The TokenHub repository `github.com/lcyluke/tokenhub` and the image `ghcr.io/lcyluke/tokenhub` are currently available to team members only.
> Sign in before pulling the image: `echo <GitHub personal token> | docker login ghcr.io -u <GitHub username> --password-stdin` (the token needs `read:packages`).

## Overview

TokenHub supports multiple deployment methods. You can choose the most suitable solution based on your technical background and usage scenario.

## Deployment Methods

  - [**Docker Compose Deployment**](deployment-methods/docker-compose-installation.md) — Orchestrate multiple services using Docker Compose, suitable for production environments.
  - [**Docker Single Container Deployment**](deployment-methods/docker-installation.md) — Quick deployment using Docker image, suitable for personal use.
  - [**1Panel Deployment**](deployment-methods/1panel-installation.md) — Quick deployment via 1Panel graphical interface.
  - [**Baota Panel Deployment**](deployment-methods/bt-docker-installation.md) — Quick deployment via Baota Panel graphical interface.
  - [**Cluster Deployment Mode**](deployment-methods/cluster-deployment.md) — Multi-node distributed deployment for high availability and load balancing.
  - [**Local Development Deployment**](deployment-methods/local-development.md) — Suitable for developers contributing code and customizing features.

## Configuration & Maintenance

  - [**docker-compose.yml Configuration**](config-maintenance/docker-compose-yml.md) — Detailed explanation of Docker Compose configuration file parameters.
  - [**Environment Variables Configuration**](config-maintenance/environment-variables.md) — Complete environment variables configuration guide and best practices.
  - [**System Update**](config-maintenance/system-update.md) — Learn how to safely update TokenHub to the latest version.
