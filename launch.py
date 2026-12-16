
#!/usr/bin/env python3
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent


def run(command, check=True):
    print("+", " ".join(command), flush=True)
    return subprocess.run(command, cwd=PROJECT_DIR, check=check)


def main():
    parser = argparse.ArgumentParser(
        description="Manage the FastAPI demo web app"
    )

    group = parser.add_mutually_exclusive_group()

    group.add_argument(
        "--down",
        action="store_true",
        help="Stop and remove the app"
    )

    group.add_argument(
        "--logs",
        action="store_true",
        help="Follow application logs"
    )

    group.add_argument(
        "--status",
        action="store_true",
        help="Show service status"
    )

    group.add_argument(
        "--no-build",
        action="store_true",
        help="Run using an existing Docker image without building"
    )

    args = parser.parse_args()

    if shutil.which("docker") is None:
        sys.exit("ERROR: Docker was not found. Install/start Docker first.")

    compose_check = subprocess.run(
        ["docker", "compose", "version"],
        cwd=PROJECT_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    if compose_check.returncode != 0:
        sys.exit("ERROR: Docker Compose v2 is required.")

    if args.down:
        run(["docker", "compose", "down"])

    elif args.logs:
        run(["docker", "compose", "logs", "-f", "web"])

    elif args.status:
        run(["docker", "compose", "ps"])

    else:
        command = ["docker", "compose", "up", "-d"]

        if not args.no_build:
            command.insert(3, "--build")

        run(command)

        time.sleep(3)

        run(["docker", "compose", "ps"], check=False)

        print("\nApplication: http://localhost:8080")
        print("API metrics: http://localhost:8080/api/metrics")
        print("Health:      http://localhost:8080/health")
        print("API docs:    http://localhost:8080/docs")
        print("\nCommands:")
        print("Build & run: python launch.py")
        print("Run image:   python launch.py --no-build")
        print("Stop:        python launch.py --down")
        print("Logs:        python launch.py --logs")


if __name__ == "__main__":
    main()
