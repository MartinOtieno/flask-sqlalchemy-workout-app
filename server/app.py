from flask import Flask, request, jsonify
from flask_migrate import Migrate

from models import *
from schemas import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)

# SCHEMAS

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)


# HOME

@app.route('/')
def home():

    return jsonify({
        "message": "Workout API running successfully"
    })

# WORKOUT ROUTES

@app.route('/workouts', methods=['GET'])
def get_workouts():

    workouts = Workout.query.all()

    return jsonify(
        workouts_schema.dump(workouts)
    ), 200


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return jsonify({
            "error": "Workout not found"
        }), 404

    data = workout_schema.dump(workout)

    data['exercises'] = []

    for item in workout.workout_exercises:

        data['exercises'].append({
            "exercise_name": item.exercise.name,
            "category": item.exercise.category,
            "reps": item.reps,
            "sets": item.sets,
            "duration_seconds": item.duration_seconds
        })

    return jsonify(data), 200


@app.route('/workouts', methods=['POST'])
def create_workout():

    try:

        data = workout_schema.load(
            request.get_json()
        )

        workout = Workout(
            date=data['date'],
            duration_minutes=data['duration_minutes'],
            notes=data.get('notes')
        )

        db.session.add(workout)
        db.session.commit()

        return jsonify(
            workout_schema.dump(workout)
        ), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return jsonify({
            "error": "Workout not found"
        }), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({
        "message": "Workout deleted successfully"
    }), 200


# ------------------------------------------------
# EXERCISE ROUTES
# ------------------------------------------------

@app.route('/exercises', methods=['GET'])
def get_exercises():

    exercises = Exercise.query.all()

    return jsonify(
        exercises_schema.dump(exercises)
    ), 200


@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({
            "error": "Exercise not found"
        }), 404

    data = exercise_schema.dump(exercise)

    data['workouts'] = []

    for item in exercise.workout_exercises:

        data['workouts'].append({
            "workout_id": item.workout.id,
            "date": item.workout.date.strftime('%Y-%m-%d'),
            "sets": item.sets,
            "reps": item.reps
        })

    return jsonify(data), 200


@app.route('/exercises', methods=['POST'])
def create_exercise():

    try:

        data = exercise_schema.load(
            request.get_json()
        )

        exercise = Exercise(
            name=data['name'],
            category=data['category'],
            equipment_needed=data['equipment_needed']
        )

        db.session.add(exercise)
        db.session.commit()

        return jsonify(
            exercise_schema.dump(exercise)
        ), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({
            "error": "Exercise not found"
        }), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({
        "message": "Exercise deleted successfully"
    }), 200

# ADD EXERCISE TO WORKOUT

@app.route(
    '/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises',
    methods=['POST']
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)

    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:

        return jsonify({
            "error": "Workout or Exercise not found"
        }), 404

    try:

        data = workout_exercise_schema.load(
            request.get_json()
        )

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=data.get('reps'),
            sets=data.get('sets'),
            duration_seconds=data.get('duration_seconds')
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify(
            workout_exercise_schema.dump(
                workout_exercise
            )
        ), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


if __name__ == '__main__':
    app.run(port=5555, debug=True)