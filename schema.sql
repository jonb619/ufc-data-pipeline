CREATE DATABASE ufc_pipeline;
USE ufc_pipeline;

CREATE TABLE weight_classes (
  id INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL
);

CREATE TABLE fighters (
  id INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  nationality VARCHAR(100),
  record VARCHAR(50)
);

CREATE TABLE events (
  id INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  event_date DATE NOT NULL,
  event_type VARCHAR(100) NOT NULL
);

CREATE TABLE fights (
  id INT PRIMARY KEY NOT NULL AUTO_INCREMENT,
  event_id INT NOT NULL,
  fighter1_id INT NOT NULL,
  fighter2_id INT NOT NULL,
  winner_id INT,
  weight_class_id INT NOT NULL,
  method VARCHAR(50) NOT NULL,
  round INT,
  time VARCHAR(10),
  FOREIGN KEY (event_id) REFERENCES events(id),
  FOREIGN KEY (fighter1_id) REFERENCES fighters(id),
  FOREIGN KEY (fighter2_id) REFERENCES fighters(id),
  FOREIGN KEY (winner_id) REFERENCES fighters(id),
  FOREIGN KEY (weight_class_id) REFERENCES weight_classes(id)
);

CREATE TABLE rankings (
  fighter_id INT NOT NULL,
  weight_class_id INT NOT NULL,
  rank_position VARCHAR(50),
  date DATE NOT NULL,
  FOREIGN KEY (fighter_id) REFERENCES fighters(id),
  FOREIGN KEY (weight_class_id) REFERENCES weight_classes(id)
);