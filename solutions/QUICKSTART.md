# Quick Reference - Solutions Overview

## Exercise Mapping

| Exercise | File | Key Concepts |
|----------|------|--------------|
| Ex 1 | `exercise1_basic_api.py` | FastAPI basics, GET endpoints |
| Ex 2 | `exercise2_submit_retrieve.py` | POST endpoint, in-memory storage |
| Ex 3 | `exercise3_pydantic_validation.py` | Pydantic models, automatic validation |
| Ex 4 | `exercise4_constraints_validators.py` | Field validators, custom constraints |
| Ex 5 | `exercise5_database.py` | SQLModel, SQLite, prediction endpoint |
| Ex 6 | `exercise6_cache.py` | Caching, performance optimization |
| Adv 1 | `advanced1_ml_model.py` | ML model integration, pickle |
| Adv 2 | `advanced2_api_key_auth.py` | Authentication, dependencies |
| Adv 3 | `Dockerfile` & `docker-compose.yml` | Containerization |
| Complete | `complete_solution.py` | All features combined |

## Run Commands

```bash
# Exercise 1
uv run uvicorn solutions.exercise1_basic_api:app --reload --port 8080

# Exercise 2
uv run uvicorn solutions.exercise2_submit_retrieve:app --reload --port 8080

# Exercise 3
uv run uvicorn solutions.exercise3_pydantic_validation:app --reload --port 8080

# Exercise 4
uv run uvicorn solutions.exercise4_constraints_validators:app --reload --port 8080

# Exercise 5
uv run uvicorn solutions.exercise5_database:app --reload --port 8080

# Exercise 6
uv run uvicorn solutions.exercise6_cache:app --reload --port 8080

# Advanced 1 (requires model.pkl - run: uv run python train_model.py first)
uv run uvicorn solutions.advanced1_ml_model:app --reload --port 8080

# Advanced 2 (requires API key header)
uv run uvicorn solutions.advanced2_api_key_auth:app --reload --port 8080

# Complete Solution (requires model.pkl and API key)
uv run uvicorn solutions.complete_solution:app --reload --port 8080
```

## Testing API Key Authentication (Advanced 2 & Complete Solution)

Use one of these API keys in the `X-API-Key` header:
- `dev-key-123`
- `prod-key-456`

### Using curl:
```bash
curl -X POST http://localhost:8080/data \
  -H "X-API-Key: dev-key-123" \
  -H "Content-Type: application/json" \
  -d '{"name": "test", "value": 123.45}'
```

### In FastAPI docs (/docs):
Click the "Authorize" button and enter the API key.

## Sample Data for Testing

### Exercise 3+:
```json
{
  "identifier": 1,
  "timestamp": "2026-01-27T18:00:00",
  "location": "New York",
  "value": 150.5,
  "description": "Sample data entry"
}
```

### Valid Locations:
- New York
- London
- Tokyo
- Paris
- Berlin

## Common Issues

1. **Module not found**: Run `make install` or `uv sync`
2. **Model not found**: Run `uv run python train_model.py`
3. **Port in use**: Change port in command or stop other services
4. **401 Unauthorized**: Add `X-API-Key` header with valid key
5. **Validation errors**: Check data format matches Pydantic model

## Access Interactive Docs

After starting any server, go to:
- Swagger UI: http://localhost:8080/docs
- ReDoc: http://localhost:8080/redoc
