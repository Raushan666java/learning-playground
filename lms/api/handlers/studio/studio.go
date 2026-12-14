package studio

import (
	"context"
	"crypto/rand"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"github.com/go-sql-driver/mysql"
	"go.laravel.com/db"
	"go.laravel.com/web"
	"golang.org/x/crypto/bcrypt"
	"mime"
	"net/http"
	"net/mail"
	"os"
	"path"
	"path/filepath"
	"regexp"
	"strings"
	"time"
)

type object = map[string]any
type input struct {
	Email     string   `json:"email"`
	Password  string   `json:"password"`
	ID        string   `json:"id"`
	Patch     object   `json:"patch"`
	Answers   []*int   `json:"answers"`
	Title     string   `json:"title"`
	Published bool     `json:"published"`
	Chapters  []string `json:"chapters"`
	Chapter   string   `json:"chapter"`
	Evidence  string   `json:"evidence"`
	Verdict   string   `json:"verdict"`
	Feedback  string   `json:"feedback"`
	Topic     string   `json:"topic"`
	Note      string   `json:"note"`
	Checks    *int     `json:"checks"`
}
type learner struct {
	ID         string `db:"id"`
	Email      string
	Instructor bool
}

const cookieName = "journey_go"

func random(n int) string { b := make([]byte, n); rand.Read(b); return hex.EncodeToString(b) }
func digest(token string) string {
	sum := sha256.Sum256([]byte(token))
	return hex.EncodeToString(sum[:])
}
func fail(code int, msg string) *web.Response { return web.JSON(object{"error": msg}).WithStatus(code) }
func invalid(msg string) *web.Response        { return fail(400, msg) }
func unavailable() *web.Response              { return fail(503, "Service unavailable. Please retry.") }
func Handle(r *web.Request) *web.Response {
	return dispatch(r).WithHeader("Cache-Control", "no-store").WithHeader("X-Content-Type-Options", "nosniff")
}
func dispatch(r *web.Request) *web.Response {
	action := r.URL.Query().Get("action")
	var in input
	if action != "state" {
		media, _, _ := mime.ParseMediaType(r.Header.Get("Content-Type"))
		if r.Method != "POST" || media != "application/json" {
			return fail(405, "Use JSON POST.")
		}
		if r.ContentLength > 131072 || r.JSONInto(&in) != nil {
			return invalid("Invalid JSON request.")
		}
	}
	token := r.CookieValue(cookieName)
	switch action {
	case "register", "login":
		return login(r, in, action == "register")
	case "logout":
		if _, err := db.Exec(r, "DELETE FROM studio_tokens WHERE digest=?", digest(token)); err != nil {
			return unavailable()
		}
		return web.JSON(object{"ok": true}).WithCookie(sessionCookie("", -1))
	}
	var users []learner
	if len(token) == 64 {
		var err error
		users, err = db.Select[learner](r, "SELECT u.id,u.email,EXISTS(SELECT 1 FROM studio_instructors i WHERE i.learner=u.id) AS instructor FROM studio_tokens t JOIN studio_users u ON u.id=t.learner WHERE t.digest=? AND t.expires>?", digest(token), time.Now().Unix())
		if err != nil {
			return unavailable()
		}
	}
	if len(users) == 0 {
		if action == "state" {
			return web.JSON(object{"user": nil, "progress": object{}, "practice": object{}})
		}
		return fail(401, "Sign in to sync.")
	}
	u := users[0]
	switch action {
	case "state":
		return state(r, u)
	case "save", "quiz", "practice":
		return record(r, u, in, action)
	case "paths", "createPath":
		return paths(r, u, in, action)
	case "submit", "submissions", "review":
		return submissions(r, u, in, action)
	}
	return fail(404, "Unknown operation.")
}
func sessionCookie(token string, seconds int) *http.Cookie {
	return &http.Cookie{Name: cookieName, Value: token, Path: "/", HttpOnly: true, Secure: os.Getenv("LMS_HTTPS") == "1" || os.Getenv("APP_ENV") == "production" && os.Getenv("LMS_HTTPS") != "0", SameSite: http.SameSiteStrictMode, MaxAge: seconds}
}
func login(r *web.Request, in input, register bool) *web.Response {
	email := strings.ToLower(strings.TrimSpace(in.Email))
	addr, err := mail.ParseAddress(email)
	if err != nil || addr.Address != email || len(email) > 254 || len(in.Password) > 72 {
		return invalid("Enter a valid email and password.")
	}
	id := random(16)
	var hash []byte
	if register {
		if len(in.Password) < 10 {
			return invalid("Use at least 10 characters for your password.")
		}
		hash, err = bcrypt.GenerateFromPassword([]byte(in.Password), 12)
		if err != nil {
			return unavailable()
		}
	} else {
		type credential struct {
			ID   string `db:"id"`
			Hash string `db:"password_hash"`
		}
		rows, err := db.Select[credential](r, "SELECT id,password_hash FROM studio_users WHERE email=?", email)
		if err != nil {
			return unavailable()
		}
		if len(rows) != 1 || bcrypt.CompareHashAndPassword([]byte(rows[0].Hash), []byte(in.Password)) != nil {
			return fail(401, "Invalid email or password.")
		}
		id = rows[0].ID
	}
	token := random(32)
	const lifetime = 7 * 86400
	err = db.Transaction(r, func(ctx context.Context) error {
		if register {
			if _, e := db.Exec(ctx, "INSERT INTO studio_users (id,email,password_hash) VALUES (?,?,?)", id, email, string(hash)); e != nil {
				return e
			}
		}
		if _, e := db.Exec(ctx, "DELETE FROM studio_tokens WHERE digest=? OR expires<=?", digest(r.CookieValue(cookieName)), time.Now().Unix()); e != nil {
			return e
		}
		_, e := db.Exec(ctx, "INSERT INTO studio_tokens(digest,learner,expires) VALUES (?,?,?)", digest(token), id, time.Now().Unix()+lifetime)
		return e
	})
	var sqlErr *mysql.MySQLError
	if errors.As(err, &sqlErr) && sqlErr.Number == 1062 {
		return fail(409, "Account already exists.")
	}
	if err != nil {
		return unavailable()
	}
	return web.JSON(object{"user": email}).WithCookie(sessionCookie(token, lifetime))
}
func state(r *web.Request, u learner) *web.Response {
	type entry struct {
		Name   string
		Record string
	}
	out := object{"user": u.Email, "instructor": u.Instructor}
	for name, query := range map[string]string{"progress": "SELECT chapter AS name,record FROM studio_progress WHERE learner=?", "practice": "SELECT topic AS name,record FROM studio_practice WHERE learner=?"} {
		rows, err := db.Select[entry](r, query, u.ID)
		if err != nil {
			return unavailable()
		}
		values := map[string]json.RawMessage{}
		for _, row := range rows {
			values[row.Name] = json.RawMessage(row.Record)
		}
		out[name] = values
	}
	return web.JSON(out)
}

