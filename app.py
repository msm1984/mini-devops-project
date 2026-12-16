import json
import os
import threading
from datetime import datetime
from zoneinfo import ZoneInfo

import psutil
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

app = FastAPI(title="DevOps FastAPI Web App", version="1.0.0")
templates = Jinja2Templates(directory="templates")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COLORS_FILE = os.path.join(BASE_DIR, "config", "colors.json")
PROCESS = psutil.Process(os.getpid())

_color_lock = threading.Lock()
_last_color_index = -1


def load_colors():
    """Read mounted configuration on each request; no rebuild/restart is needed."""
    try:
        with open(COLORS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        colors = data.get("colors", [])
        if not isinstance(colors, list):
            raise ValueError("'colors' must be a list")

        valid_colors = [
            color for color in colors
            if isinstance(color, str)
            and len(color) in (4, 7)
            and color.startswith("#")
            and all(char in "0123456789abcdefABCDEF" for char in color[1:])
        ]

        if len(valid_colors) < 3:
            raise ValueError("At least three valid hex colors are required")

        return valid_colors
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load colors: {error}", flush=True)
        return ["#DCEAFE", "#DCFCE7", "#FCE7F3"]


def next_color(colors):
    """Rotate through configured colors, avoiding consecutive repeats."""
    global _last_color_index
    with _color_lock:
        _last_color_index = (_last_color_index + 1) % len(colors)
        return colors[_last_color_index]


def get_datetime():
    timezone_name = os.getenv("TZ", "UTC")
    try:
        now = datetime.now(ZoneInfo(timezone_name))
    except Exception:
        now = datetime.now().astimezone()
    return now.strftime("%Y-%m-%d %H:%M:%S %Z")


def get_resource_usage():
    cpu_percent = PROCESS.cpu_percent(interval=0.1)
    memory_mb = PROCESS.memory_info().rss / (1024 * 1024)
    return round(cpu_percent, 1), round(memory_mb, 2)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    colors = load_colors()
    background_color = next_color(colors)
    cpu_percent, memory_mb = get_resource_usage()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "background_color": background_color,
            "current_datetime": get_datetime(),
            "cpu_percent": cpu_percent,
            "memory_mb": memory_mb,
        },
    )


@app.get("/health")
def health():
    return JSONResponse({"status": "ok"})


@app.get("/api/metrics")
def metrics():
    """Optional JSON endpoint for checking the latest process metrics."""
    cpu_percent, memory_mb = get_resource_usage()
    return {
        "datetime": get_datetime(),
        "cpu_percent": cpu_percent,
        "memory_mb": memory_mb,
    }
