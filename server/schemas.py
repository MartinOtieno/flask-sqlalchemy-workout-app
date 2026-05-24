from marshmallow import Schema, fields, validate, validates, ValidationError


# ---------------------------
# Exercise Schema
# ---------------------------

class ExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=3)
    )

    category = fields.Str(required=True)

    equipment_needed = fields.Bool(required=True)

    # SCHEMA VALIDATIONS

    @validates('category')
    def validate_category(self, value):

        allowed = [
            'Strength',
            'Cardio',
            'Flexibility',
            'Mobility'
        ]

        if value not in allowed:
            raise ValidationError(
                f'Category must be one of {allowed}'
            )


# ---------------------------
# Workout Schema
# ---------------------------

class WorkoutSchema(Schema):

    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    notes = fields.Str()


# ---------------------------
# WorkoutExercise Schema
# ---------------------------

class WorkoutExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    workout_id = fields.Int(required=True)

    exercise_id = fields.Int(required=True)

    reps = fields.Int(
        validate=validate.Range(min=0)
    )

    sets = fields.Int(
        validate=validate.Range(min=0)
    )

    duration_seconds = fields.Int(
        validate=validate.Range(min=0)
    )