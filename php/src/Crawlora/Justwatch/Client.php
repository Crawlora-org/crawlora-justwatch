<?php

declare(strict_types=1);

namespace Crawlora\Justwatch;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'justwatch';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 21;
    public const OPERATION_IDS = ["justwatch-age-certifications", "justwatch-discover", "justwatch-episode-by-id", "justwatch-episode-offers", "justwatch-genre-titles", "justwatch-genres", "justwatch-monetization-titles", "justwatch-new", "justwatch-popular", "justwatch-provider-titles", "justwatch-providers", "justwatch-search", "justwatch-season-by-id", "justwatch-season-episodes", "justwatch-show-seasons", "justwatch-title", "justwatch-title-analysis", "justwatch-title-by-id", "justwatch-title-media", "justwatch-title-offers", "justwatch-title-similar"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"justwatch-age-certifications": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-age-certifications", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/justwatch/age-certifications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-discover": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-discover", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}, {"description": "Comma-separated JustWatch genre short names", "in": "query", "name": "genres", "type": "string", "x-example": "act,scf"}, {"description": "Comma-separated JustWatch provider short names", "in": "query", "name": "providers", "type": "string", "x-example": "nfx,amp"}, {"description": "Comma-separated two-letter ISO production-country codes", "in": "query", "name": "production_countries", "type": "string", "x-example": "KR,JP"}, {"description": "Comma-separated monetization types: FLATRATE, FREE, ADS, RENT, BUY", "enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_types", "type": "string", "x-example": "FLATRATE,FREE"}, {"description": "Minimum release year", "in": "query", "name": "year_min", "type": "integer", "x-example": 2020}, {"description": "Maximum release year", "in": "query", "name": "year_max", "type": "integer", "x-example": 2026}], "path": "/justwatch/discover", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "genres", "type": "string"}, {"in": "query", "name": "providers", "type": "string"}, {"in": "query", "name": "production_countries", "type": "string"}, {"enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_types", "type": "string"}, {"in": "query", "name": "year_min", "type": "integer"}, {"in": "query", "name": "year_max", "type": "integer"}], "security": ["ApiKeyAuth"]}, "justwatch-episode-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-episode-by-id", "method": "GET", "params": [{"description": "Raw JustWatch episode id matching tse[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tse5550494"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/episode/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-episode-offers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-episode-offers", "method": "GET", "params": [{"description": "Raw JustWatch episode id matching tse[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tse5550494"}, {"default": "US", "description": "One to five comma-separated two-letter country codes", "in": "query", "name": "countries", "type": "string", "x-example": "US,GB"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/episode/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "countries", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-genre-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-genre-titles", "method": "GET", "params": [{"description": "JustWatch genre short name", "in": "query", "name": "genre", "required": true, "type": "string", "x-example": "act"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/genre/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "genre", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-genres": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-genres", "method": "GET", "params": [{"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-monetization-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-monetization-titles", "method": "GET", "params": [{"description": "Monetization type: FLATRATE, FREE, ADS, RENT, BUY", "enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_type", "required": true, "type": "string", "x-example": "FLATRATE"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/monetization/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_type", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-new": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-new", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/new", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-popular": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-popular", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}, {"description": "Opaque next_cursor from the prior response; omit for the first page", "in": "query", "name": "cursor", "type": "string", "x-example": "MQ=="}], "path": "/justwatch/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-provider-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-provider-titles", "method": "GET", "params": [{"description": "JustWatch provider short name", "in": "query", "name": "provider", "required": true, "type": "string", "x-example": "nfx"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/provider/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "provider", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-providers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-providers", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/justwatch/providers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-search": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "inception"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 10 and clamps to 25", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/justwatch/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "justwatch-season-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-season-by-id", "method": "GET", "params": [{"description": "Raw JustWatch season id matching tss[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tss297253"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/season/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-season-episodes": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-season-episodes", "method": "GET", "params": [{"description": "Raw JustWatch season id matching tss[0-9]+", "in": "query", "name": "season_id", "required": true, "type": "string", "x-example": "tss297253"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/season/episodes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-show-seasons": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-show-seasons", "method": "GET", "params": [{"description": "Raw JustWatch show id matching ts[0-9]+", "in": "query", "name": "show_id", "required": true, "type": "string", "x-example": "ts287292"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/show/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "show_id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title", "method": "GET", "params": [{"description": "JustWatch title path", "in": "query", "name": "path", "type": "string", "x-example": "/us/movie/inception"}, {"description": "Absolute https://www.justwatch.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.justwatch.com/us/movie/inception"}], "path": "/justwatch/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-analysis": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-analysis", "method": "GET", "params": [{"description": "JustWatch title path", "in": "query", "name": "path", "type": "string", "x-example": "/us/movie/inception"}, {"description": "Absolute https://www.justwatch.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.justwatch.com/us/movie/inception"}], "path": "/justwatch/title/analysis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-by-id", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-media": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-media", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/media", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-offers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-offers", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "One to five comma-separated two-letter country codes", "in": "query", "name": "countries", "type": "string", "x-example": "US,GB"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "countries", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-similar": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-similar", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 10 and clamps to 25", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/justwatch/title/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-justwatch-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function age_certifications(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-age-certifications", $params, $responseType);
    }
    public function discover(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-discover", $params, $responseType);
    }
    public function episode_by_id(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-episode-by-id", $params, $responseType);
    }
    public function episode_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-episode-offers", $params, $responseType);
    }
    public function genre_titles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-genre-titles", $params, $responseType);
    }
    public function genres(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-genres", $params, $responseType);
    }
    public function monetization_titles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-monetization-titles", $params, $responseType);
    }
    public function new(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-new", $params, $responseType);
    }
    public function popular(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-popular", $params, $responseType);
    }
    public function provider_titles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-provider-titles", $params, $responseType);
    }
    public function providers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-providers", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-search", $params, $responseType);
    }
    public function season_by_id(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-season-by-id", $params, $responseType);
    }
    public function season_episodes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-season-episodes", $params, $responseType);
    }
    public function show_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-show-seasons", $params, $responseType);
    }
    public function title(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title", $params, $responseType);
    }
    public function title_analysis(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title-analysis", $params, $responseType);
    }
    public function title_by_id(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title-by-id", $params, $responseType);
    }
    public function title_media(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title-media", $params, $responseType);
    }
    public function title_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title-offers", $params, $responseType);
    }
    public function title_similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("justwatch-title-similar", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
