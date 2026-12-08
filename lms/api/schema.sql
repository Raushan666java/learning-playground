CREATE TABLE IF NOT EXISTS completed (
  learner CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  lesson VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  PRIMARY KEY (learner, lesson)
) ENGINE=InnoDB;
