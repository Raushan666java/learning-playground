use laravel::db::Transaction;

pub async fn migrate(tx: &mut Transaction<'_>) -> laravel::Result<()> {
    tx.schema().create("lessons", |table| {
        table.string("slug").unique();
        table.text("body");
    }).await?;
    tx.query("INSERT INTO lessons (slug, body) VALUES ('kadane', $1)")
        .bind(include_str!("../kadane.json"))
        .statement().await?;
    Ok(())
}
