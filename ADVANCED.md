# Advanced Exercises

These exercises are for participants who finish the core material early and want to explore more advanced topics. The exercises build on the concepts you've learned and introduce practical extensions that are commonly used in production APIs.

---

## Exercise 1: Integrate a Real Machine Learning Model

**Objective:** Replace the simple threshold-based prediction logic with an actual trained machine learning model using scikit-learn.

### Background
In the core exercises, you created a `/predict` endpoint with simple if-else logic. Real machine learning services work the same way, but instead of hardcoded rules, they use trained models that learn patterns from data. In this exercise, you'll train a simple model and serve it through your API.

### Tasks

1. **Review the Training Script**
   - Open the `train_model.py` file in your repository. This script generates synthetic data, trains a simple Decision Tree classifier, and saves it as a pickle file.
   - A trained `model.pkl` is already included in the repository. Run the script to recreate it yourself: `uv run python train_model.py`
   - Examine the script to understand what features the model expects and what it predicts.

2. **Load the Model in Your API**
   - At the top of your `main.py`, add code to load the trained model from the pickle file when the API starts.
   - Hint: You'll need to import `pickle` and use `pickle.load()` to read the model file.

3. **Update the `/predict` Endpoint**
   - Modify your `/predict` endpoint to use the loaded model instead of the simple threshold logic.
   - The model expects specific features based on your data schema. You may need to transform your input data into the format the model expects.
   - Return the model's prediction in a structured response, such as `{"prediction": "high_risk", "confidence": 0.85}`.

4. **Test Your ML Endpoint**
   - Test the endpoint with various inputs and compare the results to the simple threshold logic.
   - What differences do you notice?
   - How would you explain the model's predictions to a user?

### Questions to Consider
- What happens if someone sends data with a new location the model hasn't seen during training?
- How would you retrain and update the model in a production environment?
- What additional information might you want to return alongside the prediction?

---

## Exercise 2: Implement API Key Authentication

**Objective:** Secure your API by requiring clients to provide a valid API key in the request headers.

### Background
Public APIs often need authentication to control access, track usage, and prevent abuse. API keys are a simple authentication mechanism where clients include a secret key in their requests.

### Tasks

1. **Define Valid API Keys**
   - Create a list or set of valid API keys in your application. For this exercise, you can hardcode them, such as `["dev-key-123", "prod-key-456"]`.
   - In production, these would typically be stored in a database or environment variables.

2. **Create an Authentication Dependency**
   - FastAPI uses dependencies to share logic across endpoints. Create a function that:
     - Extracts the `X-API-Key` header from the request (hint: use `Header` from FastAPI)
     - Checks if the provided key is in your list of valid keys
     - Raises an `HTTPException` with status code 401 if the key is invalid or missing
   - Look at the FastAPI documentation on dependencies and the `Depends` function.

3. **Protect Your Endpoints**
   - Add the authentication dependency to your endpoints that should be protected.
   - You might want to keep some endpoints public (like `/` or `/info`) while protecting others (like `/data` POST and `/predict`).

4. **Test Authentication**
   - Try accessing your protected endpoints without an API key. What happens?
   - Add the `X-API-Key` header with a valid key and test again.
   - What status code and message do users get when authentication fails?

### Questions to Consider
- Which endpoints should require authentication and which should be public?
- How would you implement different permission levels (read-only vs read-write keys)?
- What security considerations should you keep in mind when using API keys?

---

## Exercise 3: Containerize Your API with Docker

**Objective:** Package your API into a Docker container for consistent deployment across different environments.

### Background
Docker containers are lightweight, standalone packages that include everything needed to run your application: code, runtime, libraries, and dependencies. Containers ensure your application runs the same way on your laptop, in testing, and in production. They make deployment simpler and more reliable.

### Tasks

1. **Create a Dockerfile**
   - Create a file named `Dockerfile` in your project root (no file extension).
   - Start with a Python base image: `FROM python:3.12-slim`
   - Set the working directory inside the container: `WORKDIR /app`
   - Copy your project files into the container
   - Install dependencies. Either install `uv` in the image and run `uv sync`, or export a requirements file with `uv export --format requirements-txt > requirements.txt` and install it with pip.
   - Expose port 8080
   - Set the command to run your API with uvicorn

2. **Build Your Docker Image**
   - Run: `docker build -t my-fastapi-workshop .`
   - This creates a Docker image with all your code and dependencies.
   - Check that the image was created: `docker images`

3. **Run Your Container**
   - Run: `docker run -p 8080:8080 my-fastapi-workshop`
   - This starts a container from your image and maps port 8080.
   - Test your API at http://localhost:8080

4. **Create a docker-compose.yml (Optional)**
   - Docker Compose makes it easier to manage container configuration.
   - Create a `docker-compose.yml` file that defines your service.
   - Include the build context, port mapping, and any environment variables.
   - Run with: `docker compose up`

5. **Handle the Database File**
   - Your SQLite database is a file. What happens to it when the container stops?
   - Use a Docker volume to persist the database file between container restarts.
   - Add a volume mount in your docker-compose.yml or docker run command.

### Questions to Consider
- What are the advantages of containerizing your application?
- How would you handle different configurations for development vs production?
- What other services might you want to add to your docker-compose.yml (database, cache, etc.)?

---

## Going Further

If you've completed all these exercises and still have time, consider exploring:

- **Error handling**: Create custom exception handlers for different types of errors
- **Logging**: Add structured logging to track requests and debug issues
- **Testing**: Write unit tests for your endpoints using pytest and FastAPI's TestClient
- **Background tasks**: Use FastAPI's background tasks for operations that don't need to complete before returning a response
- **Documentation**: Enhance your API's automatic documentation with better descriptions and examples

Remember, the goal is to learn and experiment. Don't hesitate to ask questions or try different approaches!
