# Solutions

Reference solutions for the workshop exercises, kept as simple as possible. Each folder holds
the **complete app up to and including that exercise**, so it also contains the solutions of all
earlier exercises.

| Folder | Exercise |
|--------|----------|
| `exercise1/` | Basic API: `/` and `/info` |
| `exercise2/` | Submit and retrieve data (in memory) |
| `exercise3/` | Pydantic models and response schemas |
| `exercise4/` | Constraints (`Field`) and validators (`field_validator`) |
| `exercise5/` | SQLite + SQLModel: persistence, filtering, pagination, `/predict`, indexes |
| `exercise6/` | In-memory cache, cleared on every POST |
| `advanced1/` | `/predict` uses the trained model from `model.pkl` |
| `advanced2/` | API key authentication on `POST /data` and `/predict` (keys: `dev-key-123`, `prod-key-456`) |
| `advanced3/` | Dockerfile and docker-compose with a volume for the SQLite database |

## Running a solution

Run from the repository root, so that `model.pkl` is found and `database.db` is created there:

```bash
uv run uvicorn main:app --reload --port 8080 --app-dir solutions/exercise5
```

Replace `exercise5` with the folder you want to run, then open `/docs` in the web preview.

## Running the Docker solution

The Dockerfile is written to sit in the project root next to `main.py`, `database.py`, `model.pkl`,
`pyproject.toml` and `uv.lock`, just like a learner's own project. To try it without touching your
own files, copy everything into a separate folder:

```bash
mkdir -p ~/docker-test
cp pyproject.toml uv.lock model.pkl solutions/advanced3/{main.py,database.py,Dockerfile,docker-compose.yml} ~/docker-test/
cd ~/docker-test && docker compose up --build
```

The `DATABASE_URL` environment variable puts the database on the `api-data` volume, so data
survives a `docker compose restart`. Remove the volume with `docker compose down -v`.
