# @crawlora-org/x — X API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted X API.
It exposes 8 API endpoints for post search and details, profile information, highlights, and public timeline data through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-homepage). It does not run a browser or scrape X locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by X or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-pricing)

## Install

```sh
npm install @crawlora-org/x
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=x-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { XClient } from "@crawlora-org/x";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new XClient({ apiKey });
const result1 = await client.trending({});
console.log(result1);
const result2 = await client.post({ id: "1234567890" });
console.log(result2);
```

The client also exports `Client` as an alias for `XClient`. Operation
methods are available directly in camelCase and through the `x`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-x/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported X API endpoints

This package exposes each route below as a direct method and through the `x` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-x/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
