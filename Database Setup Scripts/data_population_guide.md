# Data Population Guide



### **Overview**

We populated the database with synthetic data that we created ourselves, all users are made up, the exercises are real and logs are made up as well again. The data matches how the Workout Tracker will be used: a small group of users, exercise library organized with muscle groups, and several weeks of logged workouts with the sets, reps and weight for each exercise. All weights are in pounds, and bodyweight exercises (Pull-Up, Hanging Leg Raise) are stored with a weight of 0.

The data is designed to support the app's main use cases. Each user follows a different training plan (push/pull/legs, full body, or upper/lower), and their weights increase over time, so progress tracking has real history to show. For example, John Smith's bench press goes from 177.5 lb on 1 September to 192.5 lb on 7 October. Some exercises in the library are never used by a given user, and some workouts have notes while others leave the notes empty.



### **Working with it:**

1. Create fresh db in pg admin 
2. Run schema (workout\_schema.sql)
3. Run data population (populate\_data.sql)
4. Go to Schemas -> Tables -> setlog, then right click, choose Import/Export data, choose Import, choose setlog.csv file, then choose Options tab and turn header on and Delimeter set to ‘;’
5. Then return to query tool and open validation file (verify\_data.sql) if you need to check that everything works



### Re-populating it:

1. Run Drop Tables file (drop\_tables.sql)
2. Run schema 
3. The rest is the same as in the previous instruction



