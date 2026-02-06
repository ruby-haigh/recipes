DROP TABLE IF EXISTS recipes;
DROP SEQUENCE IF EXISTS recipes_id_seq;

-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS recipes_id_seq;
CREATE TABLE recipes (
    id SERIAL PRIMARY KEY,
    name TEXT,
    avg_cooking_time INT,
    rating INT
);


INSERT INTO recipes (name, avg_cooking_time, rating) VALUES ('Lasagne', 100, 4);
INSERT INTO recipes (name, avg_cooking_time, rating) VALUES ('Burgers', 20, 3);
INSERT INTO recipes (name, avg_cooking_time, rating) VALUES ('Apple and Blackberry Crumble & Custard', 40, 5);