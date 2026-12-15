# Crawlora JustWatch API client for PHP (`crawlora/justwatch`)

This PHP package calls Crawlora's hosted JustWatch API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering streaming availability, title discovery, episodes, country-specific offers, and providers. It does not call or scrape JustWatch directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-pricing)

## Install

```sh
composer require crawlora/justwatch
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Justwatch\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("justwatch-search", ['query' => 'The Matrix', 'country' => 'US', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 21 API operations.

## Supported JustWatch API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/justwatch/age-certifications` | `justwatch-age-certifications` | Get JustWatch age certifications |
| `GET` | `/justwatch/discover` | `justwatch-discover` | Discover JustWatch titles |
| `GET` | `/justwatch/episode/by-id` | `justwatch-episode-by-id` | Get JustWatch episode by raw id |
| `GET` | `/justwatch/episode/offers` | `justwatch-episode-offers` | Get JustWatch episode offers |
| `GET` | `/justwatch/genre/titles` | `justwatch-genre-titles` | Get JustWatch genre titles |
| `GET` | `/justwatch/genres` | `justwatch-genres` | Get JustWatch genres |
| `GET` | `/justwatch/monetization/titles` | `justwatch-monetization-titles` | Get JustWatch monetization titles |
| `GET` | `/justwatch/new` | `justwatch-new` | Get new JustWatch titles |
| `GET` | `/justwatch/popular` | `justwatch-popular` | Get popular JustWatch titles |
| `GET` | `/justwatch/provider/titles` | `justwatch-provider-titles` | Get JustWatch provider titles |
| `GET` | `/justwatch/providers` | `justwatch-providers` | Get JustWatch providers |
| `GET` | `/justwatch/search` | `justwatch-search` | Search JustWatch titles |
| `GET` | `/justwatch/season/by-id` | `justwatch-season-by-id` | Get JustWatch season by raw id |
| `GET` | `/justwatch/season/episodes` | `justwatch-season-episodes` | Get JustWatch season episodes |
| `GET` | `/justwatch/show/seasons` | `justwatch-show-seasons` | Get JustWatch show seasons |
| `GET` | `/justwatch/title` | `justwatch-title` | Get JustWatch title details |
| `GET` | `/justwatch/title/analysis` | `justwatch-title-analysis` | Analyze JustWatch title availability |
| `GET` | `/justwatch/title/by-id` | `justwatch-title-by-id` | Get JustWatch title by raw id |
| `GET` | `/justwatch/title/media` | `justwatch-title-media` | Get JustWatch title media |
| `GET` | `/justwatch/title/offers` | `justwatch-title-offers` | Get JustWatch title offers |
| `GET` | `/justwatch/title/similar` | `justwatch-title-similar` | Get similar JustWatch titles |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-justwatch). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md).