var chapterID = regexp.MustCompile("^[a-f0-9]{20}$")

func chapterFile(id string) string { return "../web/data/chapters/" + id + ".json" }
func exists(id string) bool {
	if !chapterID.MatchString(id) {
		return false
	}
	info, err := os.Stat(chapterFile(id))
	return err == nil && info.Mode().IsRegular()
}
func Asset(r *web.Request) *web.Response {
	name := r.PathValue("asset")
	if !filepath.IsLocal(name) || strings.Contains(name, "\\") || path.Clean(name) != name {
		return web.Abort(404)
	}
	switch name {
	case "studio.css", "studio.js", "interviews.js", "index.html", "sw.js", "manifest.webmanifest", "icon-192.png", "icon-512.png", "data/catalog.json":
	default:
		if !strings.HasPrefix(name, "img/") && !(strings.HasPrefix(name, "data/chapters/") && strings.HasSuffix(name, ".json") && chapterID.MatchString(strings.TrimSuffix(strings.TrimPrefix(name, "data/chapters/"), ".json"))) {
			return web.Abort(404)
		}
	}
	response := web.File("../web/" + name)
	if strings.HasSuffix(name, ".js") {
		response = response.WithHeader("Content-Type", "text/javascript; charset=utf-8")
	}
	return response
}
