package feature_test

import (
	"app/tests"
	"go.laravel.com/db"
	"os"
	"path/filepath"
	"testing"
)

func TestStudioGuestAndSession(t *testing.T) {
	c := tests.New(t)
	const url = "/api/studio?action="
	c.GetJSON(url + "state").AssertOK()
	c.PostJSON(url+"paths", map[string]any{}).AssertStatus(401)
	login := map[string]string{"email": "student@example.test", "password": "sample-password"}
	c.PostJSON(url+"register", login).AssertOK()
	c.GetJSON(url+"state").AssertJSONPath("user", login["email"])
	c.PostJSON(url+"createPath", map[string]any{"published": true}).AssertStatus(403)
	c.PostJSON(url+"practice", map[string]any{"topic": "sql", "checks": 2, "note": "Check NULL handling."}).AssertOK()
	c.GetJSON(url+"state").AssertJSONPath("practice.sql.note", "Check NULL handling.")
	c.PostJSON(url+"logout", map[string]any{}).AssertOK()
	c.PostJSON(url+"paths", map[string]any{}).AssertStatus(401)
}

func TestStudioInstructorReview(t *testing.T) {
	c := tests.New(t)
	const url = "/api/studio?action="
	c.PostJSON(url+"register", map[string]string{"email": "teacher@example.test", "password": "sample-password"}).AssertOK()
	for _, stmt := range []string{
		"INSERT INTO studio_instructors(learner) SELECT id FROM studio_users WHERE email='teacher@example.test'",
		"INSERT INTO studio_users(id,email,password_hash) VALUES('test-student','other@example.test','unused')",
		"INSERT INTO studio_submissions(id,learner,chapter,evidence,submitted_at) VALUES('test-work','test-student','test-chapter','Test evidence',1)",
	} {
		if _, err := db.Exec(c.Context(), stmt); err != nil {
			t.Fatal(err)
		}
	}
	root := t.TempDir()
	for _, dir := range []string{"api", "web/data/chapters"} {
		if err := os.MkdirAll(filepath.Join(root, dir), 0755); err != nil {
			t.Fatal(err)
		}
	}
	t.Chdir(filepath.Join(root, "api"))
	const chapter = "0123456789abcdef0123"
	if err := os.WriteFile("../web/data/chapters/"+chapter+".json", []byte("{}"), 0600); err != nil {
		t.Fatal(err)
	}
	c.PostJSON(url+"createPath", map[string]any{"title": "Public course", "chapters": []string{chapter}, "published": true}).AssertCreated()
	c.PostJSON(url+"paths", map[string]any{}).AssertJSONPath("paths.0.title", "Public course")
	c.PostJSON(url+"submissions", map[string]any{}).AssertJSONPath("items.0.id", "test-work")
	review := map[string]string{"id": "test-work", "verdict": "passed", "feedback": "Good trace."}
	c.PostJSON(url+"review", review).AssertOK()
	c.PostJSON(url+"review", review).AssertStatus(409)
	c.PostJSON(url+"submissions", map[string]any{}).AssertJSONCount("items", 0)
}
