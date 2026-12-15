# Crawlora JustWatch Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| justwatch | `justwatch.age_certifications` | `justwatch-age-certifications` | `GET /justwatch/age-certifications` | `country` (query String) | `ApiKeyAuth` | `JustwatchAgeCertificationsResponse` |  |
| justwatch | `justwatch.discover` | `justwatch-discover` | `GET /justwatch/discover` | `country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show})<br>`genres` (query String)<br>`providers` (query String)<br>`production_countries` (query String)<br>`monetization_types` (query String enum{FLATRATE, FREE, ADS, RENT, BUY})<br>`year_min` (query i64)<br>`year_max` (query i64) | `ApiKeyAuth` | `JustwatchDiscoverResponse` |  |
| justwatch | `justwatch.episode_by_id` | `justwatch-episode-by-id` | `GET /justwatch/episode/by-id` | `id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchEpisodeByIdResponse` |  |
| justwatch | `justwatch.episode_offers` | `justwatch-episode-offers` | `GET /justwatch/episode/offers` | `id` (query String required)<br>`countries` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchEpisodeOffersResponse` |  |
| justwatch | `justwatch.genre_titles` | `justwatch-genre-titles` | `GET /justwatch/genre/titles` | `genre` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show}) | `ApiKeyAuth` | `JustwatchGenreTitlesResponse` |  |
| justwatch | `justwatch.genres` | `justwatch-genres` | `GET /justwatch/genres` | `language` (query String) | `ApiKeyAuth` | `JustwatchGenresResponse` |  |
| justwatch | `justwatch.monetization_titles` | `justwatch-monetization-titles` | `GET /justwatch/monetization/titles` | `monetization_type` (query String enum{FLATRATE, FREE, ADS, RENT, BUY} required)<br>`country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show}) | `ApiKeyAuth` | `JustwatchMonetizationTitlesResponse` |  |
| justwatch | `justwatch.new` | `justwatch-new` | `GET /justwatch/new` | `country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show}) | `ApiKeyAuth` | `JustwatchNewResponse` |  |
| justwatch | `justwatch.popular` | `justwatch-popular` | `GET /justwatch/popular` | `country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show})<br>`cursor` (query String) | `ApiKeyAuth` | `JustwatchPopularResponse` |  |
| justwatch | `justwatch.provider_titles` | `justwatch-provider-titles` | `GET /justwatch/provider/titles` | `provider` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`limit` (query i64)<br>`type` (query String enum{all, movie, show}) | `ApiKeyAuth` | `JustwatchProviderTitlesResponse` |  |
| justwatch | `justwatch.providers` | `justwatch-providers` | `GET /justwatch/providers` | `country` (query String) | `ApiKeyAuth` | `JustwatchProvidersResponse` |  |
| justwatch | `justwatch.search` | `justwatch-search` | `GET /justwatch/search` | `query` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `JustwatchSearchResponse` |  |
| justwatch | `justwatch.season_by_id` | `justwatch-season-by-id` | `GET /justwatch/season/by-id` | `id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchSeasonByIdResponse` |  |
| justwatch | `justwatch.season_episodes` | `justwatch-season-episodes` | `GET /justwatch/season/episodes` | `season_id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchSeasonEpisodesResponse` |  |
| justwatch | `justwatch.show_seasons` | `justwatch-show-seasons` | `GET /justwatch/show/seasons` | `show_id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchShowSeasonsResponse` |  |
| justwatch | `justwatch.title` | `justwatch-title` | `GET /justwatch/title` | `path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `JustwatchTitleResponse` |  |
| justwatch | `justwatch.title_analysis` | `justwatch-title-analysis` | `GET /justwatch/title/analysis` | `path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `JustwatchTitleAnalysisResponse` |  |
| justwatch | `justwatch.title_by_id` | `justwatch-title-by-id` | `GET /justwatch/title/by-id` | `id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchTitleByIdResponse` |  |
| justwatch | `justwatch.title_media` | `justwatch-title-media` | `GET /justwatch/title/media` | `id` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchTitleMediaResponse` |  |
| justwatch | `justwatch.title_offers` | `justwatch-title-offers` | `GET /justwatch/title/offers` | `id` (query String required)<br>`countries` (query String)<br>`language` (query String) | `ApiKeyAuth` | `JustwatchTitleOffersResponse` |  |
| justwatch | `justwatch.title_similar` | `justwatch-title-similar` | `GET /justwatch/title/similar` | `id` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `JustwatchTitleSimilarResponse` |  |
