use crawlora_justwatch::{Client, JustwatchSearchParams, ModelJustwatchSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .justwatch
        .search(JustwatchSearchParams {
            query: Some("The Matrix".to_owned()),
            country: Some("US".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelJustwatchSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
