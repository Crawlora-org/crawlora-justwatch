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

ModelJustwatchSimilarTitlesResponseDoc = TypedDict('ModelJustwatchSimilarTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchSimilarTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchSimilarTitlesResponse = TypedDict('ModelJustwatchSimilarTitlesResponse', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
}, total=False)

ModelJustwatchSearchTitle = TypedDict('ModelJustwatchSearchTitle', {
    'id': NotRequired[str],
    'object_id': NotRequired[int],
    'object_type': NotRequired[str],
    'offers': NotRequired[list[ModelJustwatchOffer]],
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'production_countries': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelJustwatchOffer = TypedDict('ModelJustwatchOffer', {
    'availability': NotRequired[str],
    'category': NotRequired[str],
    'currency': NotRequired[str],
    'monetization_type': NotRequired[str],
    'presentation_type': NotRequired[str],
    'price': NotRequired[float],
    'provider': NotRequired[str],
    'provider_id': NotRequired[int],
    'provider_short': NotRequired[str],
    'provider_technical': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelJustwatchTitleOffersResponseDoc = TypedDict('ModelJustwatchTitleOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchTitleOffersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchTitleOffersResponse = TypedDict('ModelJustwatchTitleOffersResponse', {
    'countries': NotRequired[list[ModelJustwatchTitleCountryOffers]],
    'id': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

ModelJustwatchTitleCountryOffers = TypedDict('ModelJustwatchTitleCountryOffers', {
    'country': NotRequired[str],
    'offers': NotRequired[list[ModelJustwatchOffer]],
    'title': NotRequired[ModelJustwatchTitleResponse],
}, total=False)

ModelJustwatchTitleResponse = TypedDict('ModelJustwatchTitleResponse', {
    'content_rating': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'object_id': NotRequired[int],
    'object_type': NotRequired[str],
    'offers': NotRequired[list[ModelJustwatchOffer]],
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'release_date': NotRequired[str],
    'runtime': NotRequired[str],
    'scoring': NotRequired[ModelJustwatchScoring],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelJustwatchScoring = TypedDict('ModelJustwatchScoring', {
    'best_rating': NotRequired[str],
    'certified_fresh': NotRequired[bool],
    'imdb_score': NotRequired[float],
    'imdb_votes': NotRequired[int],
    'justwatch_rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'tmdb_popularity': NotRequired[float],
    'tmdb_score': NotRequired[float],
    'tomato_meter': NotRequired[int],
}, total=False)

ModelJustwatchTitleMediaResponseDoc = TypedDict('ModelJustwatchTitleMediaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchTitleMediaResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchTitleMediaResponse = TypedDict('ModelJustwatchTitleMediaResponse', {
    'backdrops': NotRequired[list[ModelJustwatchBackdrop]],
    'clips': NotRequired[list[ModelJustwatchClip]],
    'country': NotRequired[str],
    'credits': NotRequired[list[ModelJustwatchCredit]],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelJustwatchCredit = TypedDict('ModelJustwatchCredit', {
    'character_name': NotRequired[str],
    'name': NotRequired[str],
    'person_id': NotRequired[int],
    'role': NotRequired[str],
}, total=False)

ModelJustwatchClip = TypedDict('ModelJustwatchClip', {
    'external_id': NotRequired[str],
    'provider': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelJustwatchBackdrop = TypedDict('ModelJustwatchBackdrop', {
    'url': NotRequired[str],
}, total=False)

ModelJustwatchTitleResponseDoc = TypedDict('ModelJustwatchTitleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchTitleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchAnalysisResponseDoc = TypedDict('ModelJustwatchAnalysisResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchAnalysisResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchAnalysisResponse = TypedDict('ModelJustwatchAnalysisResponse', {
    'summary': NotRequired[ModelJustwatchAnalysisSummary],
    'title': NotRequired[ModelJustwatchTitleResponse],
}, total=False)

ModelJustwatchAnalysisSummary = TypedDict('ModelJustwatchAnalysisSummary', {
    'available': NotRequired[bool],
    'best_buy': NotRequired[ModelJustwatchOffer],
    'best_free': NotRequired[ModelJustwatchOffer],
    'best_rent': NotRequired[ModelJustwatchOffer],
    'best_subscription': NotRequired[ModelJustwatchOffer],
    'format_counts': NotRequired[dict[str, int]],
    'monetization_counts': NotRequired[dict[str, int]],
    'price_ranges': NotRequired[dict[str, ModelJustwatchPriceRange]],
    'provider_count': NotRequired[int],
    'total_offers': NotRequired[int],
}, total=False)

ModelJustwatchPriceRange = TypedDict('ModelJustwatchPriceRange', {
    'currency': NotRequired[str],
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelJustwatchShowSeasonsResponseDoc = TypedDict('ModelJustwatchShowSeasonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchShowSeasonsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchShowSeasonsResponse = TypedDict('ModelJustwatchShowSeasonsResponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'seasons': NotRequired[list[ModelJustwatchSeasonSummary]],
    'show': NotRequired[ModelJustwatchTitleResponse],
}, total=False)

ModelJustwatchSeasonSummary = TypedDict('ModelJustwatchSeasonSummary', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'object_id': NotRequired[int],
    'object_type': NotRequired[str],
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'season_number': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelJustwatchSeasonEpisodesResponseDoc = TypedDict('ModelJustwatchSeasonEpisodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchSeasonEpisodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchSeasonEpisodesResponse = TypedDict('ModelJustwatchSeasonEpisodesResponse', {
    'country': NotRequired[str],
    'episodes': NotRequired[list[ModelJustwatchEpisodeSummary]],
    'language': NotRequired[str],
    'season': NotRequired[ModelJustwatchSeasonSummary],
}, total=False)

ModelJustwatchEpisodeSummary = TypedDict('ModelJustwatchEpisodeSummary', {
    'description': NotRequired[str],
    'episode_number': NotRequired[int],
    'id': NotRequired[str],
    'object_id': NotRequired[int],
    'object_type': NotRequired[str],
    'offers': NotRequired[list[ModelJustwatchOffer]],
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelJustwatchSeasonByIdresponseDoc = TypedDict('ModelJustwatchSeasonByIdresponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchSeasonByIdresponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchSeasonByIdresponse = TypedDict('ModelJustwatchSeasonByIdresponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'season': NotRequired[ModelJustwatchSeasonSummary],
}, total=False)

ModelJustwatchSearchResponseDoc = TypedDict('ModelJustwatchSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchSearchResponse = TypedDict('ModelJustwatchSearchResponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
}, total=False)

ModelJustwatchProvidersResponseDoc = TypedDict('ModelJustwatchProvidersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchProvidersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchProvidersResponse = TypedDict('ModelJustwatchProvidersResponse', {
    'country': NotRequired[str],
    'providers': NotRequired[list[ModelJustwatchProvider]],
}, total=False)

ModelJustwatchProvider = TypedDict('ModelJustwatchProvider', {
    'clear_name': NotRequired[str],
    'icon_url': NotRequired[str],
    'id': NotRequired[int],
    'short_name': NotRequired[str],
    'technical_name': NotRequired[str],
}, total=False)

ModelJustwatchProviderTitlesResponseDoc = TypedDict('ModelJustwatchProviderTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchProviderTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchProviderTitlesResponse = TypedDict('ModelJustwatchProviderTitlesResponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'provider': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
}, total=False)

ModelJustwatchPopularResponseDoc = TypedDict('ModelJustwatchPopularResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchPopularResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchPopularResponse = TypedDict('ModelJustwatchPopularResponse', {
    'country': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'language': NotRequired[str],
    'next_cursor': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
}, total=False)

ModelJustwatchNewTitlesResponseDoc = TypedDict('ModelJustwatchNewTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchNewTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchNewTitlesResponse = TypedDict('ModelJustwatchNewTitlesResponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
}, total=False)

ModelJustwatchMonetizationTitlesResponseDoc = TypedDict('ModelJustwatchMonetizationTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchMonetizationTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchMonetizationTitlesResponse = TypedDict('ModelJustwatchMonetizationTitlesResponse', {
    'country': NotRequired[str],
    'language': NotRequired[str],
    'monetization_type': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
}, total=False)

ModelJustwatchGenresResponseDoc = TypedDict('ModelJustwatchGenresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchGenresResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchGenresResponse = TypedDict('ModelJustwatchGenresResponse', {
    'genres': NotRequired[list[ModelJustwatchGenre]],
    'language': NotRequired[str],
}, total=False)

ModelJustwatchGenre = TypedDict('ModelJustwatchGenre', {
    'short_name': NotRequired[str],
    'translation': NotRequired[str],
}, total=False)

ModelJustwatchGenreTitlesResponseDoc = TypedDict('ModelJustwatchGenreTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchGenreTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchGenreTitlesResponse = TypedDict('ModelJustwatchGenreTitlesResponse', {
    'country': NotRequired[str],
    'genre': NotRequired[str],
    'language': NotRequired[str],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
}, total=False)

ModelJustwatchEpisodeOffersResponseDoc = TypedDict('ModelJustwatchEpisodeOffersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchEpisodeOffersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchEpisodeOffersResponse = TypedDict('ModelJustwatchEpisodeOffersResponse', {
    'countries': NotRequired[list[ModelJustwatchEpisodeCountryOffers]],
    'id': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

ModelJustwatchEpisodeCountryOffers = TypedDict('ModelJustwatchEpisodeCountryOffers', {
    'country': NotRequired[str],
    'episode': NotRequired[ModelJustwatchEpisodeSummary],
    'offers': NotRequired[list[ModelJustwatchOffer]],
}, total=False)

ModelJustwatchEpisodeByIdresponseDoc = TypedDict('ModelJustwatchEpisodeByIdresponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchEpisodeByIdresponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchEpisodeByIdresponse = TypedDict('ModelJustwatchEpisodeByIdresponse', {
    'country': NotRequired[str],
    'episode': NotRequired[ModelJustwatchEpisodeSummary],
    'language': NotRequired[str],
}, total=False)

ModelJustwatchDiscoverResponseDoc = TypedDict('ModelJustwatchDiscoverResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchDiscoverResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchDiscoverResponse = TypedDict('ModelJustwatchDiscoverResponse', {
    'country': NotRequired[str],
    'genres': NotRequired[list[str]],
    'language': NotRequired[str],
    'monetization_types': NotRequired[list[str]],
    'production_countries': NotRequired[list[str]],
    'providers': NotRequired[list[str]],
    'results': NotRequired[list[ModelJustwatchSearchTitle]],
    'type': NotRequired[str],
    'year_max': NotRequired[int],
    'year_min': NotRequired[int],
}, total=False)

ModelJustwatchAgeCertificationsResponseDoc = TypedDict('ModelJustwatchAgeCertificationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJustwatchAgeCertificationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJustwatchAgeCertificationsResponse = TypedDict('ModelJustwatchAgeCertificationsResponse', {
    'age_certifications': NotRequired[list[ModelJustwatchAgeCertification]],
    'country': NotRequired[str],
}, total=False)

ModelJustwatchAgeCertification = TypedDict('ModelJustwatchAgeCertification', {
    'technical_name': NotRequired[str],
}, total=False)

JustwatchAgeCertificationsResponse = ModelJustwatchAgeCertificationsResponseDoc
JustwatchAgeCertificationsParams = TypedDict('JustwatchAgeCertificationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

JustwatchDiscoverResponse = ModelJustwatchDiscoverResponseDoc
JustwatchDiscoverParams = TypedDict('JustwatchDiscoverParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'genres': NotRequired[str],
    'providers': NotRequired[str],
    'production_countries': NotRequired[str],
    'monetization_types': NotRequired[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
}, total=False)

JustwatchEpisodeByIdResponse = ModelJustwatchEpisodeByIdresponseDoc
JustwatchEpisodeByIdParams = TypedDict('JustwatchEpisodeByIdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeOffersResponse = ModelJustwatchEpisodeOffersResponseDoc
JustwatchEpisodeOffersParams = TypedDict('JustwatchEpisodeOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchGenreTitlesResponse = ModelJustwatchGenreTitlesResponseDoc
JustwatchGenreTitlesParams = TypedDict('JustwatchGenreTitlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'genre': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchGenresResponse = ModelJustwatchGenresResponseDoc
JustwatchGenresParams = TypedDict('JustwatchGenresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[str],
}, total=False)

JustwatchMonetizationTitlesResponse = ModelJustwatchMonetizationTitlesResponseDoc
JustwatchMonetizationTitlesParams = TypedDict('JustwatchMonetizationTitlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'monetization_type': Required[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchNewResponse = ModelJustwatchNewTitlesResponseDoc
JustwatchNewParams = TypedDict('JustwatchNewParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchPopularResponse = ModelJustwatchPopularResponseDoc
JustwatchPopularParams = TypedDict('JustwatchPopularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'cursor': NotRequired[str],
}, total=False)

JustwatchProviderTitlesResponse = ModelJustwatchProviderTitlesResponseDoc
JustwatchProviderTitlesParams = TypedDict('JustwatchProviderTitlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'provider': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchProvidersResponse = ModelJustwatchProvidersResponseDoc
JustwatchProvidersParams = TypedDict('JustwatchProvidersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

JustwatchSearchResponse = ModelJustwatchSearchResponseDoc
JustwatchSearchParams = TypedDict('JustwatchSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchSeasonByIdResponse = ModelJustwatchSeasonByIdresponseDoc
JustwatchSeasonByIdParams = TypedDict('JustwatchSeasonByIdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonEpisodesResponse = ModelJustwatchSeasonEpisodesResponseDoc
JustwatchSeasonEpisodesParams = TypedDict('JustwatchSeasonEpisodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchShowSeasonsResponse = ModelJustwatchShowSeasonsResponseDoc
JustwatchShowSeasonsParams = TypedDict('JustwatchShowSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'show_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleResponse = ModelJustwatchTitleResponseDoc
JustwatchTitleParams = TypedDict('JustwatchTitleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleAnalysisResponse = ModelJustwatchAnalysisResponseDoc
JustwatchTitleAnalysisParams = TypedDict('JustwatchTitleAnalysisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleByIdResponse = ModelJustwatchTitleResponseDoc
JustwatchTitleByIdParams = TypedDict('JustwatchTitleByIdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleMediaResponse = ModelJustwatchTitleMediaResponseDoc
JustwatchTitleMediaParams = TypedDict('JustwatchTitleMediaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleOffersResponse = ModelJustwatchTitleOffersResponseDoc
JustwatchTitleOffersParams = TypedDict('JustwatchTitleOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleSimilarResponse = ModelJustwatchSimilarTitlesResponseDoc
JustwatchTitleSimilarParams = TypedDict('JustwatchTitleSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

class JustwatchGroup:
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsStreamParams]) -> BinaryIO: ...
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsTextResponseParams]) -> str: ...
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsDefaultParams]) -> JustwatchAgeCertificationsResponse: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverTextResponseParams]) -> str: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverDefaultParams]) -> JustwatchDiscoverResponse: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdStreamParams]) -> BinaryIO: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdTextResponseParams]) -> str: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdDefaultParams]) -> JustwatchEpisodeByIdResponse: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersStreamParams]) -> BinaryIO: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersTextResponseParams]) -> str: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersDefaultParams]) -> JustwatchEpisodeOffersResponse: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesTextResponseParams]) -> str: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesDefaultParams]) -> JustwatchGenreTitlesResponse: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresDefaultParams]) -> JustwatchGenresResponse: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesTextResponseParams]) -> str: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesDefaultParams]) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewStreamParams]) -> BinaryIO: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewTextResponseParams]) -> str: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewDefaultParams]) -> JustwatchNewResponse: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularDefaultParams]) -> JustwatchPopularResponse: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesTextResponseParams]) -> str: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesDefaultParams]) -> JustwatchProviderTitlesResponse: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersStreamParams]) -> BinaryIO: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersTextResponseParams]) -> str: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersDefaultParams]) -> JustwatchProvidersResponse: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchDefaultParams]) -> JustwatchSearchResponse: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdStreamParams]) -> BinaryIO: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdTextResponseParams]) -> str: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdDefaultParams]) -> JustwatchSeasonByIdResponse: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesTextResponseParams]) -> str: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesDefaultParams]) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsTextResponseParams]) -> str: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsDefaultParams]) -> JustwatchShowSeasonsResponse: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleDefaultParams]) -> JustwatchTitleResponse: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisTextResponseParams]) -> str: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisDefaultParams]) -> JustwatchTitleAnalysisResponse: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdStreamParams]) -> BinaryIO: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdTextResponseParams]) -> str: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdDefaultParams]) -> JustwatchTitleByIdResponse: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaStreamParams]) -> BinaryIO: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaTextResponseParams]) -> str: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaDefaultParams]) -> JustwatchTitleMediaResponse: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersStreamParams]) -> BinaryIO: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersTextResponseParams]) -> str: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersDefaultParams]) -> JustwatchTitleOffersResponse: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarTextResponseParams]) -> str: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarDefaultParams]) -> JustwatchTitleSimilarResponse: ...

