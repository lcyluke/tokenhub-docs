# Installation and Management

> Import task plugins using the plugin marketplace or official installation URL, and manage their enabled status, versions, and market sources.

## Preparation

Log in to your TokenHub instance as **Root (Super Administrator)**, open "Task Plugins" (`/task-plugins`). Confirm that your deployment version includes the task plugin feature, and enable the main task plugin switch at the top of the page.

Regular API keys are used for model calls and cannot be used to install plugins. If the page is not visible or returns 403, please check your account role and deployment version first.

> [!NOTE]
> **Pre-installation Check**
>
> Plugins can use the credentials of the current channel to construct upstream requests. During installation, you should check the source code, version differences, default Base URL, and allowed extra hosts; successful compilation or hash consistency does not mean the code has undergone a security review.

## Install via the In-Instance Plugin Marketplace

1. Open "Marketplace" within "Task Plugins".
2. Select a market source, search for the target plugin, and view supported models and interfaces.
3. Select the version to install, read the update logs and migration instructions; when upgrading, check the source code differences from the currently installed version.
4. Wait for the plugin source code download and SHA-256 verification to complete, then confirm and select "Install and Enable".
5. Return to the installed list, check the actually effective version; then [configure channels](configuration.md) and [billing](billing.md).

The gateway checks the source hash against the marketplace index, recompiles the plugin and validates its metadata. When enabling a version, it checks for conflicts with active plugins and names the other plugin in the error.

Besides the marketplace, “Upload Plugin” also accepts a local `.js` file, pasted source code or a URL. A manual import is not checked against the marketplace index; to verify against the index hash, install from the marketplace.

## Manage Market Sources

The instance provides an official source and a GitHub source by default. A market source must point to an `index.json` in the index v1 format, not to a website HTML page.

When adding a third-party source, ensure that the index and its referenced plugin files are accessible. Browser import also requires the source site to allow cross-origin reading; if unable to download, check network, CORS, and file size. The current plugin source code limit is **1 MiB**.

## Upgrade and Rollback

- Each plugin is identified by `key + version`. The same key/version cannot upload different source code; modifying a plugin requires using a new version.
- After installing a new version, check the currently effective version in the installed list. You can also activate a saved version from the version list in the plugin details to complete an upgrade or rollback.
- Before upgrading, read the Migration notes, verify model names, Base URLs, usage fields, and prices. Changes to the plugin's default Base URL will not automatically modify existing channels.
- Requests already in processing will consistently use the plugin version active at that time; background polling might use a newly activated version. New versions must be compatible with data from tasks not yet completed, and this should be considered for both upgrades and rollbacks.

## Deactivation and Deletion

First, check associated channels and ongoing tasks, and handle references as prompted on the management page. Do not treat forced operations as routine upgrade steps.

Built-in plugins cannot be deactivated or deleted individually. For custom versions that override built-in plugins, deactivating or removing the override will restore the built-in version; third-party independent plugins will no longer provide corresponding capabilities after deactivation or deletion.

> [!WARNING]
> **Main Task Plugin Switch**
>
> Turning off the main switch will stop the entire task plugin system, including built-in plugins. Ongoing tasks will be handled by timeout cleanup and the main switch should not be treated as a deactivation button for a single plugin.

For installation failures, version conflicts, or inconsistent runtime node status, refer to [FAQ](faq.md).
