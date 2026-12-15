# @crawlora-org/justwatch — JustWatch API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted JustWatch API.
It exposes 21 API endpoints for streaming availability, title discovery, episodes, country-specific offers, and providers through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-homepage). It does not run a browser or scrape JustWatch locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by JustWatch or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-pricing)

## Install

```sh
npm install @crawlora-org/justwatch
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { JustWatchClient } from "@crawlora-org/justwatch";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new JustWatchClient({ apiKey });
const result1 = await client.search({ query: "The Matrix", country: "US", limit: 3 });
console.log(result1);
const result2 = await client.providers({ country: "US" });
console.log(result2);
```

The client also exports `Client` as an alias for `JustWatchClient`. Operation
methods are available directly in camelCase and through the `justwatch`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported JustWatch API endpoints

This package exposes each route below as a direct method and through the `justwatch` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
