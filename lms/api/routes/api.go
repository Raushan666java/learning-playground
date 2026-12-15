package routes

import (
	"app/handlers/studio"
	laravel "go.laravel.com"
	"go.laravel.com/config"
	"go.laravel.com/routing"
	"go.laravel.com/web"
)

func API(route *routing.Router, cfg *config.Config) {
	route.Get("/version", version)
	route.Get("/courses", courses)
	route.Get("/studio", studio.Handle)
	route.Post("/studio", studio.Handle)
	route.Get("/assets/{asset...}", studio.Asset)
}

func version(*web.Request) *web.Response {
	return web.JSON(map[string]string{"laravel": laravel.Version})
}

func courses(*web.Request) *web.Response {
	return web.File("../web/data/catalog.json")
}
