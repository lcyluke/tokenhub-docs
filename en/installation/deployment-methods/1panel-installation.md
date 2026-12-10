# 1Panel Panel Deployment

This document provides a graphical tutorial for deploying TokenHub using the 1Panel panel.

## Prerequisites

| Item | Requirement |
| --- | --- |
| 1Panel Panel | Latest stable version |
| Recommended OS | Linux (Ubuntu/CentOS/Debian, etc.) |
| Server Configuration | At least 1 core and 2GB RAM |

## Step 1: Install 1Panel Panel

> [!NOTE]
> **Install 1Panel Panel**
>
> For information on 1Panel installation, deployment, and basic features, please refer to the [1Panel Official Documentation](https://1panel.cn/docs/)
>
> After completing the 1Panel installation and deployment, open your browser to the prompted URL to access the 1Panel panel.

![1panel](../../../assets/1panel/1panel.jpg)

## Step 2: Install TokenHub

### Search for Applications

> [!NOTE]
> **Search for Applications**
>
> Go to the application list in the App Store, find the TokenHub application under the [AI] category, and install it.

![1panel-newapi](../../../assets/1panel/1panel-newapi.jpg)

### Configure Parameters

> [!NOTE]
> **Install Application**
>
> Configure TokenHub application parameters on the installation page:

- **Name**: The name of the TokenHub application to be created
- **Version**: Select the version of TokenHub
- **Port**: The service port for the TokenHub application
- **Timezone**: Enter the timezone where the server is located (default Asia/Shanghai)
- **Advanced Settings**: Be sure to check external port access

![newapi-setting](../../../assets/1panel/newapi-setting.jpg)

### Confirm Installation

> [!NOTE]
> **Confirm Installation**
>
> Click Confirm to start the installation. The page will automatically redirect to the installed applications list. Wait for the TokenHub application status to change to Started.

![newapi-start](../../../assets/1panel/newapi-start.jpg)

## Step 3: Configure Environment Variables (Important)

After installation, it is recommended to configure the following key environment variables:

### Required Environment Variables

| Variable | Description | Required |
| --- | --- | --- |
| `SESSION_SECRET` | Session secret, must be consistent for multi-node deployment | **Required** |
| `CRYPTO_SECRET` | Encryption secret, required when using Redis | Conditional |

### Configuration Method

1. In the 1Panel application list, click the **Parameters** button for the TokenHub application
2. Add in the environment variables section:
   - `SESSION_SECRET=your_random_secret_key`
   - `CRYPTO_SECRET=your_crypto_secret_key` (optional)
3. Click **Confirm** to save the configuration
4. Restart the application for the configuration to take effect

### Generate Random Secrets

```bash
# Generate SESSION_SECRET
openssl rand -hex 16

# Or use Linux command
head -c 16 /dev/urandom | xxd -p
```

## Step 4: Access TokenHub

> [!NOTE]
> **Access Application**
>
> - On the `Installed` page, click `Jump` to enter the TokenHub WebUI page
> - Before use, it is recommended to set the `Default Access Address` on the `Panel Settings` page

![newapi-visit](../../../assets/1panel/newapi-visit.jpg)

The first visit will automatically guide you to the initialization page. Follow the on-screen instructions to set up an administrator account and password.

## Common Issues

### Cannot access application interface

1. Check if the application status is "Started"
2. Confirm that the port is correctly mapped and open
3. Check the server firewall and cloud server security group

### Session invalid after login

Ensure the `SESSION_SECRET` environment variable is set and not empty.

### How to update version

1. Log in to 1Panel panel, go to **App Store** → **Upgradable page**
2. Find the TokenHub application, click the **Upgrade** button
3. Select the target version, click **Confirm**

### How to persist data

1Panel applications store data in Docker volumes by default. To customize storage location:

1. In the application parameter settings, configure directory mapping
2. Ensure the `/data` directory is mapped to persistent storage

## Related Links

- [Environment Variables Configuration](../config-maintenance/environment-variables.md)
- [Docker Compose Deployment](docker-compose-installation.md)
- [FAQ](../../support/faq.md)
- [GitHub Repository](https://github.com/QuantumNous/new-api)
