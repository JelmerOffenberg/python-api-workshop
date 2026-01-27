# Quick Start Guide

## Prerequisites
- UV package manager (pre-installed in Google Cloud Shell or install from https://docs.astral.sh/uv/)

## Setup (5 minutes)

1. **Clone the repository**
   ```bash
   git clone https://github.com/JelmerOffenberg/python-api-workshop
   cd python-api-workshop
   ```

2. **Install dependencies**
   ```bash
   make install
   ```
   This will:
   - Create a virtual environment in `.venv`
   - Install all required packages (FastAPI, Uvicorn, Pydantic, SQLAlchemy, SQLModel)
   - Lock dependencies in `uv.lock`

3. **Create your main file**
   ```bash
   touch main.py
   ```

4. **Start coding!**
   Open `main.py` and follow the exercises in `README.md`

## Running Your API

```bash
make run
```

Your API will be available at:
- Local: http://localhost:8080
- Google Cloud: Use the web preview button

## Useful Commands

| Command | Description |
|---------|-------------|
| `make install` | Install/sync all dependencies |
| `make run` | Start the API server with hot reload |
| `uv add package-name` | Add a new package |
| `uv run python script.py` | Run a Python script |
| `uv sync` | Sync dependencies (same as make install) |

## Troubleshooting

### Issue: Command not found: uv
**Solution**: Install UV:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Issue: Port 8080 already in use
**Solution**: Change the port in Makefile or run:
```bash
uv run uvicorn main:app --reload --port 8081
```

### Issue: Module not found
**Solution**: Re-sync dependencies:
```bash
make install
```

## Ready to Start?

Head over to `README.md` and start with Exercise 1! 🚀
