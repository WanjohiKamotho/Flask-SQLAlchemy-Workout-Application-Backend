# Flask SQLAlchemy Workout Application Backend

## Overview

The Flask SQLAlchemy Workout Application Backend is a RESTful API that allows users to manage workouts, exercises, and the relationship between them. It provides endpoints for creating, retrieving, and deleting workouts and exercises, as well as assigning exercises to specific workouts.

The application is built using **Flask**, **Flask-SQLAlchemy**, **Flask-Migrate**, **Marshmallow**, and **SQLite**.

---

## Features

* Create, retrieve, and delete workouts.
* Create, retrieve, and delete exercises.
* Assign exercises to workouts.
* Input validation using SQLAlchemy validators.
* Database migrations with Flask-Migrate.
* Database serialization and deserialization using Marshmallow.
* Seed the database with sample workout and exercise data.

---

## Technologies Used

* Python 3
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite

---

## Project Structure

```text
.
├── migrations/
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   └── instance/
├── Pipfile
├── Pipfile.lock
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Flask-SQLAlchemy-Workout-Application-Backend
```

### 2. Install dependencies

```bash
pipenv install
```

### 3. Activate the virtual environment

```bash
pipenv shell
```

---

## Database Setup

Initialize the database:

```bash
export FLASK_APP=server/app.py
```

```bash
flask db upgrade
```

Seed the database:

```bash
python server/seed.py
```

---


## Future Improvements

* Add update (PATCH) endpoints.
* Improve validation and error handling.
* Add authentication and user management.


---

## Author

Developed as part of a Flask SQLAlchemy backend project.
