import os

from crawlora_justwatch import JustWatchClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with JustWatchClient(api_key=api_key) as client:
    search = client.search(query='The Matrix', country='US', limit=3)
    print('search', search)
    providers = client.providers(country='US')
    print('providers', providers)
