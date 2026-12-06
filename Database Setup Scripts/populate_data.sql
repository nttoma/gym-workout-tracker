-- populate_data.sql : sample data for the Gym Workout Tracker
-- CSE 412 Group 14 - Phase 2, Part 2
-- Run order if changes are made and repopulation is needed:
--   1. drop_tables.sql
--   2. workout_schema.sql
--   3. populate_data.sql
--   4. setlog.csv

-- The ID columns are left out of every INSERT because PostgreSQL
-- generates them (1, 2, 3, ...). That is why the tables must be freshly
-- created first.
-- Weights are in pounds (lb). Bodyweight exercises are stored as 0 lb.


-- 1. Users (IDs 1-4)
--    Passwords are stored as bcrypt hashes, as it was mentioned in part 1m safety first
INSERT INTO Users (u_name, u_email, u_password, u_creation_date) VALUES
    ('John Smith', 'john.smith@gmail.com', '$2a$12$aXUxu0cWT0NnQ9uZ2C2.HODXLGEtfqpSf4Rni/lUE7POSQzU68B5.', '2026-08-25'),
    ('Jordan Air', 'jordan.air@gmail.com', '$2a$12$iFdP8uvVrJ2RLmLwMPC3g.kUcDDf7z6zUqENfXMKOYIAkjZiltW5e', '2026-09-02'),
    ('Sam Witwicky', 'sam.witwicky@yahoo.com', '$2a$12$MGI2S0FN9MaUsrahQ797ZObOLycGzysFaQPKkQBopHRJQksSLq8BO', '2026-09-10'),
    ('Taylor Swift', 'tswift@asu.edu', '$2a$12$6TTakOVWNhFaLVzQC4HrPuqV7Jr1izmQ7Da/SHfUMVqPg.NCuvPUu', '2026-10-05');

-- 2. Muscle groups (IDs 1-6)
INSERT INTO MuscleGroup (g_name) VALUES
    ('Chest'),
    ('Back'),
    ('Legs'),
    ('Shoulders'),
    ('Arms'),
    ('Core');

-- 3. Exercise library (IDs 1-18)
--    e_group_id: 1=Chest, 2=Back, 3=Legs, 4=Shoulders, 5=Arms, 6=Core
INSERT INTO Exercise (e_name, e_description, e_group_id) VALUES
    ('Bench Press', 'Barbell press lying flat on a bench.', 1),
    ('Incline Dumbbell Press', 'Dumbbell press on a bench set to about 30 degrees.', 1),
    ('Chest Fly', 'Dumbbell or cable fly with slightly bent elbows.', 1),
    ('Deadlift', 'Barbell lifted from the floor to standing.', 2),
    ('Lat Pulldown', 'Cable bar pulled down to the upper chest.', 2),
    ('Barbell Row', 'Bent-over row pulling the bar to the stomach.', 2),
    ('Pull-Up', 'Bodyweight pull from a dead hang until the chin clears the bar.', 2),
    ('Squat', 'Barbell back squat to parallel or below.', 3),
    ('Leg Press', 'Machine press pushing the sled away with both feet.', 3),
    ('Romanian Deadlift', 'Hip hinge with a slight knee bend, focusing on hamstrings.', 3),
    ('Leg Curl', 'Machine hamstring curl.', 3),
    ('Overhead Press', 'Standing barbell press from shoulders to overhead.', 4),
    ('Lateral Raise', 'Dumbbells raised out to the sides to shoulder height.', 4),
    ('Bicep Curl', 'Dumbbell curl with palms facing up.', 5),
    ('Hammer Curl', 'Dumbbell curl with palms facing each other.', 5),
    ('Tricep Pushdown', 'Cable pushdown with a straight bar or rope.', 5),
    ('Hanging Leg Raise', 'Hanging from a bar and raising the legs to hip height.', 6),
    ('Cable Crunch', 'Kneeling crunch pulling a cable rope down.', 6);

