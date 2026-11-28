from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelXTrendLocationsResponseDoc = TypedDict('ModelXTrendLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXTrendLocations],
    'msg': NotRequired[str],
}, total=False)

ModelXTrendLocations = TypedDict('ModelXTrendLocations', {
    'count': NotRequired[int],
    'locations': NotRequired[list[ModelXTrendLocation]],
}, total=False)

ModelXTrendLocation = TypedDict('ModelXTrendLocation', {
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'name': NotRequired[str],
    'parent_woeid': NotRequired[int],
    'place_type': NotRequired[str],
    'woeid': NotRequired[int],
}, total=False)

ModelXTrendsResponseDoc = TypedDict('ModelXTrendsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXTrends],
    'msg': NotRequired[str],
}, total=False)

ModelXTrends = TypedDict('ModelXTrends', {
    'as_of': NotRequired[str],
    'count': NotRequired[int],
    'created_at': NotRequired[str],
    'location': NotRequired[ModelXTrendLocation],
    'trends': NotRequired[list[ModelXTrend]],
}, total=False)

ModelXTrend = TypedDict('ModelXTrend', {
    'name': NotRequired[str],
    'promoted': NotRequired[bool],
    'query': NotRequired[str],
    'tweet_volume': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelXTrendingResponseDoc = TypedDict('ModelXTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXTrending],
    'msg': NotRequired[str],
}, total=False)

ModelXTrending = TypedDict('ModelXTrending', {
    'count': NotRequired[int],
    'posts': NotRequired[list[ModelXPost]],
}, total=False)

ModelXPost = TypedDict('ModelXPost', {
    'author': NotRequired[ModelXUser],
    'created_at': NotRequired[str],
    'id': NotRequired[str],
    'metrics': NotRequired[ModelXMetrics],
    'quoted': NotRequired[ModelXPostQuote],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelXPostQuote = TypedDict('ModelXPostQuote', {
    'author': NotRequired[ModelXUser],
    'created_at': NotRequired[str],
    'id': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelXUser = TypedDict('ModelXUser', {
    'avatar_url': NotRequired[str],
    'banner_url': NotRequired[str],
    'id': NotRequired[str],
    'is_blue_verified': NotRequired[bool],
    'is_protected': NotRequired[bool],
    'name': NotRequired[str],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelXMetrics = TypedDict('ModelXMetrics', {
    'bookmarks': NotRequired[int],
    'likes': NotRequired[int],
    'replies': NotRequired[int],
    'reposts': NotRequired[int],
    'views': NotRequired[int],
}, total=False)

ModelXProfilePostsResponseDoc = TypedDict('ModelXProfilePostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXProfilePosts],
    'msg': NotRequired[str],
}, total=False)

ModelXProfilePosts = TypedDict('ModelXProfilePosts', {
    'count': NotRequired[int],
    'posts': NotRequired[list[ModelXPost]],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelXProfileHighlightsResponseDoc = TypedDict('ModelXProfileHighlightsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXProfileHighlights],
    'msg': NotRequired[str],
}, total=False)

ModelXProfileHighlights = TypedDict('ModelXProfileHighlights', {
    'count': NotRequired[int],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'posts': NotRequired[list[ModelXPost]],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelXProfileResponseDoc = TypedDict('ModelXProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXProfile],
    'msg': NotRequired[str],
}, total=False)

ModelXProfile = TypedDict('ModelXProfile', {
    'affiliate_label': NotRequired[str],
    'avatar_url': NotRequired[str],
    'banner_url': NotRequired[str],
    'bio_urls': NotRequired[list[str]],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'email': NotRequired[str],
    'external_url': NotRequired[str],
    'id': NotRequired[str],
    'is_blue_verified': NotRequired[bool],
    'is_default_profile_image': NotRequired[bool],
    'is_protected': NotRequired[bool],
    'is_unavailable': NotRequired[bool],
    'location': NotRequired[str],
    'metrics': NotRequired[ModelXProfileMetrics],
    'name': NotRequired[str],
    'url': NotRequired[str],
    'username': NotRequired[str],
    'verified_type': NotRequired[str],
}, total=False)

ModelXProfileMetrics = TypedDict('ModelXProfileMetrics', {
    'followers': NotRequired[int],
    'following': NotRequired[int],
    'likes': NotRequired[int],
    'listed': NotRequired[int],
    'media': NotRequired[int],
    'posts': NotRequired[int],
}, total=False)

ModelXPostDetailResponseDoc = TypedDict('ModelXPostDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXPostDetail],
    'msg': NotRequired[str],
}, total=False)

ModelXPostDetail = TypedDict('ModelXPostDetail', {
    'author': NotRequired[ModelXUser],
    'created_at': NotRequired[str],
    'hashtags': NotRequired[list[str]],
    'id': NotRequired[str],
    'in_reply_to_post_id': NotRequired[str],
    'in_reply_to_username': NotRequired[str],
    'is_reply': NotRequired[bool],
    'lang': NotRequired[str],
    'media': NotRequired[list[ModelXPostMedia]],
    'mentions': NotRequired[list[str]],
    'metrics': NotRequired[ModelXPostDetailMetrics],
    'possibly_sensitive': NotRequired[bool],
    'quoted': NotRequired[ModelXPostQuote],
    'text': NotRequired[str],
    'url': NotRequired[str],
    'urls': NotRequired[list[str]],
}, total=False)

ModelXPostDetailMetrics = TypedDict('ModelXPostDetailMetrics', {
    'bookmarks': NotRequired[int],
    'likes': NotRequired[int],
    'quotes': NotRequired[int],
    'replies': NotRequired[int],
    'reposts': NotRequired[int],
    'views': NotRequired[int],
}, total=False)

ModelXPostMedia = TypedDict('ModelXPostMedia', {
    'alt_text': NotRequired[str],
    'duration_ms': NotRequired[int],
    'height': NotRequired[int],
    'media_url': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'video_url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelXPostResponseDoc = TypedDict('ModelXPostResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXPost],
    'msg': NotRequired[str],
}, total=False)

XPostResponse = ModelXPostResponseDoc
XPostParams = TypedDict('XPostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'username': NotRequired[str],
}, total=False)

XPostDetailResponse = ModelXPostDetailResponseDoc
XPostDetailParams = TypedDict('XPostDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

XProfileResponse = ModelXProfileResponseDoc
XProfileParams = TypedDict('XProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

XProfileHighlightsResponse = ModelXProfileHighlightsResponseDoc
XProfileHighlightsParams = TypedDict('XProfileHighlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

XProfilePostsResponse = ModelXProfilePostsResponseDoc
XProfilePostsParams = TypedDict('XProfilePostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'limit': NotRequired[int],
}, total=False)

XTrendingResponse = ModelXTrendingResponseDoc
XTrendingParams = TypedDict('XTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

XTrendsResponse = ModelXTrendsResponseDoc
XTrendsParams = TypedDict('XTrendsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'woeid': NotRequired[int],
}, total=False)

XTrendsLocationsResponse = ModelXTrendLocationsResponseDoc
XTrendsLocationsParams = TypedDict('XTrendsLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': NotRequired[float],
    'long': NotRequired[float],
}, total=False)

class XGroup:
    @overload
    def post(self, **params: Unpack[XPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[XPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[XPostDefaultParams]) -> XPostResponse: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailStreamParams]) -> BinaryIO: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailTextResponseParams]) -> str: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailDefaultParams]) -> XPostDetailResponse: ...
    @overload
    def profile(self, **params: Unpack[XProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[XProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[XProfileDefaultParams]) -> XProfileResponse: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsTextResponseParams]) -> str: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsDefaultParams]) -> XProfileHighlightsResponse: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsTextResponseParams]) -> str: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsDefaultParams]) -> XProfilePostsResponse: ...
    @overload
    def trending(self, **params: Unpack[XTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[XTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[XTrendingDefaultParams]) -> XTrendingResponse: ...
    @overload
    def trends(self, **params: Unpack[XTrendsStreamParams]) -> BinaryIO: ...
    @overload
    def trends(self, **params: Unpack[XTrendsTextResponseParams]) -> str: ...
    @overload
    def trends(self, **params: Unpack[XTrendsDefaultParams]) -> XTrendsResponse: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsTextResponseParams]) -> str: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsDefaultParams]) -> XTrendsLocationsResponse: ...

