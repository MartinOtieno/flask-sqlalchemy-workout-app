from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
from datetime import date

db = SQLAlchemy()

# Exercise Model

class Exercise(db.Model):

    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String, nullable=False, unique=True)

    category = db.Column(db.String, nullable=False)

    equipment_needed = db.Column(db.Boolean, default=False)

    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='exercise',
        cascade='all, delete-orphan'
    )

    workouts = db.relationship(
        'Workout',
        secondary='workout_exercises',
        back_populates='exercises',
        overlaps="workout_exercises,workout"
    )

    # MODEL VALIDATIONS

    @validates('name')
    def validate_name(self, key, value):

        if not value or len(value) < 3:
            raise ValueError('Exercise name must be at least 3 characters long.')

        return value

    @validates('category')
    def validate_category(self, key, value):

        allowed = [
            'Strength',
            'Cardio',
            'Flexibility',
            'Mobility'
        ]

        if value not in allowed:
            raise ValueError(
                f'Category must be one of {allowed}'
            )

        return value

    def to_dict(self):

        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "equipment_needed": self.equipment_needed
        }

# Workout Model

class Workout(db.Model):

    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)

    date = db.Column(db.Date, nullable=False)

    duration_minutes = db.Column(db.Integer, nullable=False)

    notes = db.Column(db.Text)

    # TABLE CONSTRAINTS
    __table_args__ = (
        CheckConstraint(
            'duration_minutes > 0',
            name='check_duration_positive'
        ),
    )

    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='workout',
        cascade='all, delete-orphan'
    )

    exercises = db.relationship(
        'Exercise',
        secondary='workout_exercises',
        back_populates='workouts',
        overlaps="workout_exercises,exercise"
    )

    # MODEL VALIDATIONS

    @validates('duration_minutes')
    def validate_duration(self, key, value):

        if value <= 0:
            raise ValueError(
                'Workout duration must be greater than 0.'
            )

        return value

    @validates('date')
    def validate_date(self, key, value):

        if value > date.today():
            raise ValueError(
                'Workout date cannot be in the future.'
            )

        return value

    def to_dict(self):

        return {
            "id": self.id,
            "date": self.date.strftime('%Y-%m-%d'),
            "duration_minutes": self.duration_minutes,
            "notes": self.notes
        }


# WorkoutExercise Model

class WorkoutExercise(db.Model):

    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey('workouts.id'),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey('exercises.id'),
        nullable=False
    )

    reps = db.Column(db.Integer)

    sets = db.Column(db.Integer)

    duration_seconds = db.Column(db.Integer)

    # TABLE CONSTRAINTS

    __table_args__ = (
        CheckConstraint('reps >= 0', name='check_reps_positive'),
        CheckConstraint('sets >= 0', name='check_sets_positive'),
        CheckConstraint(
            'duration_seconds >= 0',
            name='check_duration_seconds_positive'
        ),
    )

    workout = db.relationship(
        'Workout',
        back_populates='workout_exercises'
    )

    exercise = db.relationship(
        'Exercise',
        back_populates='workout_exercises'
    )

    # MODEL VALIDATIONS

    @validates('sets')
    def validate_sets(self, key, value):

        if value is not None and value < 0:
            raise ValueError('Sets cannot be negative.')

        return value

    @validates('reps')
    def validate_reps(self, key, value):

        if value is not None and value < 0:
            raise ValueError('Reps cannot be negative.')

        return value

    def to_dict(self):

        return {
            "id": self.id,
            "workout_id": self.workout_id,
            "exercise_id": self.exercise_id,
            "reps": self.reps,
            "sets": self.sets,
            "duration_seconds": self.duration_seconds
        }