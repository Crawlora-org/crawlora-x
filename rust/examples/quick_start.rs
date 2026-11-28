use crawlora_x::{Client, ModelXTrendingResponseDoc, XtrendingParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.x.trending(Default::default()).await?;
    let data: ModelXTrendingResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
