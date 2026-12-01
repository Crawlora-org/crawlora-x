# Crawlora X API client for Ruby (`crawlora-x`)

This Ruby gem calls Crawlora's hosted X API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering post search and details, profile information, highlights, and public timeline data; it does not call or scrape X directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-pricing)

## Install

```ruby
gem "crawlora-x"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/x"

client = Crawlora::X::Client.new
result = client.request("x-post", JSON.parse("{\"id\": \"sample-id\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::X::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported X API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-x) for account setup, the API operation reference, and release history.
