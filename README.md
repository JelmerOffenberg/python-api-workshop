# Introduction: What We're Building Today

Welcome to the FastAPI workshop! Today, we’ll focus on building an API. The goal is to give you hands-on experience with FastAPI, a modern framework that enables us to quickly build data-centric APIs that can handle and validate structured data, store results, and provide endpoints for querying. By the end of this workshop, you’ll have a solid foundation in building APIs. You’ll be able to create APIs that support all kinds of use cases in your company, such as: sharing data, serving machine learning models and more.

This workshop can be challenging if you're not familiar with Python, but don't worry! We'll guide you through the process step-by-step. If you have any questions, feel free to ask. We're here to help you learn and grow. Struggling is part of the learning process, so don't be afraid to make mistakes.

## Workshop Outline
The workshop is structured around a series of exercises that will guide you through the process of building an API in Python using FastAPI. We’ll start with the basics and gradually introduce more advanced concepts. Here’s a brief overview of what we’ll cover:

1. **Setting up a basic API** with a “Hello World” API to get a feel for the environment.
2. **Submit and retrieve data** to handle uploading data entries and querying them.
3. **Validate input data** using Pydantic to ensure data quality and consistency.
4. **Further data validation** extending your Pydantic models by adding constraints and validators.
5. **Connecting to a Database** using SQLite and SQLModel (an ORM built on SQLAlchemy) to manage datasets and processed data.
6. **Speed up your API with a cache** to avoid unnecessary database queries and improve performance.
7. **Advanced exercises (optional)** in [ADVANCED.md](ADVANCED.md): serve a real ML model, add API key authentication, and containerize your API with Docker.

---

## Using Google Cloud VMs
For this workshop, each of you will work on a dedicated Google Cloud environment. This setup ensures that you won't have problems setting up the work environment, that way you can focus on learning instead of spending time on setup.

---

## Working with your AI tutor
You're welcome to use an AI assistant during the workshop, but as a **tutor** rather than a code generator. It will give you hints, ask questions, and quiz you, but it won't write the exercise solutions for you. You learn far more by building it yourself.

**Using ChatGPT (or another chat AI):** open [`TUTOR_PROMPT.md`](TUTOR_PROMPT.md), copy the primer, and paste it as your first message in a new chat. Start a new chat with the primer at the start of every session.

**Using GitHub Copilot in VS Code:** nothing to do. Copilot loads the tutor instructions from [`AGENTS.md`](AGENTS.md) automatically. [`GEMINI.md`](GEMINI.md) does the same for Gemini Code Assist.

Things you can type in the chat:

| Command | What it does |
|---------|--------------|
| `hint` | Get a slightly bigger hint, after you've tried the previous one. |
| `quiz me [topic]` | Test your understanding of a topic or the current exercise. |
| `explain <concept>` | Get a short explanation of a concept. |
| `review my code` | Get feedback in the form of questions. |
| `I'm stuck` | Work through the problem together. |

The AI will also quiz you after you finish a step, and it may offer a quick quiz when a concept seems unclear. For setup problems (`uv`, `make`, ports, web preview) it will simply help you fix them.

**Tip:** ask good questions. Say what you're trying to do, what you tried, what you expected, and the exact error you got. When using ChatGPT, paste your code and the full error, because it can't see your files.

---