OperationId = Literal[
    'justwatch-age-certifications',
    'justwatch-discover',
    'justwatch-episode-by-id',
    'justwatch-episode-offers',
    'justwatch-genre-titles',
    'justwatch-genres',
    'justwatch-monetization-titles',
    'justwatch-new',
    'justwatch-popular',
    'justwatch-provider-titles',
    'justwatch-providers',
    'justwatch-search',
    'justwatch-season-by-id',
    'justwatch-season-episodes',
    'justwatch-show-seasons',
    'justwatch-title',
    'justwatch-title-analysis',
    'justwatch-title-by-id',
    'justwatch-title-media',
    'justwatch-title-offers',
    'justwatch-title-similar',
]

class CrawloraClient:
    justwatch: JustwatchGroup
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
        operation_id: Literal['justwatch-age-certifications'],
        params: JustwatchAgeCertificationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchAgeCertificationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-discover'],
        params: JustwatchDiscoverParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchDiscoverResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-episode-by-id'],
        params: JustwatchEpisodeByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchEpisodeByIdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-episode-offers'],
        params: JustwatchEpisodeOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchEpisodeOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-genre-titles'],
        params: JustwatchGenreTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchGenreTitlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-genres'],
        params: JustwatchGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchGenresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-monetization-titles'],
        params: JustwatchMonetizationTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-new'],
        params: JustwatchNewParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchNewResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-popular'],
        params: JustwatchPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchPopularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-provider-titles'],
        params: JustwatchProviderTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchProviderTitlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-providers'],
        params: JustwatchProvidersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchProvidersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-search'],
        params: JustwatchSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-season-by-id'],
        params: JustwatchSeasonByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSeasonByIdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-season-episodes'],
        params: JustwatchSeasonEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-show-seasons'],
        params: JustwatchShowSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchShowSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title'],
        params: JustwatchTitleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title-analysis'],
        params: JustwatchTitleAnalysisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleAnalysisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title-by-id'],
        params: JustwatchTitleByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleByIdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title-media'],
        params: JustwatchTitleMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleMediaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title-offers'],
        params: JustwatchTitleOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['justwatch-title-similar'],
        params: JustwatchTitleSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleSimilarResponse: ...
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
        operation_id: Literal['justwatch-age-certifications'],
        params: JustwatchAgeCertificationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchAgeCertificationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-discover'],
        params: JustwatchDiscoverParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchDiscoverResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-episode-by-id'],
        params: JustwatchEpisodeByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchEpisodeByIdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-episode-offers'],
        params: JustwatchEpisodeOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchEpisodeOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-genre-titles'],
        params: JustwatchGenreTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchGenreTitlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-genres'],
        params: JustwatchGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchGenresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-monetization-titles'],
        params: JustwatchMonetizationTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-new'],
        params: JustwatchNewParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchNewResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-popular'],
        params: JustwatchPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchPopularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-provider-titles'],
        params: JustwatchProviderTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchProviderTitlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-providers'],
        params: JustwatchProvidersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchProvidersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-search'],
        params: JustwatchSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-season-by-id'],
        params: JustwatchSeasonByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSeasonByIdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-season-episodes'],
        params: JustwatchSeasonEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-show-seasons'],
        params: JustwatchShowSeasonsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchShowSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title'],
        params: JustwatchTitleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title-analysis'],
        params: JustwatchTitleAnalysisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleAnalysisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title-by-id'],
        params: JustwatchTitleByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleByIdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title-media'],
        params: JustwatchTitleMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleMediaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title-offers'],
        params: JustwatchTitleOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['justwatch-title-similar'],
        params: JustwatchTitleSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JustwatchTitleSimilarResponse: ...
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

