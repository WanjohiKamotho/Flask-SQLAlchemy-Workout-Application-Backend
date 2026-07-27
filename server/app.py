from flask import Flask, make_response, request
from flask_migrate import Migrate

from models import *

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)


@app.get("/workouts")
def get_workouts():
    return make_response({"message": "GET all workouts endpoints"}, 200)

@app.get("/workouts/<int:id>")
def get_workout(id):
    return make_response({"message": f"GET workout {id} endpoint"}, 200)

@app.post("/workouts")
def create_workout():
    return make_response({"message": "POST workout endpoints"}, 201)

@app.delete("/workouts/<int:id>")
def delete_workout(id):
    return make_response({"message": f"DELETE workout {id} endpoint"}, 200)



@app.get("/exercises")
def get_exercises():
    return make_response({"message": "GET all exercises endpoints"}, 200)

@app.get("/exercises/<int:id>")
def get_exercise(id):
    return make_response({"message":f"GET exercise {id} endpoint"}, 200)

@app.post("/exercises")
def create_exercise():
    return make_response({"message":"POST exercise endpoints"}, 201)

@app.delete("/exercises/<int:id>")
def delete_exercise(id):
    return make_response({"message": f"DELETE exercise {id} endpoint"}, 200)

@app.post("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises")
def add_exercise_to_workout(workout_id, exercise_id):
    return make_response({"message":f"Add exercise {exercise_id} to workout {workout_id}"}, 201)






if __name__ == '__main__':
    app.run(port=5555, debug=True)