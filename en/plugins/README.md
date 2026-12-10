# Plugins

> Extend TokenHub's image, video, music, and other task capabilities through task plugins. Learn about installation, configuration, and development processes.

## What are Task Plugins

Task plugins are single-file JavaScript modules running within the TokenHub gateway, used to interface with upstream task submission, result parsing, polling, and artifact downloading. Administrators can extend generative capabilities for images, videos, music, etc., through plugins, without recompiling the gateway for each upstream.

Plugins are responsible for converting requests and responses into a unified data structure. The TokenHub host is responsible for authentication, channel selection, HTTP requests, task persistence, retries, polling, and billing settlement. Plugins only report usage facts and do not independently determine the price users should pay.

> [!NOTE]
> **Version Status**
>
> The current plugin repository still marks Task Plugin API v1
> as a contract not yet officially released. This document is written based on the current plugin repository and TokenHub
> implementation; before installation, please confirm that your gateway version supports the fields and capabilities declared by the plugin. Compatibility cannot be judged solely by
> `apiVersion: 1`.

## Get Started

  - [**Plugin Marketplace**](README.md) — Search for official plugins, view models, interfaces, usage, and update logs, and copy the installation address from the official website.
  - [**Installation & Management**](installation.md) — Install plugins, import official website addresses, upgrade or switch existing versions.
  - [**Channels & Billing**](configuration.md) — Bind plugin channels, configure models, groups, keys, and usage prices.
  - [**Develop Plugins**](development.md) — Start with a complete minimal example to write and validate your own task plugins.

## Built-in Plugins and Custom Versions

| Type                 | Source                    | Management Method                                             |
| -------------------- | ----------------------- | ---------------------------------------------------- |
| Built-in Plugin (Factory)  | Provided with TokenHub program     | Cannot be deleted or disabled individually; can be overridden by a custom version with the same key      |
| Override Version | Installed or uploaded plugin with the same key | Overrides the built-in version when enabled; built-in plugin is restored after disabling or deleting the override version |
| Third-party Plugin           | Installed or uploaded plugin with a new key | After disabling or deleting, the corresponding plugin capabilities become unavailable                     |

The master switch for task plugins controls the entire plugin system, including built-in plugins. Turning it off immediately stops plugin services, and ongoing tasks are subsequently handled by timeout cleanup. Before upgrading, disabling, or deleting, associated channels and unfinished tasks should be checked.

## Who Can Use

- **Root (Super Administrator)**: Install, upload, upgrade, enable/disable, delete, configure marketplace sources, and run debugging.
- **Administrators with plugin binding permissions**: Select available plugins and bind channels in channel management; this is not equivalent to plugin management permissions.
- **API Users**: Use their instance's API key to call open models and interfaces, without needing plugin management permissions.

Task plugins extend the gateway itself. For extensions used by AI coding assistants, see [Skills](../skills/README.md).

## Recommended Configuration Order

1. View plugin models, interfaces, latest versions, and migration instructions in the [Plugin Marketplace](README.md).
2. [Install plugins](installation.md), then [bind channels](configuration.md).
3. [Configure usage and billing](billing.md) according to the fields reported by the plugin.
4. Submit tasks according to the [Calling Guide](usage.md), and check status and artifacts.

## Specifications & Source Code

- [Official Plugin Repository](https://github.com/QuantumNous/new-api-plugins)
- [Task Plugin API v1](https://github.com/QuantumNous/new-api-plugins/blob/main/docs/plugin-api/README.md)
- [Marketplace Index and Release Notes Specification](https://github.com/QuantumNous/new-api-plugins/blob/main/docs/marketplace.md)

The specific plugin version, supported models, and update records are subject to real-time marketplace data.