class JustWatchClient(CrawloraClient):
    def __enter__(self) -> JustWatchClient: ...
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsStreamParams]) -> BinaryIO: ...
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsTextResponseParams]) -> str: ...
    @overload
    def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsDefaultParams]) -> JustwatchAgeCertificationsResponse: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverTextResponseParams]) -> str: ...
    @overload
    def discover(self, **params: Unpack[JustwatchDiscoverDefaultParams]) -> JustwatchDiscoverResponse: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdStreamParams]) -> BinaryIO: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdTextResponseParams]) -> str: ...
    @overload
    def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdDefaultParams]) -> JustwatchEpisodeByIdResponse: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersStreamParams]) -> BinaryIO: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersTextResponseParams]) -> str: ...
    @overload
    def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersDefaultParams]) -> JustwatchEpisodeOffersResponse: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesTextResponseParams]) -> str: ...
    @overload
    def genre_titles(self, **params: Unpack[JustwatchGenreTitlesDefaultParams]) -> JustwatchGenreTitlesResponse: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[JustwatchGenresDefaultParams]) -> JustwatchGenresResponse: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesTextResponseParams]) -> str: ...
    @overload
    def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesDefaultParams]) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewStreamParams]) -> BinaryIO: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewTextResponseParams]) -> str: ...
    @overload
    def new(self, **params: Unpack[JustwatchNewDefaultParams]) -> JustwatchNewResponse: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[JustwatchPopularDefaultParams]) -> JustwatchPopularResponse: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesTextResponseParams]) -> str: ...
    @overload
    def provider_titles(self, **params: Unpack[JustwatchProviderTitlesDefaultParams]) -> JustwatchProviderTitlesResponse: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersStreamParams]) -> BinaryIO: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersTextResponseParams]) -> str: ...
    @overload
    def providers(self, **params: Unpack[JustwatchProvidersDefaultParams]) -> JustwatchProvidersResponse: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[JustwatchSearchDefaultParams]) -> JustwatchSearchResponse: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdStreamParams]) -> BinaryIO: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdTextResponseParams]) -> str: ...
    @overload
    def season_by_id(self, **params: Unpack[JustwatchSeasonByIdDefaultParams]) -> JustwatchSeasonByIdResponse: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesTextResponseParams]) -> str: ...
    @overload
    def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesDefaultParams]) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsTextResponseParams]) -> str: ...
    @overload
    def show_seasons(self, **params: Unpack[JustwatchShowSeasonsDefaultParams]) -> JustwatchShowSeasonsResponse: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[JustwatchTitleDefaultParams]) -> JustwatchTitleResponse: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisTextResponseParams]) -> str: ...
    @overload
    def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisDefaultParams]) -> JustwatchTitleAnalysisResponse: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdStreamParams]) -> BinaryIO: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdTextResponseParams]) -> str: ...
    @overload
    def title_by_id(self, **params: Unpack[JustwatchTitleByIdDefaultParams]) -> JustwatchTitleByIdResponse: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaStreamParams]) -> BinaryIO: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaTextResponseParams]) -> str: ...
    @overload
    def title_media(self, **params: Unpack[JustwatchTitleMediaDefaultParams]) -> JustwatchTitleMediaResponse: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersStreamParams]) -> BinaryIO: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersTextResponseParams]) -> str: ...
    @overload
    def title_offers(self, **params: Unpack[JustwatchTitleOffersDefaultParams]) -> JustwatchTitleOffersResponse: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarTextResponseParams]) -> str: ...
    @overload
    def title_similar(self, **params: Unpack[JustwatchTitleSimilarDefaultParams]) -> JustwatchTitleSimilarResponse: ...

class AsyncJustWatchClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncJustWatchClient: ...
    justwatch: _AsyncJustwatchGroup
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsStreamParams]) -> BinaryIO: ...
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsTextResponseParams]) -> str: ...
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsDefaultParams]) -> JustwatchAgeCertificationsResponse: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverTextResponseParams]) -> str: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverDefaultParams]) -> JustwatchDiscoverResponse: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdTextResponseParams]) -> str: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdDefaultParams]) -> JustwatchEpisodeByIdResponse: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersTextResponseParams]) -> str: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersDefaultParams]) -> JustwatchEpisodeOffersResponse: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesTextResponseParams]) -> str: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesDefaultParams]) -> JustwatchGenreTitlesResponse: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresDefaultParams]) -> JustwatchGenresResponse: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesTextResponseParams]) -> str: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesDefaultParams]) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewStreamParams]) -> BinaryIO: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewTextResponseParams]) -> str: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewDefaultParams]) -> JustwatchNewResponse: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularDefaultParams]) -> JustwatchPopularResponse: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesTextResponseParams]) -> str: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesDefaultParams]) -> JustwatchProviderTitlesResponse: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersStreamParams]) -> BinaryIO: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersTextResponseParams]) -> str: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersDefaultParams]) -> JustwatchProvidersResponse: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchDefaultParams]) -> JustwatchSearchResponse: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdTextResponseParams]) -> str: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdDefaultParams]) -> JustwatchSeasonByIdResponse: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesTextResponseParams]) -> str: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesDefaultParams]) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsTextResponseParams]) -> str: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsDefaultParams]) -> JustwatchShowSeasonsResponse: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleDefaultParams]) -> JustwatchTitleResponse: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisTextResponseParams]) -> str: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisDefaultParams]) -> JustwatchTitleAnalysisResponse: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdTextResponseParams]) -> str: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdDefaultParams]) -> JustwatchTitleByIdResponse: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaTextResponseParams]) -> str: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaDefaultParams]) -> JustwatchTitleMediaResponse: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersTextResponseParams]) -> str: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersDefaultParams]) -> JustwatchTitleOffersResponse: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarTextResponseParams]) -> str: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarDefaultParams]) -> JustwatchTitleSimilarResponse: ...

