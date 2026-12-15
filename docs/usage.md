# JustWatch API endpoint reference and client usage

This reference lists all 21 public JustWatch API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/justwatch`, `crawlora-justwatch`, and `crawlora-justwatch` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape JustWatch locally; Crawlora is independent from and not endorsed by JustWatch or its owners.

The package tracks the public API contract revision `sha256:8da25c747f90a4f836c0ee004b691a70d54a507526b216064c7256c12ad07d8f` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `justwatch`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `ageCertifications` | `age_certifications` | `justwatch.age_certifications` | `GET /justwatch/age-certifications` | `country` (query, optional) | Get JustWatch age certifications |
| `discover` | `discover` | `justwatch.discover` | `GET /justwatch/discover` | `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`), `genres` (query, optional), `providers` (query, optional), `production_countries` (query, optional), `monetization_types` (query, optional; values: `FLATRATE`, `FREE`, `ADS`, `RENT`, `BUY`), `year_min` (query, optional), `year_max` (query, optional) | Discover JustWatch titles |
| `episodeById` | `episode_by_id` | `justwatch.episode_by_id` | `GET /justwatch/episode/by-id` | `id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch episode by raw id |
| `episodeOffers` | `episode_offers` | `justwatch.episode_offers` | `GET /justwatch/episode/offers` | `id` (query, required), `countries` (query, optional), `language` (query, optional) | Get JustWatch episode offers |
| `genres` | `genres` | `justwatch.genres` | `GET /justwatch/genres` | `language` (query, optional) | Get JustWatch genres |
| `genreTitles` | `genre_titles` | `justwatch.genre_titles` | `GET /justwatch/genre/titles` | `genre` (query, required), `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`) | Get JustWatch genre titles |
| `monetizationTitles` | `monetization_titles` | `justwatch.monetization_titles` | `GET /justwatch/monetization/titles` | `monetization_type` (query, required; values: `FLATRATE`, `FREE`, `ADS`, `RENT`, `BUY`), `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`) | Get JustWatch monetization titles |
| `new` | `new` | `justwatch.new` | `GET /justwatch/new` | `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`) | Get new JustWatch titles |
| `popular` | `popular` | `justwatch.popular` | `GET /justwatch/popular` | `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`), `cursor` (query, optional) | Get popular JustWatch titles |
| `providers` | `providers` | `justwatch.providers` | `GET /justwatch/providers` | `country` (query, optional) | Get JustWatch providers |
| `providerTitles` | `provider_titles` | `justwatch.provider_titles` | `GET /justwatch/provider/titles` | `provider` (query, required), `country` (query, optional), `language` (query, optional), `limit` (query, optional), `type` (query, optional; values: `all`, `movie`, `show`) | Get JustWatch provider titles |
| `search` | `search` | `justwatch.search` | `GET /justwatch/search` | `query` (query, required), `country` (query, optional), `language` (query, optional), `limit` (query, optional) | Search JustWatch titles |
| `seasonById` | `season_by_id` | `justwatch.season_by_id` | `GET /justwatch/season/by-id` | `id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch season by raw id |
| `seasonEpisodes` | `season_episodes` | `justwatch.season_episodes` | `GET /justwatch/season/episodes` | `season_id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch season episodes |
| `showSeasons` | `show_seasons` | `justwatch.show_seasons` | `GET /justwatch/show/seasons` | `show_id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch show seasons |
| `title` | `title` | `justwatch.title` | `GET /justwatch/title` | `path` (query, optional), `url` (query, optional) | Get JustWatch title details |
| `titleAnalysis` | `title_analysis` | `justwatch.title_analysis` | `GET /justwatch/title/analysis` | `path` (query, optional), `url` (query, optional) | Analyze JustWatch title availability |
| `titleById` | `title_by_id` | `justwatch.title_by_id` | `GET /justwatch/title/by-id` | `id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch title by raw id |
| `titleMedia` | `title_media` | `justwatch.title_media` | `GET /justwatch/title/media` | `id` (query, required), `country` (query, optional), `language` (query, optional) | Get JustWatch title media |
| `titleOffers` | `title_offers` | `justwatch.title_offers` | `GET /justwatch/title/offers` | `id` (query, required), `countries` (query, optional), `language` (query, optional) | Get JustWatch title offers |
| `titleSimilar` | `title_similar` | `justwatch.title_similar` | `GET /justwatch/title/similar` | `id` (query, required), `country` (query, optional), `language` (query, optional), `limit` (query, optional) | Get similar JustWatch titles |

## Client forms

- JavaScript: import `JustWatchClient` (also exported as `Client`) from `@crawlora-org/justwatch`; use `new JustWatchClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `JustWatchClient` (also exported as `Client`) from `crawlora_justwatch`; use `with JustWatchClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncJustWatchClient`, used with `async with` and `await`.
- Rust: add `crawlora-justwatch` with Cargo; import `Client` and the generated operation parameter struct, then call `client.justwatch.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
