# Crawlora JustWatch API client for Java

The official Java client for Crawlora's hosted JustWatch API. It exposes 21 endpoints covering streaming availability, title discovery, episodes, country-specific offers, and providers. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-justwatch</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-console) to get an API key.

```java
import net.crawlora.justwatch.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "The Matrix"), Map.entry("country", "US"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported JustWatch API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-justwatch)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-java-api-docs)