## FastAPI Documentation
You can find FastAPI’s official documentation here: [FastAPI Documentation](https://fastapi.tiangolo.com/). The documentation is well-organized, and many of the topics we’ll cover today, such as building endpoints, using Pydantic for validation are covered in detail. This will be a helpful reference as you complete each exercise.

---
## Exercises: Building a Data Analytics API
By the end of this training, you'll have created your own basic API using FastAPI, implemented endpoints to create and read data, validated inputs, and connected it to a SQLite database. We’ll work step-by-step, so follow along at your own pace!

---

### Exercise 1 (30 min): Setting up a basic API
**Objective:** Set up your first FastAPI app and get it running. Familiarise yourself with the concepts.
   
### Step-by-Step Instructions:

1. **Environment Setup**
   - Log on to: https://console.cloud.google.com/
   - Click on "activate cloud shell" <br> ![cloud-shell](img/cloud-shell.png)<br>
   - Click on "open editor" <br> ![open-editor](img/open-editor.png)<br>
   - Open a new terminal (go to view > terminal > new terminal) and enter: `git clone https://github.com/JelmerOffenberg/python-api-workshop`. This will clone the repository in your working directory. You should see a folder appear on the left.
   - Go to file > open folder and search for the folder in your home directory that's called `python-api-workshop`.
   - Go to your terminal and type `make install` this will set up the environment for you using UV (a modern Python package manager).
   - If everything runs without any errors you can proceed. Otherwise, ask for help.
   - Open the `main.py` file in your editor, which will serve as the entry point for your API. Here you will put most of your code for today!

2. **Creating a traditional "Hello world" Endpoint**
    - In `main.py`, create a basic FastAPI app and define an endpoint at `/` that returns a JSON response with the message `"Hello world!"`. Remember, endpoints are just Python functions with a decorator in FastAPI, you can check the FastAPI documentation for examples on how to do this.
    - Create a second endpoint at `/info` that provides some information about the API. Think of a logical way to present this information. How is information often sent over the internet? What standard data format is common to use?

3. **Run the API Server with Uvicorn and Explore the Documentation**
    - Start the server by typing `make run` in the terminal and use the preview button in the Google cloud. If you work on your local machine, you can access the API at `http://localhost:8080`. See the image below for the web preview: 
    - ![web-preview](img/expose-api.png)
    - If you got your API running, then you can go back and forth to change things and see the effect.
    - If you want to try out your endpoints in the web browser, you can go to the `/docs` endpoint. It serves an interactive documentation page for developers.
    - **Task:** Familiarize yourself with the automatic documentation. Try out some queries.

---

### Exercise 2: Submit and retrieve data
**Objective:** Develop endpoints to handle data submission and retrieval using in-memory storage.

If you have no inspiration for what kind of data to submit, take store inventory as an example. Products have a name, price, weight etc.

### Step-by-Step Instructions:

1. **Create a POST `/data` endpoint where you can submit your data to.**
    - Decide on what your data will look like. Write this down in plain English so that you can use this as a reference for yourself. What data type would you like the user to use?
    - What type of endpoint should this be? (GET, POST, PUT, DELETE)
    - How will you store the data in your application once it's submitted?
    - Create the endpoint that accepts your input and returns a message with data that was received.

2. **Create a GET `/data` endpoint that retrieves all data that was submitted.**
    - What type of endpoint should this be? (GET, POST, PUT, DELETE)
    - Create the endpoint that allows the user to retrieve data using your API.
    - Test this endpoint by calling it and observe what happens. Do you need to make any changes? Is it working fine?
    - What changes would you have to make to filter and return only a single record (if it exists)?

---

### Exercise 3: Use Pydantic for data validation
In the previous exercise, you structured input data manually. Now, we'll formalize this using Pydantic models. Pydantic is a data validation library that is used in FastAPI to validate data that is submitted to the API.

**Objective**: Define the data model for your endpoint in Pydantic and ensure the API only accepts valid data.

### Step-by-Step Instructions:

1. **Define a Pydantic model for your data**
    - Create a Pydantic model that represents the data. Create an elaborate data model, the fields that should at least be included are:
        - identifier (integer)
        - timestamp: (datetime)
        - location (string)
        - value (float)
        - description (string)
2. **Use the Pydantic Models in your API**
    - Update the `/data` endpoint to use the Pydantic model for validation.
    - What has now changed in your test portal (the `/docs` endpoint)?
    - Test the API by submitting data that is not valid and observe what happens.
    - Depending on how you store your data, you might have to make the appropriate changes after you've introduced Pydantic to ensure that your code still works.
    - Test the API by submitting data and observe what is returned. Does it match the schema that you've defined?
3. **Define return schemas for your API**
    - Define a return schema for your API that defines what the API should return when data is submitted or retrieved.
    - Update the `/data` endpoint to return the data in the format that you've defined in the return schema.
    - Test the API by submitting data and observe what is returned. Does it match the schema that you've defined?
    - What are the benefits of using Pydantic for data validation in your API?
    - What are the potential drawbacks of using Pydantic for data validation in your API?

---

### Exercise 4: Extending your Pydantic models by adding constraints and validators
**Objective:** Ensure data quality and integrity by adding constraints and validators to your Pydantic models.

### Step-by-Step Instructions:

1. **Add Constraints to Pydantic Models**
    - Add constraints to your Pydantic model fields to enforce data integrity. For example, ensure that `identifier` is a positive number, and `description` is not empty. For this you can use Pydantic's `Field` with constraints (such as `gt` or `min_length`). Use the documentation as reference, we'll discuss this exercise together.
    - Test the API by submitting data that violates these constraints and observe how the API handles the validation errors.
        - What happens when you submit data that violates the constraints?
        - What status code is returned?
        - Is this behavior desirable for your API?
2. **Add Validators to Pydantic Models**
    - Constraints can't express every rule. For custom checks, Pydantic offers `field_validator`, which introduces some new concepts.
    - Add a validator that checks if the `location` field is a valid location (e.g., a known city or country). You can use a simple list of valid locations for this exercise.
    - Test the API by submitting data with invalid locations and observe how the API handles the validation errors.
        - What happens when you submit data with an invalid location?
        - Is the error message informative and user-friendly?
3. **Add some more validators of your liking to the other fields**

---

> **Checkpoint:** If you've reached here within 2.5 hours, you're making excellent progress. Consider exploring advanced exercises in `ADVANCED.md` after completing the core material.

---

### Exercise 5: Connecting to a database with SQLite and SQLModel
**Note**: this exercise is a bit more complicated, but we'll go through it step by step. In this exercise, we will introduce a few new concepts. We'll connect our API to a database using SQLModel (a Python library). This might sound complex, but it's actually quite simple. SQLite is a simple database that is often used for small applications and prototyping. SQLModel is a library that makes it easy to interact with databases in Python.

A SQLite database is generally just a file, this makes it super easy to work with. You can just create a file and start using it as a database. SQLModel will take care of the rest.
**Objective:** Set up a SQLite database to store data, making the data persistent and enabling more complex querying and analysis.

#### Step-by-Step Instructions:

1. **Configure SQLite with SQLModel**
    - To start using a SQLite database, you can use SQLModel, use the documentation to create a SQLite database connection in a new file called `database.py`.
    - Try to run your file and see if the database file is created in your directory. You can check this by running `ls` in your terminal or check the file tree.
    - What are the benefits of using an ORM like SQLModel for database interactions?
    - What are the potential drawbacks of using an ORM like SQLModel for database interactions?

2. **Create a SQLModel Model for your Data**
    - Just as with FastAPI and Pydantic, you can use SQLModel to define data models. Create a SQLModel model in the `database.py` file for your data that *replaces* the Pydantic model you've defined earlier. The data model is the object that is stored in the database.
    - SQLModel is created in such a way that it functions as a Pydantic model, so you can use the same model for both your API and your database! This is a very powerful concept since it allows you to use the same model for both your API and your database.
    - Make `identifier` the primary key and let the database generate it, instead of having the client send it. Why shouldn't the client choose the identifier? What could go wrong if two clients send the same one?
    - Test the model by creating an instance of it and printing it. Does it work as expected?

> **Common SQLModel issues to check:**
> - Tables must be created using `create_all()` before inserting data
> - Database sessions need proper lifecycle management (use context managers or explicit close)
> - Review the SQLModel documentation for engine and session patterns

3. **Save Submitted Data to the Database**
    - Update the `/data` POST endpoint to store each data entry in the SQLite database.
    - Make sure to create a database connection that your endpoint can use. There are plenty of examples in the SQLModel documentation.
    - Return the newly saved data entry with a unique identifier.

4. **Query Data from the Database**
    - Update the `/data` endpoint to retrieve data from the SQLite database instead of an in-memory list.
    - Add sorting, filtering, and pagination to the `/data` endpoint so users can retrieve data by `location`, `timestamp`, and sorted by `value`.

5. **Create a Prediction Endpoint**
    - Create a `/predict` POST endpoint that accepts a data record and returns a prediction based on simple rules.
    - For example, return `{"risk_level": "high"}` if the value is greater than 100 and the location is in ["New York", "London"], otherwise return `{"risk_level": "low"}`.
    - This demonstrates how machine learning models are typically served via API endpoints. In a real application, the simple threshold logic would be replaced by actual trained model inference (like scikit-learn models).
    - Test your prediction endpoint with different data records to verify the logic works correctly.

6. **Optimize Querying with Indexes**
    - Add an index to a column you filter on, such as `location` or `timestamp`, for faster querying.
    - Why don't you need to add an index to `identifier`? (Hint: look up what databases do with primary keys.)
    - Test the querying speed before and after indexing with larger data samples, if possible.

---

### Exercise 6: Implement a cache system to avoid unnecessary database queries
**Objective:** Improve API performance by implementing a simple in-memory caching system using Python's built-in data structures. The cache will store frequently accessed data, reducing the need for repetitive database queries.

#### Step-by-Step Instructions:

1. **Add an In-Memory Cache**
    - Create a global dictionary in your project to act as the cache. This cache will store query results temporarily for faster subsequent retrieval.
    - Think about the cache key: your `/data` endpoint supports filtering, sorting and pagination. What happens if two requests with different filters share the same cache entry?

2. **Modify the `/data` Endpoint**
    - Before querying the database, check if the requested data exists in the cache.
    - If the data is found in the cache, return it immediately.
    - If the data is not in the cache, query the database, store the result in the cache, and then return it to the user.

3. **Keep the Cache Up to Date**
    - Submit new data with `POST /data`, then request `GET /data` again. Do you see the new record? Why (not)?
    - Update your POST endpoint so that the cache no longer returns outdated results after new data is submitted.

4. **Test the Cache**
    - Test your implementation by:
        - Making repeated requests for the same data and observing the response times.
        - You can add logging or print statements to your code to verify when data is retrieved from the cache versus the database.

5. **Additional Task: Reflection**
    - Why do you think caching improves performance? Is this always useful? When might caching be less effective?
    - What challenges might arise when using a cache, and how can they be addressed?

---

## Advanced Exercises

Congratulations on completing the core exercises! If you've finished early and want to explore more advanced topics, please refer to the [ADVANCED.md](ADVANCED.md) file for additional challenges.

The advanced exercises cover topics such as integrating real machine learning models, implementing authentication, and containerizing your API. These exercises are designed to extend your skills and introduce practical patterns used in production APIs.
