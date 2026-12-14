package main

import (
	laravel "go.laravel.com"
	"net/url"
	"os"

	"app/bootstrap"
)

func main() {
	if password, ok := os.LookupEnv("LMS_DB_PASSWORD"); ok && os.Getenv("DATABASE_URL") == "" {
		dsn := url.URL{Scheme: "mysql", User: url.UserPassword("studio", password), Host: "mysql:3306", Path: "/journey_studio"}
		if err := os.Setenv("DATABASE_URL", dsn.String()); err != nil {
			panic(err)
		}
	}
	laravel.Run(bootstrap.Options())
}
