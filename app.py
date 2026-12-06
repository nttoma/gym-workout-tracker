from flask import Flask, render_template, url_for, redirect, request, session
from db import get_db_connection
import os
import secrets
import bcrypt

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32)


# Home page
@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    return redirect(url_for('dashboard'))


# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['password']

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT u_user_id, u_name, u_password
            FROM Users
            WHERE u_email = %s
        """, (email,))

        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            try:
                if bcrypt.checkpw(
                    password.encode('utf-8'),
                    user[2].encode('utf-8')
                ):
                    session.clear()
                    session['user_id'] = user[0]
                    session['user_name'] = user[1]

                    return redirect(url_for('dashboard'))

            except ValueError:
                pass

        error = 'Invalid email or password.'

    return render_template('login.html', error=error)


# Logout
@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return redirect(url_for('login'))


# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
                SELECT u_creation_date
                FROM Users
                WHERE u_user_id = %s
            """, (user_id,))

    date = cur.fetchone()[0]

    # Retrieves exercise most often added to workouts
    cur.execute("""
                SELECT e.e_name
                FROM Workout w
                JOIN WorkoutExercise we ON we.we_workout_id = w.w_workout_id
                JOIN Exercise e ON e.e_exercise_id = we.we_exercise_id
                WHERE w.w_user_id = %s
                GROUP BY e.e_exercise_id
                ORDER BY COUNT(*) DESC
                LIMIT 1
            """, (user_id,))
    
    row = cur.fetchone()
    favorite = row[0] if row else None

    cur.execute("""
            SELECT w_date
            FROM Workout
            WHERE w_user_id = %s
            ORDER BY w_date DESC
        """, (user_id,))

    workouts = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('dashboard.html', date=date, workouts=workouts, 
                           favorite=favorite)


# Workout History
@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT w_workout_id, w_name, w_date,
               w_duration, w_notes
        FROM Workout
        WHERE w_user_id = %s
        ORDER BY w_date DESC
    """, (user_id,))

    workouts = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('history.html', workouts=workouts)


# Add Workout
@app.route('/add_workout', methods=['GET', 'POST'])
def add_workout():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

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


# Add Exercise Set
@app.route('/add_set', methods=['POST'])
def add_set():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    workout_id = request.form['workout_id']
    exercise_id = request.form['exercise_id']
    reps = request.form['reps']
    weight = request.form['weight']

    conn = get_db_connection()
    cur = conn.cursor()

    # Check that the workout belongs to the logged-in user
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