OperationId = Literal[
    'x-post',
    'x-post-detail',
    'x-profile',
    'x-profile-highlights',
    'x-profile-posts',
    'x-trending',
    'x-trends',
    'x-trends-locations',
]

class CrawloraClient:
    x: XGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-post'],
        params: XPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XPostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-post-detail'],
        params: XPostDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XPostDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-profile'],
        params: XProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-profile-highlights'],
        params: XProfileHighlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfileHighlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-profile-posts'],
        params: XProfilePostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfilePostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-trending'],
        params: XTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-trends'],
        params: XTrendsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['x-trends-locations'],
        params: XTrendsLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendsLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-post'],
        params: XPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XPostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-post-detail'],
        params: XPostDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XPostDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-profile'],
        params: XProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-profile-highlights'],
        params: XProfileHighlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfileHighlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-profile-posts'],
        params: XProfilePostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XProfilePostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-trending'],
        params: XTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-trends'],
        params: XTrendsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['x-trends-locations'],
        params: XTrendsLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XTrendsLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class XClient(CrawloraClient):
    def __enter__(self) -> XClient: ...
    @overload
    def post(self, **params: Unpack[XPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[XPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[XPostDefaultParams]) -> XPostResponse: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailStreamParams]) -> BinaryIO: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailTextResponseParams]) -> str: ...
    @overload
    def post_detail(self, **params: Unpack[XPostDetailDefaultParams]) -> XPostDetailResponse: ...
    @overload
    def profile(self, **params: Unpack[XProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[XProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[XProfileDefaultParams]) -> XProfileResponse: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsTextResponseParams]) -> str: ...
    @overload
    def profile_highlights(self, **params: Unpack[XProfileHighlightsDefaultParams]) -> XProfileHighlightsResponse: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsTextResponseParams]) -> str: ...
    @overload
    def profile_posts(self, **params: Unpack[XProfilePostsDefaultParams]) -> XProfilePostsResponse: ...
    @overload
    def trending(self, **params: Unpack[XTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[XTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[XTrendingDefaultParams]) -> XTrendingResponse: ...
    @overload
    def trends(self, **params: Unpack[XTrendsStreamParams]) -> BinaryIO: ...
    @overload
    def trends(self, **params: Unpack[XTrendsTextResponseParams]) -> str: ...
    @overload
    def trends(self, **params: Unpack[XTrendsDefaultParams]) -> XTrendsResponse: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsTextResponseParams]) -> str: ...
    @overload
    def trends_locations(self, **params: Unpack[XTrendsLocationsDefaultParams]) -> XTrendsLocationsResponse: ...

class AsyncXClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncXClient: ...
    x: _AsyncXGroup
    @overload
    async def post(self, **params: Unpack[XPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[XPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[XPostDefaultParams]) -> XPostResponse: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailTextResponseParams]) -> str: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailDefaultParams]) -> XPostDetailResponse: ...
    @overload
    async def profile(self, **params: Unpack[XProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[XProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[XProfileDefaultParams]) -> XProfileResponse: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsTextResponseParams]) -> str: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsDefaultParams]) -> XProfileHighlightsResponse: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsTextResponseParams]) -> str: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsDefaultParams]) -> XProfilePostsResponse: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingDefaultParams]) -> XTrendingResponse: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsTextResponseParams]) -> str: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsDefaultParams]) -> XTrendsResponse: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsTextResponseParams]) -> str: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsDefaultParams]) -> XTrendsLocationsResponse: ...

class _AsyncXGroup:
    @overload
    async def post(self, **params: Unpack[XPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[XPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[XPostDefaultParams]) -> XPostResponse: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailTextResponseParams]) -> str: ...
    @overload
    async def post_detail(self, **params: Unpack[XPostDetailDefaultParams]) -> XPostDetailResponse: ...
    @overload
    async def profile(self, **params: Unpack[XProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[XProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[XProfileDefaultParams]) -> XProfileResponse: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsTextResponseParams]) -> str: ...
    @overload
    async def profile_highlights(self, **params: Unpack[XProfileHighlightsDefaultParams]) -> XProfileHighlightsResponse: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsStreamParams]) -> BinaryIO: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsTextResponseParams]) -> str: ...
    @overload
    async def profile_posts(self, **params: Unpack[XProfilePostsDefaultParams]) -> XProfilePostsResponse: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[XTrendingDefaultParams]) -> XTrendingResponse: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsTextResponseParams]) -> str: ...
    @overload
    async def trends(self, **params: Unpack[XTrendsDefaultParams]) -> XTrendsResponse: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsTextResponseParams]) -> str: ...
    @overload
    async def trends_locations(self, **params: Unpack[XTrendsLocationsDefaultParams]) -> XTrendsLocationsResponse: ...

XPostDefaultParams = TypedDict('XPostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'username': NotRequired[str],
}, total=False)

XPostTextResponseParams = TypedDict('XPostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'username': NotRequired[str],
}, total=False)

XPostStreamParams = TypedDict('XPostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'username': NotRequired[str],
}, total=False)

XPostDetailDefaultParams = TypedDict('XPostDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

XPostDetailTextResponseParams = TypedDict('XPostDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

XPostDetailStreamParams = TypedDict('XPostDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

XProfileDefaultParams = TypedDict('XProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

XProfileTextResponseParams = TypedDict('XProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

XProfileStreamParams = TypedDict('XProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

XProfileHighlightsDefaultParams = TypedDict('XProfileHighlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

XProfileHighlightsTextResponseParams = TypedDict('XProfileHighlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

XProfileHighlightsStreamParams = TypedDict('XProfileHighlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

XProfilePostsDefaultParams = TypedDict('XProfilePostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'limit': NotRequired[int],
}, total=False)

XProfilePostsTextResponseParams = TypedDict('XProfilePostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'limit': NotRequired[int],
}, total=False)

XProfilePostsStreamParams = TypedDict('XProfilePostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'limit': NotRequired[int],
}, total=False)

XTrendingDefaultParams = TypedDict('XTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

XTrendingTextResponseParams = TypedDict('XTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

XTrendingStreamParams = TypedDict('XTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

XTrendsDefaultParams = TypedDict('XTrendsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'woeid': NotRequired[int],
}, total=False)

XTrendsTextResponseParams = TypedDict('XTrendsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'woeid': NotRequired[int],
}, total=False)

XTrendsStreamParams = TypedDict('XTrendsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'woeid': NotRequired[int],
}, total=False)

XTrendsLocationsDefaultParams = TypedDict('XTrendsLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': NotRequired[float],
    'long': NotRequired[float],
}, total=False)

XTrendsLocationsTextResponseParams = TypedDict('XTrendsLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': NotRequired[float],
    'long': NotRequired[float],
}, total=False)

XTrendsLocationsStreamParams = TypedDict('XTrendsLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': NotRequired[float],
    'long': NotRequired[float],
}, total=False)
