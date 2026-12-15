# Crawlora JustWatch API client for Ruby (`crawlora-justwatch`)

This Ruby gem calls Crawlora's hosted JustWatch API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering streaming availability, title discovery, episodes, country-specific offers, and providers; it does not call or scrape JustWatch directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-pricing)

## Install

```ruby
gem "crawlora-justwatch"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/justwatch"

client = Crawlora::Justwatch::Client.new
result = client.request("justwatch-search", JSON.parse("{\"query\": \"The Matrix\", \"country\": \"US\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 21 API operations.

```ruby
client = Crawlora::Justwatch::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported JustWatch API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-justwatch) for account setup, the API operation reference, and release history.