class _AsyncJustwatchGroup:
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsStreamParams]) -> BinaryIO: ...
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsTextResponseParams]) -> str: ...
    @overload
    async def age_certifications(self, **params: Unpack[JustwatchAgeCertificationsDefaultParams]) -> JustwatchAgeCertificationsResponse: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverTextResponseParams]) -> str: ...
    @overload
    async def discover(self, **params: Unpack[JustwatchDiscoverDefaultParams]) -> JustwatchDiscoverResponse: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdTextResponseParams]) -> str: ...
    @overload
    async def episode_by_id(self, **params: Unpack[JustwatchEpisodeByIdDefaultParams]) -> JustwatchEpisodeByIdResponse: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersTextResponseParams]) -> str: ...
    @overload
    async def episode_offers(self, **params: Unpack[JustwatchEpisodeOffersDefaultParams]) -> JustwatchEpisodeOffersResponse: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesTextResponseParams]) -> str: ...
    @overload
    async def genre_titles(self, **params: Unpack[JustwatchGenreTitlesDefaultParams]) -> JustwatchGenreTitlesResponse: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[JustwatchGenresDefaultParams]) -> JustwatchGenresResponse: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesTextResponseParams]) -> str: ...
    @overload
    async def monetization_titles(self, **params: Unpack[JustwatchMonetizationTitlesDefaultParams]) -> JustwatchMonetizationTitlesResponse: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewStreamParams]) -> BinaryIO: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewTextResponseParams]) -> str: ...
    @overload
    async def new(self, **params: Unpack[JustwatchNewDefaultParams]) -> JustwatchNewResponse: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[JustwatchPopularDefaultParams]) -> JustwatchPopularResponse: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesTextResponseParams]) -> str: ...
    @overload
    async def provider_titles(self, **params: Unpack[JustwatchProviderTitlesDefaultParams]) -> JustwatchProviderTitlesResponse: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersStreamParams]) -> BinaryIO: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersTextResponseParams]) -> str: ...
    @overload
    async def providers(self, **params: Unpack[JustwatchProvidersDefaultParams]) -> JustwatchProvidersResponse: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[JustwatchSearchDefaultParams]) -> JustwatchSearchResponse: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdTextResponseParams]) -> str: ...
    @overload
    async def season_by_id(self, **params: Unpack[JustwatchSeasonByIdDefaultParams]) -> JustwatchSeasonByIdResponse: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesTextResponseParams]) -> str: ...
    @overload
    async def season_episodes(self, **params: Unpack[JustwatchSeasonEpisodesDefaultParams]) -> JustwatchSeasonEpisodesResponse: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsTextResponseParams]) -> str: ...
    @overload
    async def show_seasons(self, **params: Unpack[JustwatchShowSeasonsDefaultParams]) -> JustwatchShowSeasonsResponse: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[JustwatchTitleDefaultParams]) -> JustwatchTitleResponse: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisTextResponseParams]) -> str: ...
    @overload
    async def title_analysis(self, **params: Unpack[JustwatchTitleAnalysisDefaultParams]) -> JustwatchTitleAnalysisResponse: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdTextResponseParams]) -> str: ...
    @overload
    async def title_by_id(self, **params: Unpack[JustwatchTitleByIdDefaultParams]) -> JustwatchTitleByIdResponse: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaTextResponseParams]) -> str: ...
    @overload
    async def title_media(self, **params: Unpack[JustwatchTitleMediaDefaultParams]) -> JustwatchTitleMediaResponse: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersTextResponseParams]) -> str: ...
    @overload
    async def title_offers(self, **params: Unpack[JustwatchTitleOffersDefaultParams]) -> JustwatchTitleOffersResponse: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarTextResponseParams]) -> str: ...
    @overload
    async def title_similar(self, **params: Unpack[JustwatchTitleSimilarDefaultParams]) -> JustwatchTitleSimilarResponse: ...

