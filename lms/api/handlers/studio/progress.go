package studio

import (
	"context"
	"encoding/json"
	"go.laravel.com/db"
	"go.laravel.com/web"
	"math"
	"os"
	"regexp"
	"strings"
	"time"
)

func validPatch(p object) bool {
	for k, v := range p {
		switch k {
		case "done", "visited":
			if _, ok := v.(bool); !ok {
				return false
			}
		case "note":
			if s, ok := v.(string); !ok || len(s) > 32000 {
				return false
			}
		case "due", "stage":
			n, ok := v.(float64)
			if !ok || n < 0 || math.Trunc(n) != n || n > 8640000000000000 || k == "stage" && n > 4 {
				return false
			}
		default:
			return false
		}
	}
	return len(p) > 0
}
func grade(in input) (float64, bool) {
	data, err := os.ReadFile(chapterFile(in.ID))
	var chapter struct {
		Quiz []struct {
			Choices []string
			Answer  int
		}
	}
	if err != nil || json.Unmarshal(data, &chapter) != nil || len(chapter.Quiz) == 0 || len(in.Answers) != len(chapter.Quiz) {
		return 0, false
	}
	correct := 0
	for i, q := range chapter.Quiz {
		a := in.Answers[i]
		if a == nil || *a < 0 || *a >= len(q.Choices) {
			return 0, false
		}
		if *a == q.Answer {
			correct++
		}
	}
	return math.Round(float64(100*correct) / float64(len(chapter.Quiz))), true
}

var topicKey = regexp.MustCompile("^[a-z][a-z0-9-]{0,39}$")

func record(r *web.Request, u learner, in input, action string) *web.Response {
	table, column, key := "studio_progress", "chapter", in.ID
	var score float64
	if action == "practice" {
		in.Note = strings.TrimSpace(in.Note)
		if !topicKey.MatchString(in.Topic) || in.Note == "" || len(in.Note) > 2400 || in.Checks == nil || *in.Checks < 0 || *in.Checks > 3 {
			return invalid("Check your reflection and self-assessment.")
		}
		table, column, key = "studio_practice", "topic", in.Topic
	} else {
		if !exists(in.ID) {
			return invalid("Unknown chapter.")
		}
		if action == "quiz" {
			var ok bool
			score, ok = grade(in)
			if !ok {
				return invalid("Answer every question with a listed answer.")
			}
		} else if !validPatch(in.Patch) {
			return invalid("Invalid progress field.")
		}
	}
	// Only the fixed table and column names above are interpolated.
	where := " WHERE learner=? AND " + column + "=?"
	var data []byte
	err := db.TransactionWithAttempts(r, 3, func(ctx context.Context) error {
		_, err := db.Exec(ctx, "INSERT INTO "+table+" (learner,"+column+",record) VALUES (?,?,'{}') ON DUPLICATE KEY UPDATE learner=learner", u.ID, key)
		if err != nil {
			return err
		}
		raw, err := db.SelectOne[string](ctx, "SELECT record FROM "+table+where+" FOR UPDATE", u.ID, key)
		if err != nil {
			return err
		}
		rec := object{}
		if err = json.Unmarshal([]byte(raw), &rec); err != nil {
			return err
		}
		now := time.Now().UnixMilli()
		if action == "practice" {
			attempts, _ := rec["attempts"].(float64)
			stage, _ := rec["stage"].(float64)
			due, _ := rec["due"].(float64)
			if *in.Checks < 3 {
				stage = 0
			} else if attempts > 0 && due <= float64(now) {
				stage = min(4, stage+1)
			}
			interval := []int64{1, 3, 7, 14, 30}[int(stage)]
			rec = object{"attempts": attempts + 1, "stage": stage, "due": now + interval*86400000, "note": in.Note, "checks": *in.Checks}
		} else {
			if action == "quiz" {
				best, _ := rec["score"].(float64)
				rec["score"] = max(best, score)
			} else {
				for k, v := range in.Patch {
					rec[k] = v
				}
			}
			rec["updated"] = now
		}
		data, err = json.Marshal(rec)
		if err != nil {
			return err
		}
		_, err = db.Exec(ctx, "UPDATE "+table+" SET record=?"+where, string(data), u.ID, key)
		return err
	})
	if err != nil {
		return unavailable()
	}
	return web.JSON(object{"record": json.RawMessage(data)})
}
