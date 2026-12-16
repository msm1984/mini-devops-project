# DevOps FastAPI Web App

A lightweight FastAPI web application packaged with Docker and Docker Compose.

## Requirements

- Docker Desktop or Docker Engine
- Docker Compose v2
- Python 3.8+ on the host to run the launcher script

## Run

### Build and Run

Build the Docker image locally and start the application:

```bash
python launch.py
```

### Run Using an Existing Image

Run the application using an existing Docker image without rebuilding it:

```bash
python launch.py --no-build
```

If the image is not available locally, Docker Compose will pull it from Docker Hub.

**Docker Image:**

```text
mohammadsadeghmontazeri/devops-fastapi-webapp:latest
```

Open the application:

http://localhost:8080

## Management

Check service status:

```bash
python launch.py --status
```

Follow application logs:

```bash
python launch.py --logs
```

Stop and remove the application:

```bash
python launch.py --down
```

## Change Colors Without Rebuilding

Edit `config/colors.json` on the host and save the changes.

Refresh the browser to see the updated colors.

The configuration file is bind-mounted read-only into the container and read on every page request. Therefore, no image rebuild or container restart is required.

Keep at least three valid hexadecimal colors in the configuration file.

## Endpoints

| Endpoint | Description |
|---|---|
| `/` | HTML dashboard |
| `/health` | Application health check |
| `/api/metrics` | JSON system metrics |
| `/docs` | FastAPI Swagger UI |

## Metrics

- **CPU:** Sampled from the FastAPI application process using `psutil.Process.cpu_percent()`.
- **RAM:** Process Resident Set Size (RSS), displayed in MB.
- **Datetime:** Uses the container timezone configured through the `TZ` environment variable. The default timezone is `Asia/Tehran`.

These are process-level measurements, not total host CPU/RAM usage.

## Docker Image and CI/CD

The project supports automated Docker image builds and publishing through GitHub Actions.

On supported pushes and version tags, the workflow builds the image and publishes it to Docker Hub.

The published image can be deployed without building it locally:

```bash
python launch.py --no-build
```
