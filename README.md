# X clients for Crawlora

Official Crawlora client packages for the hosted X API. Access 8 API endpoints covering post search and details, profile information, highlights, and public timeline data from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape X locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by X or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/x`](javascript/README.md)
- Python: [`crawlora-x`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-x`](go.mod)
- Ruby: [`crawlora-x`](ruby/README.md)
- Java: [`net.crawlora:crawlora-x:0.1.0`](java/README.md)
- PHP: [`crawlora/x`](php/README.md)
- Rust: [`crawlora-x`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 8 selected public X API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/x/post/{id}` | `x-post` | Retrieve an X post |
| `GET` | `/x/post/{id}/detail` | `x-post-detail` | Retrieve full public X post detail |
| `GET` | `/x/profile/{username}` | `x-profile` | Retrieve an X profile |
| `GET` | `/x/profile/{username}/highlights` | `x-profile-highlights` | List public X profile highlights |
| `GET` | `/x/profile/{username}/posts` | `x-profile-posts` | List public X profile posts |
| `GET` | `/x/trending` | `x-trending` | List public X trending posts |
| `GET` | `/x/trends` | `x-trends` | List X trending topics for a location |
| `GET` | `/x/trends/locations` | `x-trends-locations` | List or resolve X trends locations |

## License

MIT. See [LICENSE](LICENSE).
