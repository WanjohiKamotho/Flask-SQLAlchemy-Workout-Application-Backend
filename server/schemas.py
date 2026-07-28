from marshmallow import Schema, fields, post_load
from models import Exercise, Workout, WorkoutExercise

class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True)
    category = fields.String(required=True)
    equipment_needed = fields.Boolean(required=True)

    @post_load
    def make_exercise(self, data, **kwargs):
        return Exercise(**data)

class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Integer(required=True)
    notes = fields.String(allow_none=True)

    exercises = fields.Nested("ExerciseSchema", many=True, dump_only=True)

    @post_load
    def make_workout(self, data, **kwargs):
        return Workout(**data)

class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id = fields.Integer(required=True)
    exercise_id = fields.Integer(required=True)
    reps = fields.Integer(allow_none=True)
    sets = fields.Integer(allow_none=True)
    duration_seconds = fields.Integer(allow_none=True)

    @post_load
    def make_workout_exercise(self, data, **kwargs):
        return WorkoutExercise(**data)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
