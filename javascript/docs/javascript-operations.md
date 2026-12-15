# Crawlora JustWatch JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| justwatch | `justwatch.ageCertifications` | `justwatch-age-certifications` | `GET /justwatch/age-certifications` | `country` (query string) | `ApiKeyAuth` | `JustwatchAgeCertificationsResponse` |  |
| justwatch | `justwatch.discover` | `justwatch-discover` | `GET /justwatch/discover` | `country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show")<br>`genres` (query string)<br>`providers` (query string)<br>`production_countries` (query string)<br>`monetization_types` (query "FLATRATE" \| "FREE" \| "ADS" \| "RENT" \| "BUY")<br>`year_min` (query number)<br>`year_max` (query number) | `ApiKeyAuth` | `JustwatchDiscoverResponse` |  |
| justwatch | `justwatch.episodeById` | `justwatch-episode-by-id` | `GET /justwatch/episode/by-id` | `id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchEpisodeByIdResponse` |  |
| justwatch | `justwatch.episodeOffers` | `justwatch-episode-offers` | `GET /justwatch/episode/offers` | `id` (query string required)<br>`countries` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchEpisodeOffersResponse` |  |
| justwatch | `justwatch.genreTitles` | `justwatch-genre-titles` | `GET /justwatch/genre/titles` | `genre` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show") | `ApiKeyAuth` | `JustwatchGenreTitlesResponse` |  |
| justwatch | `justwatch.genres` | `justwatch-genres` | `GET /justwatch/genres` | `language` (query string) | `ApiKeyAuth` | `JustwatchGenresResponse` |  |
| justwatch | `justwatch.monetizationTitles` | `justwatch-monetization-titles` | `GET /justwatch/monetization/titles` | `monetization_type` (query "FLATRATE" \| "FREE" \| "ADS" \| "RENT" \| "BUY" required)<br>`country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show") | `ApiKeyAuth` | `JustwatchMonetizationTitlesResponse` |  |
| justwatch | `justwatch.new` | `justwatch-new` | `GET /justwatch/new` | `country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show") | `ApiKeyAuth` | `JustwatchNewResponse` |  |
| justwatch | `justwatch.popular` | `justwatch-popular` | `GET /justwatch/popular` | `country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show")<br>`cursor` (query string) | `ApiKeyAuth` | `JustwatchPopularResponse` |  |
| justwatch | `justwatch.providerTitles` | `justwatch-provider-titles` | `GET /justwatch/provider/titles` | `provider` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`limit` (query number)<br>`type` (query "all" \| "movie" \| "show") | `ApiKeyAuth` | `JustwatchProviderTitlesResponse` |  |
| justwatch | `justwatch.providers` | `justwatch-providers` | `GET /justwatch/providers` | `country` (query string) | `ApiKeyAuth` | `JustwatchProvidersResponse` |  |
| justwatch | `justwatch.search` | `justwatch-search` | `GET /justwatch/search` | `query` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `JustwatchSearchResponse` |  |
| justwatch | `justwatch.seasonById` | `justwatch-season-by-id` | `GET /justwatch/season/by-id` | `id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchSeasonByIdResponse` |  |
| justwatch | `justwatch.seasonEpisodes` | `justwatch-season-episodes` | `GET /justwatch/season/episodes` | `season_id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchSeasonEpisodesResponse` |  |
| justwatch | `justwatch.showSeasons` | `justwatch-show-seasons` | `GET /justwatch/show/seasons` | `show_id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchShowSeasonsResponse` |  |
| justwatch | `justwatch.title` | `justwatch-title` | `GET /justwatch/title` | `path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `JustwatchTitleResponse` |  |
| justwatch | `justwatch.titleAnalysis` | `justwatch-title-analysis` | `GET /justwatch/title/analysis` | `path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `JustwatchTitleAnalysisResponse` |  |
| justwatch | `justwatch.titleById` | `justwatch-title-by-id` | `GET /justwatch/title/by-id` | `id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchTitleByIdResponse` |  |
| justwatch | `justwatch.titleMedia` | `justwatch-title-media` | `GET /justwatch/title/media` | `id` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchTitleMediaResponse` |  |
| justwatch | `justwatch.titleOffers` | `justwatch-title-offers` | `GET /justwatch/title/offers` | `id` (query string required)<br>`countries` (query string)<br>`language` (query string) | `ApiKeyAuth` | `JustwatchTitleOffersResponse` |  |
| justwatch | `justwatch.titleSimilar` | `justwatch-title-similar` | `GET /justwatch/title/similar` | `id` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `JustwatchTitleSimilarResponse` |  |