-- 4. Workouts (IDs 1-31), one row per training session
--    w_user_id: 1=John Smith, 2=Jordan Air, 3=Sam Witwicky, 4=Taylor Swift
INSERT INTO Workout (w_name, w_date, w_duration, w_notes, w_user_id) VALUES
    ('Push Day', '2026-09-01', 54, 'First workout logged in the app.', 1),  -- workout 1
    ('Pull Day', '2026-09-05', 48, NULL, 1),  -- workout 2
    ('Leg Day', '2026-09-09', 45, 'Slept badly, kept the weights moderate.', 1),  -- workout 3
    ('Push Day', '2026-09-13', 54, NULL, 1),  -- workout 4
    ('Pull Day', '2026-09-17', 65, NULL, 1),  -- workout 5
    ('Leg Day', '2026-09-21', 64, NULL, 1),  -- workout 6
    ('Push Day', '2026-09-25', 73, NULL, 1),  -- workout 7
    ('Pull Day', '2026-09-29', 65, 'Short on time, kept rest periods tight.', 1),  -- workout 8
    ('Leg Day', '2026-10-03', 71, 'Slept badly, kept the weights moderate.', 1),  -- workout 9
    ('Push Day', '2026-10-07', 51, 'New bench press PR, felt strong.', 1),  -- workout 10
    ('Pull Day', '2026-10-11', 70, NULL, 1),  -- workout 11
    ('Leg Day', '2026-10-15', 45, NULL, 1),  -- workout 12
    ('Push Day', '2026-09-06', 70, 'First workout logged in the app.', 2),  -- workout 13
    ('Pull Day', '2026-09-11', 63, NULL, 2),  -- workout 14
    ('Leg Day', '2026-09-16', 56, NULL, 2),  -- workout 15
    ('Push Day', '2026-09-21', 48, NULL, 2),  -- workout 16
    ('Pull Day', '2026-09-26', 48, NULL, 2),  -- workout 17
    ('Leg Day', '2026-10-01', 45, NULL, 2),  -- workout 18
    ('Push Day', '2026-10-06', 48, NULL, 2),  -- workout 19
    ('Pull Day', '2026-10-11', 64, NULL, 2),  -- workout 20
    ('Leg Day', '2026-10-16', 70, NULL, 2),  -- workout 21
    ('Full Body', '2026-09-14', 64, 'First workout logged in the app.', 3),  -- workout 22
    ('Full Body', '2026-09-21', 54, 'Short on time, kept rest periods tight.', 3),  -- workout 23
    ('Full Body', '2026-09-28', 74, NULL, 3),  -- workout 24
    ('Full Body', '2026-10-05', 60, NULL, 3),  -- workout 25
    ('Full Body', '2026-10-12', 74, NULL, 3),  -- workout 26
    ('Full Body', '2026-10-19', 49, 'New bench press PR, felt strong.', 3),  -- workout 27
    ('Upper Body', '2026-10-07', 74, 'First workout logged in the app.', 4),  -- workout 28
    ('Lower Body', '2026-10-13', 51, 'Slept badly, kept the weights moderate.', 4),  -- workout 29
    ('Upper Body', '2026-10-19', 50, NULL, 4),  -- workout 30
    ('Lower Body', '2026-10-25', 50, NULL, 4);  -- workout 31

