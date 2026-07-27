from app import app
from models import *
from datetime import date

with app.app_context():
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    push_up = Exercise(
        name = "Push Up",
        category = "Strength",
        equipment_needed = False
    )

    squat = Exercise(
        name = "Squat",
        category = "Strength",
        equipment_needed = False
    )

    plank = Exercise(
        name = "Plank",
        category = "Core",
        equipment_needed = False
    )

    workout1 = Workout(
        date = date(2026,7,27),
        duration_minutes = 45,
        notes = "Upper body strength workout"
    )

    workout2 = Workout(
        date = date(2026,7,29),
        duration_minutes = 30,
        notes = "Lower body workout"
    )

    db.session.add_all([
        push_up, squat, plank, workout1, workout2
    ])

    db.session.commit()

    workout_exercise1 = WorkoutExercise(
        workout = workout1,
        exercise = push_up,
        sets = 3,
        reps = 12
    )
    workout_exercise2 = WorkoutExercise(
        workout=workout1,
        exercise = plank,
        sets = 3,
        duration_seconds = 60
    )
    workout_exercise3 = WorkoutExercise(
        workout = workout2,
        exercise = squat,
        sets = 4,
        reps = 10
    )
    workout_exercise4 = WorkoutExercise(
        workout = workout2,
        exercise = plank,
        sets = 2,
        duration_seconds = 45
    )

    db.session.add_all([
        workout_exercise1,
        workout_exercise2,
        workout_exercise3,
        workout_exercise4
    ])

    db.session.commit()
    print("Database seeded successfully!")
