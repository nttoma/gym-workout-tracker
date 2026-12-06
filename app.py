from flask import Flask, render_template, url_for, redirect, request
from db import get_db_connection

app = Flask(__name__)

@app.route('/')
def index():
  return redirect(url_for('dashboard'))


@app.route('/dashboard')
def dashboard():
  return render_template('dashboard.html')

@app.route('/history')
def history():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT w_workout_id, w_name, w_date,
               w_duration, w_notes
        FROM Workout
        WHERE w_user_id = %s
        ORDER BY w_date DESC
    """, (1,))

    workouts = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('history.html', workouts=workouts)


@app.route('/add_workout', methods=['GET', 'POST'])
def add_workout():
    user_id = 1  # Temporary until login is implemented

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        date = request.form['date']
        duration = request.form['duration'] or None
        notes = request.form['notes'] or None

        cur.execute("""
            INSERT INTO Workout (
                w_name, w_date, w_duration,
                w_notes, w_user_id
            )
            VALUES (%s, %s, %s, %s, %s)
        """, (name, date, duration, notes, user_id))

        conn.commit()
        cur.close()
        conn.close()

        return redirect(url_for('add_workout'))

    cur.execute("""
        SELECT w_workout_id, w_name, w_date
        FROM Workout
        WHERE w_user_id = %s
        ORDER BY w_date DESC
    """, (user_id,))

    workouts = cur.fetchall()

    cur.execute("""
        SELECT e_exercise_id, e_name
        FROM Exercise
        ORDER BY e_name
    """)

    exercises = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        'add_workout.html',
        workouts=workouts,
        exercises=exercises
    )


@app.route('/add_set', methods=['POST'])
def add_set():
    user_id = 1  # Temporary until login is implemented

    workout_id = request.form['workout_id']
    exercise_id = request.form['exercise_id']
    reps = request.form['reps']
    weight = request.form['weight']

    conn = get_db_connection()
    cur = conn.cursor()

    # Check that the workout belongs to the user
    cur.execute("""
        SELECT w_workout_id
        FROM Workout
        WHERE w_workout_id = %s
        AND w_user_id = %s
        FOR UPDATE
    """, (workout_id, user_id))

    if cur.fetchone() is None:
        cur.close()
        conn.close()
        return 'Workout not found', 404

    # Add the exercise to the workout if needed
    cur.execute("""
        INSERT INTO WorkoutExercise (
            we_order, we_workout_id, we_exercise_id
        )
        SELECT COALESCE(MAX(we_order), 0) + 1, %s, %s
        FROM WorkoutExercise
        WHERE we_workout_id = %s
        ON CONFLICT (we_workout_id, we_exercise_id)
        DO NOTHING
    """, (workout_id, exercise_id, workout_id))

    # Determine the next set number
    cur.execute("""
        SELECT COALESCE(MAX(sl_set_number), 0) + 1
        FROM SetLog
        WHERE sl_workout_id = %s
        AND sl_exercise_id = %s
    """, (workout_id, exercise_id))

    set_number = cur.fetchone()[0]

    # Insert the new set
    cur.execute("""
        INSERT INTO SetLog (
            sl_set_number, sl_reps, sl_weight,
            sl_workout_id, sl_exercise_id
        )
        VALUES (%s, %s, %s, %s, %s)
    """, (set_number, reps, weight,
          workout_id, exercise_id))

    conn.commit()
    cur.close()
    conn.close()

    return redirect(url_for('add_workout'))


if __name__ == '__main__':
  app.run()