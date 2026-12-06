CREATE TABLE Users (
    u_user_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    u_name VARCHAR(128) NOT NULL,
    u_email VARCHAR(255) UNIQUE NOT NULL, 
    u_password VARCHAR(128) NOT NULL,
    u_creation_date DATE NOT NULL
);

CREATE TABLE Workout (
    w_workout_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    w_name VARCHAR(128) NOT NULL,
    w_date DATE NOT NULL,
    w_duration INT NULL,
    w_notes TEXT NULL,

    w_user_id INT NOT NULL,
    FOREIGN KEY (w_user_id) REFERENCES Users(u_user_id) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,

    CONSTRAINT chk_duration_not_negative CHECK (w_duration >= 0)
);

CREATE TABLE MuscleGroup (
    g_group_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    g_name VARCHAR(128) UNIQUE NOT NULL
);

CREATE TABLE Exercise (
    e_exercise_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    e_name VARCHAR(128) NOT NULL,
    e_description TEXT NULL,

    e_group_id INT NOT NULL,
    FOREIGN KEY (e_group_id) REFERENCES MuscleGroup(g_group_id) 
        ON UPDATE CASCADE
);

CREATE TABLE WorkoutExercise (
    we_order INT NOT NULL,

    we_workout_id INT NOT NULL,
    we_exercise_id INT NOT NULL,
    PRIMARY KEY(we_workout_id, we_exercise_id),
    FOREIGN KEY (we_workout_id) REFERENCES Workout(w_workout_id) 
    ON DELETE CASCADE 
    ON UPDATE CASCADE,
    FOREIGN KEY (we_exercise_id) REFERENCES Exercise(e_exercise_id) 
    ON DELETE CASCADE
    ON UPDATE CASCADE,

    CONSTRAINT chk_values_not_negative CHECK (we_order > 0),
    CONSTRAINT uq_workout_order UNIQUE (we_workout_id, we_order)
);

CREATE TABLE SetLog (
    sl_set_number INT NOT NULL,
    sl_reps INT NOT NULL,
    sl_weight DECIMAL(6, 2) NOT NULL,

    sl_workout_id INT NOT NULL,
    sl_exercise_id INT NOT NULL,
    PRIMARY KEY (sl_workout_id, sl_exercise_id, sl_set_number),
    FOREIGN KEY (sl_workout_id, sl_exercise_id)
        REFERENCES WorkoutExercise(we_workout_id, we_exercise_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT chk_setlog_values CHECK (
        sl_set_number > 0 AND sl_reps >= 0 AND sl_weight >= 0
    )
);
