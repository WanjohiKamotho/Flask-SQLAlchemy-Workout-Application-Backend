# Flask SQLAlchemy Workout Application Backend

A RESTful API built with Flask for managing workouts, exercises, and the exercises assigned to each workout.

The application uses SQLAlchemy for database management, Marshmallow for serialization and validation, Flask-Migrate for database migrations, and SQLite for data storage.

## Technologies

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite
* Pipenv

## Project Structure

```text
Flask-SQLAlchemy-Workout-Application-Backend/
│
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   └── seed.py
│
├── migrations/
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/WanjohiKamotho/Flask-SQLAlchemy-Workout-Application-Backend
cd Flask-SQLAlchemy-Workout-Application-Backend
```

### 2. Install Pipenv

Install Pipenv if it is not already installed:

```bash
pip install pipenv
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

## Database Setup

Apply the existing database migrations:

```bash
pipenv run flask --app server/app.py db upgrade
```

Seed the database with sample data:

```bash
pipenv run python server/seed.py
```

A successful seed should display:

```text
Database seeded successfully!
```

## Running the Application

Start the Flask development server:

```bash
pipenv run python server/app.py
```

The API will be available at:

```text
http://127.0.0.1:5555
```

---

# API Reference

## Workouts

The `/workouts` endpoints are used to manage workout sessions.

### Get all workouts

**GET**

```text
/workouts
```

Returns a list of all workouts.

### Get a single workout

**GET**

```text
/workouts/<id>
```

Returns one workout using its ID.

### Create a workout

**POST**

```text
/workouts
```

Creates a new workout.

Expected request body:

```json
{
  "date": "2026-07-30",
  "duration_minutes": 60,
  "notes": "Full body workout"
}
```

### Delete a workout

**DELETE**

```text
/workouts/<id>
```

Deletes the workout with the specified ID.

---

## Exercises

The `/exercises` endpoints manage reusable exercises.

### Get all exercises

**GET**

```text
/exercises
```

Returns all exercises.

### Get a single exercise

**GET**

```text
/exercises/<id>
```

Returns one exercise using its ID.

### Create an exercise

**POST**

```text
/exercises
```

Creates a new exercise.

Expected request body:

```json
{
  "name": "Bench-press",
  "category": "Strength",
  "equipment_needed": true
}
```

### Delete an exercise

**DELETE**

```text
/exercises/<id>
```

Deletes the exercise with the specified ID.

---

## Workout Exercises

Workout exercises connect an exercise to a workout while storing information specific to that workout, such as sets, reps, and duration.

### Add an exercise to a workout

**POST**

```text
/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises
```

Adds an existing exercise to a workout.

Expected request body:

```json
{
  "sets": 3,
  "reps": 12
}
```

---

# Testing the API with cURL

Make sure the Flask server is running before making requests.

## Workouts

### Get all workouts

```bash
curl http://127.0.0.1:5555/workouts
```

### Get one workout

```bash
curl http://127.0.0.1:5555/workouts/1
```

### Create a workout

```bash
curl -X POST http://127.0.0.1:5555/workouts \
-H "Content-Type: application/json" \
-d '{
  "date": "2026-07-30",
  "duration_minutes": 60,
  "notes": "Full body workout"
}'
```

### Delete a workout

```bash
curl -X DELETE http://127.0.0.1:5555/workouts/1
```

## Exercises

### Get all exercises

```bash
curl http://127.0.0.1:5555/exercises
```

### Get one exercise

```bash
curl http://127.0.0.1:5555/exercises/1
```

### Create an exercise

```bash
curl -X POST http://127.0.0.1:5555/exercises \
-H "Content-Type: application/json" \
-d '{
  "name": "Bench-press",
  "category": "Strength",
  "equipment_needed": true
}'
```

### Delete an exercise

```bash
curl -X DELETE http://127.0.0.1:5555/exercises/1
```

## Workout Exercises

### Add an exercise to a workout

```bash
curl -X POST http://127.0.0.1:5555/workouts/1/exercises/1/workout_exercises \
-H "Content-Type: application/json" \
-d '{
  "sets": 3,
  "reps": 12
}'
```

---

# Database Models

The application uses three SQLAlchemy models.

### Exercise

Stores reusable exercises such as squats, lunges, and push-ups.

### Workout

Represents an individual workout session, including its date, duration, and notes.

### WorkoutExercise

Acts as the association model between workouts and exercises.

It stores additional information about how an exercise was performed during a workout:

* Sets
* Reps
* Duration in seconds

This creates a many-to-many relationship between `Workout` and `Exercise`.

A workout can contain multiple exercises, and the same exercise can be included in multiple workouts.

---

# Validation

The API validates incoming data to help maintain consistent records.

### Exercise validation

* Exercise names must contain at least 2 characters.
* Exercise categories must contain at least 3 characters.

### Workout validation

* Workout duration must be greater than 0.

### Workout exercise validation

* Sets cannot be negative.
* Reps cannot be negative.
* Duration cannot be negative.

Invalid data is rejected by the API rather than being stored in the database.

---

# Serialization and Deserialization

Marshmallow is used to convert data between Python/SQLAlchemy objects and JSON-compatible data.

### Serialization

`dump()` converts SQLAlchemy model objects into JSON-compatible Python data that can be returned to the client.

```python
schema.dump(workout)
```

### Deserialization

`load()` converts incoming JSON data into Python data that can be used to create or update model objects.

```python
schema.load(request.get_json())
```

### `@post_load`

The `@post_load` decorator can be used to create SQLAlchemy model instances after Marshmallow has deserialized the incoming data.

This allows request data to move cleanly from:

```text
JSON → Python data → SQLAlchemy model → Database
```

and response data to move in the opposite direction:

```text
Database → SQLAlchemy model → Serialized data → JSON response
```

---

# API Workflow

A typical request follows this flow:

```text
Client
  ↓
Flask Route
  ↓
Request JSON
  ↓
Marshmallow
  ↓
SQLAlchemy Model
  ↓
SQLite Database
```

When returning data:

```text
SQLite Database
  ↓
SQLAlchemy Model
  ↓
Marshmallow
  ↓
JSON Response
  ↓
Client
```

---

# Author

**Wanjohi Kamotho**
