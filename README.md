# Workout Application Backend

## Description

This is a Flask REST API for a Workout Tracking Application.
The application allows trainers to:

- Create workouts
- Create exercises
- Add exercises to workouts
- View workout details
- Delete workouts and exercises

The backend uses:

- Flask
- SQLAlchemy
- Marshmallow
- Flask-Migrate

---

## Installation

Clone repository:

```bash
git clone <your-github-link>
```

Enter project folder:

```bash
cd workout-app
```

Install dependencies:

```bash
pipenv install
pipenv shell
```

---

## Database Setup

Initialize migrations:

```bash
export FLASK_APP=app.py
flask db init
```

Create migration:

```bash
flask db migrate -m "initial migration"
```

Apply migration:

```bash
flask db upgrade
```

Seed database:

```bash
python seed.py
```

---

## Run Application

```bash
python app.py
```

Server runs on:

```txt
http://127.0.0.1:5555
```

---

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /workouts | Get all workouts |
| GET | /workouts/<id> | Get one workout |
| POST | /workouts | Create workout |
| DELETE | /workouts/<id> | Delete workout |

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /exercises | Get all exercises |
| GET | /exercises/<id> | Get one exercise |
| POST | /exercises | Create exercise |
| DELETE | /exercises/<id> | Delete exercise |

### Workout Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises | Add exercise to workout |

---

## Author

Martin Otieno