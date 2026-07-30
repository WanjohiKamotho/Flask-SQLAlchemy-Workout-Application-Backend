from flask import Flask, make_response, request
from flask_migrate import Migrate
import os

from models import *
from schemas import *

app = Flask(__name__)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)


@app.get("/workouts")
def get_workouts():
    workouts = Workout.query.all()
    return make_response(workouts_schema.dump(workouts), 200)

@app.get("/workouts/<int:id>")
def get_workout(id):
    workout = Workout.query.get(id)

    if workout is None:
        return make_response({"error": "workout not found"}, 404)
    
    return make_response(workout_schema.dump(workout), 200)

@app.post("/workouts")
def create_workout():
    data = request.get_json()
    new_workout = workout_schema.load(data)
    db.session.add(new_workout)
    db.session.commit()

    return make_response(workout_schema.dump(new_workout), 201)


@app.delete("/workouts/<int:id>")
def delete_workout(id):
    workout = Workout.query.get(id)
    
    if workout is None:
        return make_response({"error": "Workout not found"}, 404)
    db.session.delete(workout)
    db.session.commit()

    return make_response({"message": "Workout deleted successfully"}, 200)
        

@app.get("/exercises")
def get_exercises():
    exercises = Exercise.query.all()
    return make_response(exercises_schema.dump(exercises), 200)


@app.get("/exercises/<int:id>")
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if exercise is None:
        return make_response({"error": "Exercise not found"}, 404)
    return make_response(exercise_schema.dump(exercise), 200)


@app.post("/exercises")
def create_exercise():
    data = request.get_json()
    new_exercise = exercise_schema.load(data)

    db.session.add(new_exercise)
    db.session.commit()

    return make_response(exercise_schema.dump(new_exercise), 201)

    
@app.delete("/exercises/<int:id>")
def delete_exercise(id):
   exercise = Exercise.query.get(id)

   if exercise is None:
       return make_response({"error": "Exercise not found"}, 404)
   db.session.delete(exercise)
   db.session.commit()

   return make_response({"message": "Exercise deleted successfully!"}, 200)


@app.post("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises")
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if workout is None:
        return make_response({"error": "Workout not found"}, 404)

    if exercise is None:
        return make_response({"error": "Exercise not found"}, 404)

    data = request.get_json()

    workout_exercise = WorkoutExercise(
        workout=workout,
        exercise=exercise,
        sets=data.get("sets"),
        reps=data.get("reps"),
        duration_seconds=data.get("duration_seconds")
    )

    db.session.add(workout_exercise)
    db.session.commit()

    return make_response(workout_exercise_schema.dump(workout_exercise), 201)
        
    






if __name__ == '__main__':
    app.run(port=5555, debug=True)