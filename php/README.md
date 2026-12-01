# Crawlora X API client for PHP (`crawlora/x`)

This PHP package calls Crawlora's hosted X API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering post search and details, profile information, highlights, and public timeline data. It does not call or scrape X directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-pricing)

## Install

```sh
composer require crawlora/x
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\X\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("x-post", ['id' => 'sample-id']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported X API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-x). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md).
