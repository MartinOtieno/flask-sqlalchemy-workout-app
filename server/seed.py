#!/usr/bin/env python3

from app import app
from models import *

from datetime import date

with app.app_context():

    print("Deleting old data...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Creating exercises...")

    pushups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    yoga = Exercise(
        name="Yoga",
        category="Flexibility",
        equipment_needed=False
    )

    db.session.add_all([
        pushups,
        running,
        yoga
    ])

    print("Creating workouts...")

    workout1 = Workout(
        date=date.today(),
        duration_minutes=45,
        notes="Morning workout"
    )

    workout2 = Workout(
        date=date.today(),
        duration_minutes=60,
        notes="Evening workout"
    )

    db.session.add_all([
        workout1,
        workout2
    ])

    db.session.commit()

    print("Creating workout exercises...")

    we1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=pushups.id,
        reps=15,
        sets=4,
        duration_seconds=120
    )

    we2 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=running.id,
        reps=0,
        sets=0,
        duration_seconds=1800
    )

    db.session.add_all([
        we1,
        we2
    ])

    db.session.commit()

    print("Seeding complete!")