# Workshop Solutions

This folder contains minimal solutions to all exercises from the Python API Workshop.

## File Structure

### Core Exercises (README.md)

- **exercise1_basic_api.py** - Exercise 1: Hello World API with basic endpoints
- **exercise2_submit_retrieve.py** - Exercise 2: Submit and retrieve data with in-memory storage
- **exercise3_pydantic_validation.py** - Exercise 3: Pydantic models for validation
- **exercise4_constraints_validators.py** - Exercise 4: Field validators and constraints
- **exercise5_database.py** - Exercise 5: SQLite database with SQLModel + prediction endpoint
- **exercise6_cache.py** - Exercise 6: In-memory caching system

### Advanced Exercises (ADVANCED.md)

- **advanced1_ml_model.py** - Advanced 1: Real ML model integration
- **advanced2_api_key_auth.py** - Advanced 2: API key authentication
- **Dockerfile** - Advanced 3: Docker containerization
- **docker-compose.yml** - Advanced 3: Docker Compose configuration

### Complete Solution

- **complete_solution.py** - All features combined in one file

## Running a Solution

To run any solution file:

```bash
# From the workshop root directory
cd /Users/pnl0c12n/Code/python-api-workshop

# Run a specific solution (example: exercise 1)
uv run uvicorn solutions.exercise1_basic_api:app --reload --port 8080
```

Replace `exercise1_basic_api` with the filename (without .py) you want to run.

## Running the Complete Solution

```bash
uv run uvicorn solutions.complete_solution:app --reload --port 8080
```

Note: The complete solution requires:
- `model.pkl` file (run `uv run python train_model.py` first)
- API key in header: `X-API-Key: dev-key-123` or `X-API-Key: prod-key-456`

## Docker Commands (Advanced Exercise 3)

```bash
# Build image
docker build -t my-fastapi-workshop -f solutions/Dockerfile .

# Run container
docker run -p 8080:8080 my-fastapi-workshop

# Or use docker-compose
docker compose -f solutions/docker-compose.yml up
```

## Key Concepts by Exercise

### Exercise 1
- FastAPI app initialization
- GET endpoints
- JSON responses

### Exercise 2
- POST endpoints
- In-memory data storage
- Path parameters

### Exercise 3
- Pydantic BaseModel
- Request/response models
- Automatic validation

### Exercise 4
- @field_validator decorator
- Custom validation logic
- Error messages

### Exercise 5
- SQLModel (combines SQLAlchemy + Pydantic)
- Database sessions
- CREATE and READ operations
- Simple prediction logic

### Exercise 6
- Dictionary-based cache
- Cache invalidation
- Performance optimization

### Advanced 1
- Loading pickle models
- Feature encoding
- Prediction probabilities

### Advanced 2
- Header dependencies
- HTTPException for auth errors
- Protected vs public endpoints

### Advanced 3
- Dockerfile with Python base image
- Docker Compose for services
- Volume mounting for persistence

## Notes

- All solutions are intentionally minimal and straightforward
- No extra features or complexity beyond requirements
- Production code would need error handling, logging, tests, etc.
- SQLite database file (data.db) is created automatically