-- 5. Which exercises are in each workout, and in what order
INSERT INTO WorkoutExercise (we_order, we_workout_id, we_exercise_id) VALUES
    (1, 1, 1),  -- Bench Press
    (2, 1, 2),  -- Incline Dumbbell Press
    (3, 1, 12),  -- Overhead Press
    (4, 1, 16),  -- Tricep Pushdown
    (1, 2, 4),  -- Deadlift
    (2, 2, 5),  -- Lat Pulldown
    (3, 2, 6),  -- Barbell Row
    (4, 2, 14),  -- Bicep Curl
    (1, 3, 8),  -- Squat
    (2, 3, 9),  -- Leg Press
    (3, 3, 10),  -- Romanian Deadlift
    (4, 3, 17),  -- Hanging Leg Raise
    (1, 4, 1),  -- Bench Press
    (2, 4, 2),  -- Incline Dumbbell Press
    (3, 4, 12),  -- Overhead Press
    (4, 4, 16),  -- Tricep Pushdown
    (1, 5, 4),  -- Deadlift
    (2, 5, 5),  -- Lat Pulldown
    (3, 5, 6),  -- Barbell Row
    (4, 5, 14),  -- Bicep Curl
    (1, 6, 8),  -- Squat
    (2, 6, 9),  -- Leg Press
    (3, 6, 10),  -- Romanian Deadlift
    (4, 6, 17),  -- Hanging Leg Raise
    (1, 7, 1),  -- Bench Press
    (2, 7, 2),  -- Incline Dumbbell Press
    (3, 7, 12),  -- Overhead Press
    (4, 7, 16),  -- Tricep Pushdown
    (1, 8, 4),  -- Deadlift
    (2, 8, 5),  -- Lat Pulldown
    (3, 8, 6),  -- Barbell Row
    (4, 8, 14),  -- Bicep Curl
    (1, 9, 8),  -- Squat
    (2, 9, 9),  -- Leg Press
    (3, 9, 10),  -- Romanian Deadlift
    (4, 9, 17),  -- Hanging Leg Raise
    (1, 10, 1),  -- Bench Press
    (2, 10, 2),  -- Incline Dumbbell Press
    (3, 10, 12),  -- Overhead Press
    (4, 10, 16),  -- Tricep Pushdown
    (1, 11, 4),  -- Deadlift
    (2, 11, 5),  -- Lat Pulldown
    (3, 11, 6),  -- Barbell Row
    (4, 11, 14),  -- Bicep Curl
    (1, 12, 8),  -- Squat
    (2, 12, 9),  -- Leg Press
    (3, 12, 10),  -- Romanian Deadlift
    (4, 12, 17),  -- Hanging Leg Raise
    (1, 13, 1),  -- Bench Press
    (2, 13, 3),  -- Chest Fly
    (3, 13, 13),  -- Lateral Raise
    (4, 13, 16),  -- Tricep Pushdown
    (1, 14, 7),  -- Pull-Up
    (2, 14, 6),  -- Barbell Row
    (3, 14, 15),  -- Hammer Curl
    (4, 14, 18),  -- Cable Crunch
    (1, 15, 8),  -- Squat
    (2, 15, 11),  -- Leg Curl
    (3, 15, 9),  -- Leg Press
    (4, 15, 17),  -- Hanging Leg Raise
    (1, 16, 1),  -- Bench Press
    (2, 16, 3),  -- Chest Fly
    (3, 16, 13),  -- Lateral Raise
    (4, 16, 16),  -- Tricep Pushdown
    (1, 17, 7),  -- Pull-Up
    (2, 17, 6),  -- Barbell Row
    (3, 17, 15),  -- Hammer Curl
    (4, 17, 18),  -- Cable Crunch
    (1, 18, 8),  -- Squat
    (2, 18, 11),  -- Leg Curl
    (3, 18, 9),  -- Leg Press
    (4, 18, 17),  -- Hanging Leg Raise
    (1, 19, 1),  -- Bench Press
    (2, 19, 3),  -- Chest Fly
    (3, 19, 13),  -- Lateral Raise
    (4, 19, 16),  -- Tricep Pushdown
    (1, 20, 7),  -- Pull-Up
    (2, 20, 6),  -- Barbell Row
    (3, 20, 15),  -- Hammer Curl
    (4, 20, 18),  -- Cable Crunch
    (1, 21, 8),  -- Squat
    (2, 21, 11),  -- Leg Curl
    (3, 21, 9),  -- Leg Press
    (4, 21, 17),  -- Hanging Leg Raise
    (1, 22, 8),  -- Squat
    (2, 22, 1),  -- Bench Press
    (3, 22, 5),  -- Lat Pulldown
    (4, 22, 14),  -- Bicep Curl
    (1, 23, 8),  -- Squat
    (2, 23, 1),  -- Bench Press
    (3, 23, 5),  -- Lat Pulldown
    (4, 23, 14),  -- Bicep Curl
    (1, 24, 8),  -- Squat
    (2, 24, 1),  -- Bench Press
    (3, 24, 5),  -- Lat Pulldown
    (4, 24, 14),  -- Bicep Curl
    (1, 25, 8),  -- Squat
    (2, 25, 1),  -- Bench Press
    (3, 25, 5),  -- Lat Pulldown
    (4, 25, 14),  -- Bicep Curl
    (1, 26, 8),  -- Squat
    (2, 26, 1),  -- Bench Press
    (3, 26, 5),  -- Lat Pulldown
    (4, 26, 14),  -- Bicep Curl
    (1, 27, 8),  -- Squat
    (2, 27, 1),  -- Bench Press
    (3, 27, 5),  -- Lat Pulldown
    (4, 27, 14),  -- Bicep Curl
    (1, 28, 2),  -- Incline Dumbbell Press
    (2, 28, 5),  -- Lat Pulldown
    (3, 28, 13),  -- Lateral Raise
    (4, 28, 14),  -- Bicep Curl
    (1, 29, 9),  -- Leg Press
    (2, 29, 10),  -- Romanian Deadlift
    (3, 29, 11),  -- Leg Curl
    (4, 29, 18),  -- Cable Crunch
    (1, 30, 2),  -- Incline Dumbbell Press
    (2, 30, 5),  -- Lat Pulldown
    (3, 30, 13),  -- Lateral Raise
    (4, 30, 14),  -- Bicep Curl
    (1, 31, 9),  -- Leg Press
    (2, 31, 10),  -- Romanian Deadlift
    (3, 31, 11),  -- Leg Curl
    (4, 31, 18);  -- Cable Crunch

