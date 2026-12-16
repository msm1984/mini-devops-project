# DevOps FastAPI Web App

## Requirements
- Docker Desktop or Docker Engine
- Docker Compose v2
- Python 3.8+ on the host to run the launcher script

## Run
```bash
python launch.py
```
Open http://localhost:8080

## Management
```bash
python launch.py --status
python launch.py --logs
python launch.py --down
```

## Change colors without rebuilding
Edit `config/colors.json` on the host and save. Refresh the browser. The file is bind-mounted read-only into the container and read on every page request, so no image rebuild or container restart is needed. Keep at least three valid hexadecimal colors.

## Endpoints
- `/` - HTML dashboard
- `/health` - Docker health check
- `/api/metrics` - JSON metrics
- `/docs` - FastAPI Swagger UI

## Metrics
- CPU is sampled from the FastAPI application process using `psutil.Process.cpu_percent()`.
- RAM is the process resident set size (RSS), displayed in MB.
- Datetime uses the container timezone configured by `TZ` (default `Europe/Berlin`).

These are process-level measurements, not total host CPU/RAM usage.
