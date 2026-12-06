-- drop_tables.sql : removes all workout tracker tables so you can start fresh.
-- Tables are dropped in reverse order (child tables first), so no table is
-- dropped while another table still has a foreign key pointing at it.
DROP TABLE IF EXISTS SetLog;
DROP TABLE IF EXISTS WorkoutExercise;
DROP TABLE IF EXISTS Workout;
DROP TABLE IF EXISTS Exercise;
DROP TABLE IF EXISTS MuscleGroup;
DROP TABLE IF EXISTS Users;
