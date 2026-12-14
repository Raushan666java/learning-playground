package studio

import (
	"encoding/json"
	"go.laravel.com/db"
	"go.laravel.com/web"
	"strings"
	"time"
)

func paths(r *web.Request, u learner, in input, action string) *web.Response {
	if action == "paths" {
		type row struct {
			ID              string `db:"id"`
			Title, Chapters string
			Published       int
		}
		rows, err := db.Select[row](r, "SELECT id,title,chapters,published FROM studio_paths WHERE owner_id=? OR published=1 ORDER BY created_at DESC", u.ID)
		if err != nil {
			return unavailable()
		}
		out := make([]object, 0, len(rows))
		for _, v := range rows {
			out = append(out, object{"id": v.ID, "title": v.Title, "chapters": json.RawMessage(v.Chapters), "published": v.Published})
		}
		return web.JSON(object{"paths": out})
	}
	if in.Published && !u.Instructor {
		return fail(403, "Only instructors can publish paths.")
	}
	title := strings.TrimSpace(in.Title)
	if title == "" || len(title) > 120 || len(in.Chapters) == 0 || len(in.Chapters) > 1600 {
		return invalid("Enter a title and select chapters.")
	}
	seen := map[string]bool{}
	var chapters []string
	for _, id := range in.Chapters {
		if !exists(id) {
			return invalid("Unknown chapter.")
		}
		if !seen[id] {
			seen[id] = true
			chapters = append(chapters, id)
		}
	}
	ids, _ := json.Marshal(chapters)
	id := random(16)
	if _, err := db.Exec(r, "INSERT INTO studio_paths (id,owner_id,title,chapters,published,created_at) VALUES (?,?,?,?,?,?)", id, u.ID, title, string(ids), in.Published, time.Now().UnixMilli()); err != nil {
		return unavailable()
	}
	return web.JSON(object{"id": id}).WithStatus(201)
}

type submission struct {
	ID        string  `db:"id" json:"id"`
	Chapter   string  `json:"chapter"`
	Evidence  string  `json:"evidence"`
	Verdict   *string `json:"verdict"`
	Feedback  *string `json:"feedback"`
	Submitted int64   `db:"submitted_at" json:"submitted_at"`
}

func submissions(r *web.Request, u learner, in input, action string) *web.Response {
	switch action {
	case "submissions":
		filter, args := "learner=?", []any{u.ID}
		if u.Instructor {
			filter, args = "verdict IS NULL", nil
		}
		items, err := db.Select[submission](r, "SELECT id,chapter,evidence,verdict,feedback,submitted_at FROM studio_submissions WHERE "+filter+" ORDER BY submitted_at DESC LIMIT 150", args...)
		if err != nil {
			return unavailable()
		}
		if items == nil {
			items = []submission{}
		}
		return web.JSON(object{"items": items})
	case "review":
		if !u.Instructor {
			return fail(403, "Instructor access required.")
		}
		text := strings.TrimSpace(in.Feedback)
		if text == "" || len(text) > 12000 || in.Verdict != "passed" && in.Verdict != "revise" {
			return invalid("Choose a verdict and enter feedback.")
		}
		res, err := db.Exec(r, "UPDATE studio_submissions SET verdict=?,feedback=? WHERE id=? AND verdict IS NULL", in.Verdict, text, in.ID)
		if err != nil {
			return unavailable()
		}
		if n, _ := res.RowsAffected(); n != 1 {
			return fail(409, "This submission is no longer pending.")
		}
		return web.JSON(object{"ok": true})
	}
	evidence := strings.TrimSpace(in.Evidence)
	if !exists(in.Chapter) || len(evidence) < 10 || len(evidence) > 12000 {
		return invalid("Select a chapter and enter 10 to 12,000 bytes of evidence.")
	}
	id := random(16)
	if _, err := db.Exec(r, "INSERT INTO studio_submissions (id,learner,chapter,evidence,submitted_at) VALUES (?,?,?,?,?)", id, u.ID, in.Chapter, evidence, time.Now().UnixMilli()); err != nil {
		return unavailable()
	}
	return web.JSON(object{"id": id}).WithStatus(201)
}
