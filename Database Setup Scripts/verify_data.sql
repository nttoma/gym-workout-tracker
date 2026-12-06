-- verify_data.sql : queries for the Part 2 to check that everything works fine

-- 1. Number of rows in every table
SELECT 'Users' AS table_name, COUNT(*) AS row_count FROM Users
UNION ALL
SELECT 'MuscleGroup', COUNT(*) FROM MuscleGroup
UNION ALL
SELECT 'Exercise', COUNT(*) FROM Exercise
UNION ALL
SELECT 'Workout', COUNT(*) FROM Workout
UNION ALL
SELECT 'WorkoutExercise', COUNT(*) FROM WorkoutExercise
UNION ALL
SELECT 'SetLog', COUNT(*) FROM SetLog;

-- 2. Contents of each table
SELECT * FROM Users;
SELECT * FROM MuscleGroup;
SELECT * FROM Exercise;
SELECT * FROM Workout;
SELECT * FROM WorkoutExercise;
SELECT * FROM SetLog;

-- 3. One complete workout (workout 1), joining all six tables
--    to show the foreign keys link the data together correctly
SELECT u.u_name, w.w_name, w.w_date, we.we_order, e.e_name,
       mg.g_name AS muscle_group, s.sl_set_number, s.sl_reps, s.sl_weight
FROM Workout AS w
JOIN Users AS u ON u.u_user_id = w.w_user_id
JOIN WorkoutExercise AS we ON we.we_workout_id = w.w_workout_id
JOIN Exercise AS e ON e.e_exercise_id = we.we_exercise_id
JOIN MuscleGroup AS mg ON mg.g_group_id = e.e_group_id
JOIN SetLog AS s ON s.sl_workout_id = we.we_workout_id AND s.sl_exercise_id = we.we_exercise_id
WHERE w.w_workout_id = 1
ORDER BY we.we_order, s.sl_set_number;
