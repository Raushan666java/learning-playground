CREATE TABLE IF NOT EXISTS accounts (
  id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  email VARCHAR(254) NOT NULL UNIQUE,
  password_hash VARCHAR(192) CHARACTER SET ascii NOT NULL,
  role ENUM('learner','instructor') NOT NULL DEFAULT 'learner'
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS sessions (
  token_hash CHAR(64) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  expires_at DATETIME NOT NULL,
  INDEX (expires_at),
  FOREIGN KEY (account_id) REFERENCES accounts(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS enrollments (
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  enrolled_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (account_id) REFERENCES accounts(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS quiz_results (
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  best_score SMALLINT UNSIGNED NOT NULL,
  FOREIGN KEY (account_id) REFERENCES enrollments(account_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS submissions (
  id CHAR(36) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  evidence TEXT NOT NULL,
  verdict ENUM('passed','revise') NULL,
  feedback TEXT NULL,
  submitted_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX (account_id, submitted_at),
  FOREIGN KEY (account_id) REFERENCES enrollments(account_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS certificates (
  id CHAR(36) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin NOT NULL UNIQUE,
  issued_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (account_id) REFERENCES enrollments(account_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS course_versions (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  content JSON NOT NULL,
  published_by CHAR(34) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  FOREIGN KEY (published_by) REFERENCES accounts(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS enrollment_versions (
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  version_id BIGINT UNSIGNED NULL,
  FOREIGN KEY (account_id) REFERENCES enrollments(account_id),
  FOREIGN KEY (version_id) REFERENCES course_versions(id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS review_practice (
  account_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  lesson_id VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  stage SMALLINT UNSIGNED NOT NULL,
  due_at DATETIME NOT NULL,
  reflection TEXT NOT NULL,
  PRIMARY KEY (account_id,lesson_id),
  FOREIGN KEY (account_id) REFERENCES enrollments(account_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS course_drafts (
  instructor_id CHAR(34) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  content JSON NOT NULL,
  FOREIGN KEY (instructor_id) REFERENCES accounts(id)
) ENGINE=InnoDB;
