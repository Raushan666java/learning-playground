use laravel::foundation::ApplicationBuilder;
use laravel::Application;
use crate::routes::api;

laravel::db::migrations!(fn migrations = "database/migrations");

pub fn configure() -> ApplicationBuilder {
    Application::configure()
        .with_migrations(migrations())
        .with_schema(laravel::db::schema!("database/schema"))
        .with_routing(|routing, _| {
            routing.api(api::routes).health("/up");
        })
        .with_middleware(|middleware, _| {
            middleware.api(|api| {
                api.append(crate::routes::api::pilot_access);
            });
        })
}

pub fn create() -> Application {
    configure().create()
}
