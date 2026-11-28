# Crawlora X JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x | `x.post` | `x-post` | `GET /x/post/{id}` | `id` (path string required)<br>`username` (query string) | `ApiKeyAuth` | `XPostResponse` |  |
| x | `x.postDetail` | `x-post-detail` | `GET /x/post/{id}/detail` | `id` (path string required) | `ApiKeyAuth` | `XPostDetailResponse` |  |
| x | `x.profile` | `x-profile` | `GET /x/profile/{username}` | `username` (path string required) | `ApiKeyAuth` | `XProfileResponse` |  |
| x | `x.profileHighlights` | `x-profile-highlights` | `GET /x/profile/{username}/highlights` | `username` (path string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `XProfileHighlightsResponse` |  |
| x | `x.profilePosts` | `x-profile-posts` | `GET /x/profile/{username}/posts` | `username` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `XProfilePostsResponse` |  |
| x | `x.trending` | `x-trending` | `GET /x/trending` | none | `ApiKeyAuth` | `XTrendingResponse` |  |
| x | `x.trends` | `x-trends` | `GET /x/trends` | `woeid` (query number) | `ApiKeyAuth` | `XTrendsResponse` |  |
| x | `x.trendsLocations` | `x-trends-locations` | `GET /x/trends/locations` | `lat` (query number)<br>`long` (query number) | `ApiKeyAuth` | `XTrendsLocationsResponse` |  |
