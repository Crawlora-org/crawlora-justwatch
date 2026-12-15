# crawlora-justwatch — JustWatch API client for Python

Python client for Crawlora's hosted JustWatch API. It exposes 21 API endpoints covering streaming availability, title discovery, episodes, country-specific offers, and providers. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-homepage); the package does not run a browser or scrape
JustWatch locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
JustWatch or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-pricing)

## Install

```sh
python -m pip install crawlora-justwatch
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_justwatch import JustWatchClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with JustWatchClient(api_key=api_key) as client:
    result_1 = client.search(query='The Matrix', country='US', limit=3)
    print(result_1)
    result_2 = client.providers(country='US')
    print(result_2)
```

The package also exports `Client` as an alias for `JustWatchClient`. Operation
methods are available directly in snake_case and through the `justwatch`
group. The async package client is `AsyncJustWatchClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_justwatch import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='The Matrix', country='US', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/examples/python.py) for a complete usage example.

## Supported JustWatch API endpoints

This package exposes every route below through direct snake_case methods and the `justwatch` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-justwatch/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
