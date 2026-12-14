package migrations

import (
	"context"
	"go.laravel.com/db"
)

func createStudio(ctx context.Context) error {
	for _, statement := range []string{
		"CREATE TABLE IF NOT EXISTS studio_users (id VARCHAR(32) PRIMARY KEY, email VARCHAR(254) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL)",
		"CREATE TABLE IF NOT EXISTS studio_progress (learner VARCHAR(32) NOT NULL, chapter VARCHAR(20) NOT NULL, record TEXT NOT NULL, PRIMARY KEY(learner,chapter), FOREIGN KEY(learner) REFERENCES studio_users(id))",
		"CREATE TABLE IF NOT EXISTS studio_instructors (learner VARCHAR(32) PRIMARY KEY, FOREIGN KEY(learner) REFERENCES studio_users(id))",
		"CREATE TABLE IF NOT EXISTS studio_submissions (id VARCHAR(32) PRIMARY KEY, learner VARCHAR(32) NOT NULL, chapter VARCHAR(20) NOT NULL, evidence TEXT NOT NULL, verdict VARCHAR(12), feedback TEXT, submitted_at BIGINT NOT NULL, FOREIGN KEY(learner) REFERENCES studio_users(id))",
		"CREATE TABLE IF NOT EXISTS studio_paths (id VARCHAR(32) PRIMARY KEY, owner_id VARCHAR(32) NOT NULL, title VARCHAR(120) NOT NULL, chapters MEDIUMTEXT NOT NULL, published SMALLINT NOT NULL, created_at BIGINT NOT NULL, FOREIGN KEY(owner_id) REFERENCES studio_users(id))",
		"CREATE TABLE IF NOT EXISTS studio_practice (learner VARCHAR(32) NOT NULL, topic VARCHAR(40) NOT NULL, record TEXT NOT NULL, PRIMARY KEY(learner,topic), FOREIGN KEY(learner) REFERENCES studio_users(id))",
		"CREATE TABLE IF NOT EXISTS studio_tokens (digest CHAR(64) PRIMARY KEY, learner VARCHAR(32) NOT NULL, expires BIGINT NOT NULL, INDEX(expires), FOREIGN KEY (learner) REFERENCES studio_users(id) ON DELETE CASCADE)",
	} {
		if _, err := db.Exec(ctx, statement); err != nil {
			return err
		}
	}
	return nil
}
