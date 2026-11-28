# X API endpoint reference and client usage

This reference lists all 8 public X API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/x`, `crawlora-x`, and `crawlora-x` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape X locally; Crawlora is independent from and not endorsed by X or its owners.

The package tracks the public API contract revision `sha256:cef9954c8e714f1fc0ae5c08ebb1e6945cd5bed1f682d5e83bbdf71b87dff13b` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `x`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `post` | `post` | `x.post` | `GET /x/post/{id}` | `id` (path, required), `username` (query, optional) | Retrieve an X post |
| `postDetail` | `post_detail` | `x.post_detail` | `GET /x/post/{id}/detail` | `id` (path, required) | Retrieve full public X post detail |
| `profile` | `profile` | `x.profile` | `GET /x/profile/{username}` | `username` (path, required) | Retrieve an X profile |
| `profileHighlights` | `profile_highlights` | `x.profile_highlights` | `GET /x/profile/{username}/highlights` | `username` (path, required), `limit` (query, optional), `cursor` (query, optional) | List public X profile highlights |
| `profilePosts` | `profile_posts` | `x.profile_posts` | `GET /x/profile/{username}/posts` | `username` (path, required), `limit` (query, optional) | List public X profile posts |
| `trending` | `trending` | `x.trending` | `GET /x/trending` | — | List public X trending posts |
| `trends` | `trends` | `x.trends` | `GET /x/trends` | `woeid` (query, optional) | List X trending topics for a location |
| `trendsLocations` | `trends_locations` | `x.trends_locations` | `GET /x/trends/locations` | `lat` (query, optional), `long` (query, optional) | List or resolve X trends locations |

## Client forms

- JavaScript: import `XClient` (also exported as `Client`) from `@crawlora-org/x`; use `new XClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `XClient` (also exported as `Client`) from `crawlora_x`; use `with XClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncXClient`, used with `async with` and `await`.
- Rust: add `crawlora-x` with Cargo; import `Client` and the generated operation parameter struct, then call `client.x.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-x/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
