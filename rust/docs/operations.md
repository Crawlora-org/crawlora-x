# Crawlora X Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x | `x.post` | `x-post` | `GET /x/post/{id}` | `id` (path String required)<br>`username` (query String) | `ApiKeyAuth` | `XPostResponse` |  |
| x | `x.post_detail` | `x-post-detail` | `GET /x/post/{id}/detail` | `id` (path String required) | `ApiKeyAuth` | `XPostDetailResponse` |  |
| x | `x.profile` | `x-profile` | `GET /x/profile/{username}` | `username` (path String required) | `ApiKeyAuth` | `XProfileResponse` |  |
| x | `x.profile_highlights` | `x-profile-highlights` | `GET /x/profile/{username}/highlights` | `username` (path String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `XProfileHighlightsResponse` |  |
| x | `x.profile_posts` | `x-profile-posts` | `GET /x/profile/{username}/posts` | `username` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `XProfilePostsResponse` |  |
| x | `x.trending` | `x-trending` | `GET /x/trending` | none | `ApiKeyAuth` | `XTrendingResponse` |  |
| x | `x.trends` | `x-trends` | `GET /x/trends` | `woeid` (query i64) | `ApiKeyAuth` | `XTrendsResponse` |  |
| x | `x.trends_locations` | `x-trends-locations` | `GET /x/trends/locations` | `lat` (query f64)<br>`long` (query f64) | `ApiKeyAuth` | `XTrendsLocationsResponse` |  |
