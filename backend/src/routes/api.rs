use laravel::prelude::*;
use laravel::db::{self, col};
use subtle::ConstantTimeEq;

// Single-learner pilot. Only accept an explicitly provisioned random token.
#[laravel::http::middleware]
pub async fn pilot_access(request: Request, next: laravel::http::Next) -> laravel::Result<laravel::http::Response> {
    let expected = std::env::var("LMS_PILOT_TOKEN").unwrap_or_default();
    let supplied = request.bearer_token().unwrap_or_default();
    if expected.len() < 32 || !bool::from(expected.as_bytes().ct_eq(supplied.as_bytes())) {
        return Err(laravel::abort(401));
    }
    Ok(next.run(request).await)
}

pub fn routes(route: &mut Router) {
    route.get("/v1/lessons/kadane", kadane);
}

async fn kadane() -> laravel::Result<Json<serde_json::Value>> {
    let body: Option<String> = db::table("lessons")
        .filter(col("slug").eq("kadane"))
        .value("body").await?;
    let body = body.ok_or_else(|| laravel::abort(404))?;
    Ok(Json(serde_json::from_str(&body).map_err(|_| laravel::abort(500))?))
}
