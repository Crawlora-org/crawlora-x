# crawlora-x — X API client for Python

Python client for Crawlora's hosted X API. It exposes 8 API endpoints covering post search and details, profile information, highlights, and public timeline data. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-homepage); the package does not run a browser or scrape
X locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
X or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-pricing)

## Install

```sh
python -m pip install crawlora-x
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_x import XClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with XClient(api_key=api_key) as client:
    result_1 = client.trending()
    print(result_1)
    result_2 = client.post(id='1234567890')
    print(result_2)
```

The package also exports `Client` as an alias for `XClient`. Operation
methods are available directly in snake_case and through the `x`
group. The async package client is `AsyncXClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-x/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_x import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.trending()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-x/blob/main/examples/python.py) for a complete usage example.

## Supported X API endpoints

This package exposes every route below through direct snake_case methods and the `x` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
