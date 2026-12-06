from flask import Flask, render_template, url_for, redirect, request, session, abort, flash
from db import get_db_connection
from decimal import Decimal, InvalidOperation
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


# Workout Details
@app.route('/workout/<int:workout_id>')
def workout_details(workout_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # Workout header, only if it belongs to the logged-in user
        cur.execute("""
            SELECT w_workout_id, w_name, w_date, w_duration, w_notes
            FROM Workout
            WHERE w_workout_id = %s AND w_user_id = %s
        """, (workout_id, user_id))

        workout = cur.fetchone()

        if workout is None:
            abort(404)

        # Exercises in workout order, with their sets (if any)
        cur.execute("""
            SELECT we.we_order, e.e_exercise_id, e.e_name, g.g_name,
                   sl.sl_set_number, sl.sl_reps, sl.sl_weight
            FROM WorkoutExercise we
            JOIN Exercise e     ON e.e_exercise_id = we.we_exercise_id
            JOIN MuscleGroup g  ON g.g_group_id = e.e_group_id
            LEFT JOIN SetLog sl ON sl.sl_workout_id = we.we_workout_id
                               AND sl.sl_exercise_id = we.we_exercise_id
            WHERE we.we_workout_id = %s
            ORDER BY we.we_order, sl.sl_set_number
        """, (workout_id,))

        rows = cur.fetchall()
    finally:
        cur.close()
        conn.close()

    # Group rows into exercises, keeping we_order
    exercises = []
    for (_order, exercise_id, exercise_name, group_name,
         set_number, reps, weight) in rows:
        if not exercises or exercises[-1]['exercise_id'] != exercise_id:
            exercises.append({
                'exercise_id': exercise_id,
                'name': exercise_name,
                'muscle_group': group_name,
                'sets': [],
            })

        if set_number is not None:
            exercises[-1]['sets'].append({
                'set_number': set_number,
                'reps': reps,
                'weight': weight,
            })

    stats = {
        'exercise_count': len(exercises),
        'total_sets': sum(len(ex['sets']) for ex in exercises),
        'total_volume': sum(s['reps'] * s['weight']
                            for ex in exercises for s in ex['sets']),
    }

    edit_exercise = request.args.get('edit_exercise', type=int)
    edit_set = request.args.get('edit_set', type=int)

    return render_template(
        'workout_details.html',
        workout=workout,
        exercises=exercises,
        stats=stats,
        edit_exercise=edit_exercise,
        edit_set=edit_set
    )


PG_INT_MAX = 2147483647


def _positive_int(value):
    """Parse a form value as a positive int that fits a PostgreSQL INT, else None."""
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if 0 < number <= PG_INT_MAX else None


@app.route('/workout/<int:workout_id>/set/update', methods=['POST'])
def update_set(workout_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    details_url = url_for('workout_details', workout_id=workout_id)

    exercise_id = _positive_int(request.form.get('exercise_id'))
    set_number = _positive_int(request.form.get('set_number'))

    if exercise_id is None or set_number is None:
        flash('Invalid set.', 'error')
        return redirect(details_url)

    # Redirects jump back to this exercise's card instead of the page top
    anchor = f'ex-{exercise_id}'
    details_url = url_for('workout_details', workout_id=workout_id,
                          _anchor=anchor)

    # On bad reps/weight, reopen the same edit row so the user can retry
    edit_url = url_for('workout_details', workout_id=workout_id,
                       edit_exercise=exercise_id, edit_set=set_number,
                       _anchor=anchor)

    try:
        reps = int(request.form.get('reps', ''))
    except ValueError:
        reps = None

    if reps is None or not 0 <= reps <= 1000:
        flash('Reps must be a whole number from 0 to 1000.', 'error')
        return redirect(edit_url)

    try:
        weight = Decimal(request.form.get('weight', '').strip())
    except InvalidOperation:
        weight = None

    # is_finite() rejects NaN/Infinity; the range check runs before
    # rounding, so 9999.995 can't round up past the DECIMAL(6,2) limit
    if (weight is None or not weight.is_finite()
            or not Decimal('0') <= weight <= Decimal('9999.99')):
        flash('Weight must be a number from 0 to 9999.99.', 'error')
        return redirect(edit_url)

    weight = weight.quantize(Decimal('0.01'))

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # Ownership check and update in one statement
        cur.execute("""
            UPDATE SetLog s
            SET sl_reps = %s, sl_weight = %s
            FROM Workout w
            WHERE w.w_workout_id = s.sl_workout_id
              AND w.w_user_id = %s
              AND s.sl_workout_id = %s
              AND s.sl_exercise_id = %s
              AND s.sl_set_number = %s
        """, (reps, weight, user_id, workout_id, exercise_id, set_number))

        if cur.rowcount == 0:
            conn.rollback()
            abort(404)

        conn.commit()
    finally:
        cur.close()
        conn.close()

    flash('Set updated.', 'success')
    return redirect(details_url)


@app.route('/workout/<int:workout_id>/set/delete', methods=['POST'])
def delete_set(workout_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    details_url = url_for('workout_details', workout_id=workout_id)

    exercise_id = _positive_int(request.form.get('exercise_id'))
    set_number = _positive_int(request.form.get('set_number'))

    if exercise_id is None or set_number is None:
        flash('Invalid set.', 'error')
        return redirect(details_url)

    # Jump back to this exercise's card instead of the page top
    details_url = url_for('workout_details', workout_id=workout_id,
                          _anchor=f'ex-{exercise_id}')

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        # Ownership check and delete in one statement. Remaining sets keep
        # their set numbers; the page shows loop.index as the visible number.
        cur.execute("""
            DELETE FROM SetLog s
            USING Workout w
            WHERE w.w_workout_id = s.sl_workout_id
              AND w.w_user_id = %s
              AND s.sl_workout_id = %s
              AND s.sl_exercise_id = %s
              AND s.sl_set_number = %s
        """, (user_id, workout_id, exercise_id, set_number))

        if cur.rowcount == 0:
            conn.rollback()
            abort(404)

        conn.commit()
    finally:
        cur.close()
        conn.close()

    flash('Set deleted.', 'success')
    return redirect(details_url)


if __name__ == '__main__':
    app.run()
