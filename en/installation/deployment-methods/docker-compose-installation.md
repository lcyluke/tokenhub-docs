# Docker Compose Deployment

This document provides detailed steps for deploying TokenHub using Docker Compose.

## Prerequisites

- Docker and Docker Compose installed
- Recommended OS: Linux (Ubuntu/CentOS/Debian, etc.)

## Deploy with Docker Compose

### Method One: Clone the Project with Git (Recommended)

If you have normal access to GitHub, this method is recommended. The project already includes a complete `docker-compose.yml` configuration file:

```shell
# Download project source code
git clone https://github.com/lcyluke/tokenhub.git

# Enter project directory
cd tokenhub

# Edit docker-compose.yml file as needed
# Use nano editor
nano docker-compose.yml
# Or use vim editor
# vim docker-compose.yml
```

> [!NOTE]
> **Tip**
>
> The included `docker-compose.yml` uses the recommended PostgreSQL and Redis
> setup. Adjust parameters such as ports and passwords before use. MySQL remains
> available as a compatible alternative.

### Method Two: Manually Create Configuration File

If you cannot access GitHub or clone the repository, you can manually create the configuration file:

1. Create a directory for TokenHub deployment:

```shell
mkdir tokenhub
cd tokenhub
```

2. Create the `docker-compose.yml` file in this directory

   You can refer to the configuration examples in the [Docker Compose Configuration Guide](../config-maintenance/docker-compose-yml.md) document and choose according to your needs:
   - For production environments, use the complete configuration with PostgreSQL and Redis.
   - For testing environments, a simplified configuration can be used.

3. Use a text editor to create the file:

```shell
# Use nano editor
nano docker-compose.yml

# Or use vim editor
vim docker-compose.yml
```

Copy the selected configuration content into this file and customize it as needed.

## Start Services

Once the configuration file is ready, whether you cloned it with Git or created it manually, you can use the following command to start the services:

```shell
# Start services using Docker Compose
docker compose up -d
```

This command will automatically pull the required images and start the services in the background.

## View Logs

- **Real-time logs for all services**

```bash
docker compose logs -f
```

- **Logs for a specific service** (Examples: `tokenhub`, `postgres`, `redis`)

```bash
docker compose logs -f tokenhub
docker compose logs -f postgres
docker compose logs -f redis
```

- **View only the last N lines**

```bash
docker compose logs --tail=100 tokenhub
```

- **View logs from a recent period**

```bash
docker compose logs --since=10m tokenhub
```

- **Show timestamps**

```bash
docker compose logs -f -t tokenhub
```

- **Foreground mode debugging (real-time log output with startup)**

```bash
docker compose up
# Or only start and follow a specific service
docker compose up tokenhub
```

Press Ctrl+C to exit foreground mode (this will stop the corresponding service). For background operation, use `-d`.

- **View service list/status**

```bash
docker compose ps
```

- **View logs using container name** (when `container_name` is set, e.g., `tokenhub` in the configuration)

```bash
docker logs -f tokenhub
```

## Stop Services

```shell
# Stop services
docker compose down
```

## Access the System

After the services start successfully, accessing `http://Server_IP:3000` will automatically redirect to the initialization page. Follow the on-screen instructions to manually set up the administrator account and password (only required for the first installation). After initialization, you can log in to the system using the administrator account you set.