JustwatchAgeCertificationsDefaultParams = TypedDict('JustwatchAgeCertificationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

JustwatchAgeCertificationsTextResponseParams = TypedDict('JustwatchAgeCertificationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

JustwatchAgeCertificationsStreamParams = TypedDict('JustwatchAgeCertificationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

JustwatchDiscoverDefaultParams = TypedDict('JustwatchDiscoverDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'genres': NotRequired[str],
    'providers': NotRequired[str],
    'production_countries': NotRequired[str],
    'monetization_types': NotRequired[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
}, total=False)

JustwatchDiscoverTextResponseParams = TypedDict('JustwatchDiscoverTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'genres': NotRequired[str],
    'providers': NotRequired[str],
    'production_countries': NotRequired[str],
    'monetization_types': NotRequired[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
}, total=False)

JustwatchDiscoverStreamParams = TypedDict('JustwatchDiscoverStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'genres': NotRequired[str],
    'providers': NotRequired[str],
    'production_countries': NotRequired[str],
    'monetization_types': NotRequired[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
}, total=False)

JustwatchEpisodeByIdDefaultParams = TypedDict('JustwatchEpisodeByIdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeByIdTextResponseParams = TypedDict('JustwatchEpisodeByIdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeByIdStreamParams = TypedDict('JustwatchEpisodeByIdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeOffersDefaultParams = TypedDict('JustwatchEpisodeOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeOffersTextResponseParams = TypedDict('JustwatchEpisodeOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchEpisodeOffersStreamParams = TypedDict('JustwatchEpisodeOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchGenreTitlesDefaultParams = TypedDict('JustwatchGenreTitlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'genre': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchGenreTitlesTextResponseParams = TypedDict('JustwatchGenreTitlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'genre': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchGenreTitlesStreamParams = TypedDict('JustwatchGenreTitlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'genre': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchGenresDefaultParams = TypedDict('JustwatchGenresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[str],
}, total=False)

JustwatchGenresTextResponseParams = TypedDict('JustwatchGenresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[str],
}, total=False)

JustwatchGenresStreamParams = TypedDict('JustwatchGenresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[str],
}, total=False)

JustwatchMonetizationTitlesDefaultParams = TypedDict('JustwatchMonetizationTitlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'monetization_type': Required[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchMonetizationTitlesTextResponseParams = TypedDict('JustwatchMonetizationTitlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'monetization_type': Required[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchMonetizationTitlesStreamParams = TypedDict('JustwatchMonetizationTitlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'monetization_type': Required[Literal['FLATRATE', 'FREE', 'ADS', 'RENT', 'BUY']],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchNewDefaultParams = TypedDict('JustwatchNewDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchNewTextResponseParams = TypedDict('JustwatchNewTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchNewStreamParams = TypedDict('JustwatchNewStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchPopularDefaultParams = TypedDict('JustwatchPopularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'cursor': NotRequired[str],
}, total=False)

JustwatchPopularTextResponseParams = TypedDict('JustwatchPopularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'cursor': NotRequired[str],
}, total=False)

JustwatchPopularStreamParams = TypedDict('JustwatchPopularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
    'cursor': NotRequired[str],
}, total=False)

JustwatchProviderTitlesDefaultParams = TypedDict('JustwatchProviderTitlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'provider': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchProviderTitlesTextResponseParams = TypedDict('JustwatchProviderTitlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'provider': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchProviderTitlesStreamParams = TypedDict('JustwatchProviderTitlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'provider': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['all', 'movie', 'show']],
}, total=False)

JustwatchProvidersDefaultParams = TypedDict('JustwatchProvidersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

JustwatchProvidersTextResponseParams = TypedDict('JustwatchProvidersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

JustwatchProvidersStreamParams = TypedDict('JustwatchProvidersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

JustwatchSearchDefaultParams = TypedDict('JustwatchSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchSearchTextResponseParams = TypedDict('JustwatchSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchSearchStreamParams = TypedDict('JustwatchSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchSeasonByIdDefaultParams = TypedDict('JustwatchSeasonByIdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonByIdTextResponseParams = TypedDict('JustwatchSeasonByIdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonByIdStreamParams = TypedDict('JustwatchSeasonByIdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonEpisodesDefaultParams = TypedDict('JustwatchSeasonEpisodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonEpisodesTextResponseParams = TypedDict('JustwatchSeasonEpisodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchSeasonEpisodesStreamParams = TypedDict('JustwatchSeasonEpisodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchShowSeasonsDefaultParams = TypedDict('JustwatchShowSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'show_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchShowSeasonsTextResponseParams = TypedDict('JustwatchShowSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'show_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchShowSeasonsStreamParams = TypedDict('JustwatchShowSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'show_id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleDefaultParams = TypedDict('JustwatchTitleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleTextResponseParams = TypedDict('JustwatchTitleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleStreamParams = TypedDict('JustwatchTitleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleAnalysisDefaultParams = TypedDict('JustwatchTitleAnalysisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleAnalysisTextResponseParams = TypedDict('JustwatchTitleAnalysisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleAnalysisStreamParams = TypedDict('JustwatchTitleAnalysisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JustwatchTitleByIdDefaultParams = TypedDict('JustwatchTitleByIdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleByIdTextResponseParams = TypedDict('JustwatchTitleByIdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleByIdStreamParams = TypedDict('JustwatchTitleByIdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleMediaDefaultParams = TypedDict('JustwatchTitleMediaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleMediaTextResponseParams = TypedDict('JustwatchTitleMediaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleMediaStreamParams = TypedDict('JustwatchTitleMediaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleOffersDefaultParams = TypedDict('JustwatchTitleOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleOffersTextResponseParams = TypedDict('JustwatchTitleOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleOffersStreamParams = TypedDict('JustwatchTitleOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'countries': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

JustwatchTitleSimilarDefaultParams = TypedDict('JustwatchTitleSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchTitleSimilarTextResponseParams = TypedDict('JustwatchTitleSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

JustwatchTitleSimilarStreamParams = TypedDict('JustwatchTitleSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)
