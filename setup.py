from pathlib import Path

ROOT = Path(__file__).parent

folders = [
    "backend",
    "backend/app",
    "backend/app/api",
    "backend/app/config",
    "backend/app/connectors",
    "backend/app/database",
    "backend/app/models",
    "backend/app/notifications",
    "backend/app/resume",
    "backend/app/scheduler",
    "backend/app/scoring",
    "backend/app/services",
    "backend/app/utils",
    "backend/tests",

    "frontend",
    "frontend/src",
    "frontend/public",

    "docs",
    "scripts",
    "docker",

    ".github",
    ".github/workflows",

    "data",
    "exports",
    "logs"
]

files = [
    "backend/main.py",
    "backend/requirements.txt",

    "backend/app/__init__.py",
    "backend/app/api/__init__.py",
    "backend/app/config/__init__.py",
    "backend/app/connectors/__init__.py",
    "backend/app/database/__init__.py",
    "backend/app/models/__init__.py",
    "backend/app/notifications/__init__.py",
    "backend/app/resume/__init__.py",
    "backend/app/scheduler/__init__.py",
    "backend/app/scoring/__init__.py",
    "backend/app/services/__init__.py",
    "backend/app/utils/__init__.py",

    "README.md",
    ".env",
    ".gitignore",
    "docker-compose.yml"
]

print("Creating folders...")

for folder in folders:
    path = ROOT / folder
    path.mkdir(parents=True, exist_ok=True)

print("Creating files...")

for file in files:
    path = ROOT / file
    path.touch(exist_ok=True)

print("\nProject structure created successfully!")
print(f"Location: {ROOT}")