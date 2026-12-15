package net.crawlora.justwatch;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the JustWatch endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 21;
    public static final List<String> OPERATION_IDS = List.of(
            "justwatch-age-certifications",
            "justwatch-discover",
            "justwatch-episode-by-id",
            "justwatch-episode-offers",
            "justwatch-genre-titles",
            "justwatch-genres",
            "justwatch-monetization-titles",
            "justwatch-new",
            "justwatch-popular",
            "justwatch-provider-titles",
            "justwatch-providers",
            "justwatch-search",
            "justwatch-season-by-id",
            "justwatch-season-episodes",
            "justwatch-show-seasons",
            "justwatch-title",
            "justwatch-title-analysis",
            "justwatch-title-by-id",
            "justwatch-title-media",
            "justwatch-title-offers",
            "justwatch-title-similar"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("justwatch-age-certifications", new Operation("justwatch-age-certifications", "GET", "/justwatch/age-certifications", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-discover", new Operation("justwatch-discover", "GET", "/justwatch/discover", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv")), Map.entry("genres", new Param("genres", "query", false, "string", List.of(), "csv")), Map.entry("providers", new Param("providers", "query", false, "string", List.of(), "csv")), Map.entry("production_countries", new Param("production_countries", "query", false, "string", List.of(), "csv")), Map.entry("monetization_types", new Param("monetization_types", "query", false, "string", List.of("FLATRATE", "FREE", "ADS", "RENT", "BUY"), "csv")), Map.entry("year_min", new Param("year_min", "query", false, "integer", List.of(), "csv")), Map.entry("year_max", new Param("year_max", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-episode-by-id", new Operation("justwatch-episode-by-id", "GET", "/justwatch/episode/by-id", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-episode-offers", new Operation("justwatch-episode-offers", "GET", "/justwatch/episode/offers", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("countries", new Param("countries", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-genre-titles", new Operation("justwatch-genre-titles", "GET", "/justwatch/genre/titles", Map.ofEntries(Map.entry("genre", new Param("genre", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv"))), List.of("application/json")));
        operations.put("justwatch-genres", new Operation("justwatch-genres", "GET", "/justwatch/genres", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-monetization-titles", new Operation("justwatch-monetization-titles", "GET", "/justwatch/monetization/titles", Map.ofEntries(Map.entry("monetization_type", new Param("monetization_type", "query", true, "string", List.of("FLATRATE", "FREE", "ADS", "RENT", "BUY"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv"))), List.of("application/json")));
        operations.put("justwatch-new", new Operation("justwatch-new", "GET", "/justwatch/new", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv"))), List.of("application/json")));
        operations.put("justwatch-popular", new Operation("justwatch-popular", "GET", "/justwatch/popular", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-provider-titles", new Operation("justwatch-provider-titles", "GET", "/justwatch/provider/titles", Map.ofEntries(Map.entry("provider", new Param("provider", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "movie", "show"), "csv"))), List.of("application/json")));
        operations.put("justwatch-providers", new Operation("justwatch-providers", "GET", "/justwatch/providers", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-search", new Operation("justwatch-search", "GET", "/justwatch/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-season-by-id", new Operation("justwatch-season-by-id", "GET", "/justwatch/season/by-id", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-season-episodes", new Operation("justwatch-season-episodes", "GET", "/justwatch/season/episodes", Map.ofEntries(Map.entry("season_id", new Param("season_id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-show-seasons", new Operation("justwatch-show-seasons", "GET", "/justwatch/show/seasons", Map.ofEntries(Map.entry("show_id", new Param("show_id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title", new Operation("justwatch-title", "GET", "/justwatch/title", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title-analysis", new Operation("justwatch-title-analysis", "GET", "/justwatch/title/analysis", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title-by-id", new Operation("justwatch-title-by-id", "GET", "/justwatch/title/by-id", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title-media", new Operation("justwatch-title-media", "GET", "/justwatch/title/media", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title-offers", new Operation("justwatch-title-offers", "GET", "/justwatch/title/offers", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("countries", new Param("countries", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("justwatch-title-similar", new Operation("justwatch-title-similar", "GET", "/justwatch/title/similar", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown JustWatch operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object ageCertifications(Map<String, ?> params) { return request("justwatch-age-certifications", params); }
    public Object discover(Map<String, ?> params) { return request("justwatch-discover", params); }
    public Object episodeById(Map<String, ?> params) { return request("justwatch-episode-by-id", params); }
    public Object episodeOffers(Map<String, ?> params) { return request("justwatch-episode-offers", params); }
    public Object genreTitles(Map<String, ?> params) { return request("justwatch-genre-titles", params); }
    public Object genres(Map<String, ?> params) { return request("justwatch-genres", params); }
    public Object monetizationTitles(Map<String, ?> params) { return request("justwatch-monetization-titles", params); }
    public Object new_(Map<String, ?> params) { return request("justwatch-new", params); }
    public Object popular(Map<String, ?> params) { return request("justwatch-popular", params); }
    public Object providerTitles(Map<String, ?> params) { return request("justwatch-provider-titles", params); }
    public Object providers(Map<String, ?> params) { return request("justwatch-providers", params); }
    public Object search(Map<String, ?> params) { return request("justwatch-search", params); }
    public Object seasonById(Map<String, ?> params) { return request("justwatch-season-by-id", params); }
    public Object seasonEpisodes(Map<String, ?> params) { return request("justwatch-season-episodes", params); }
    public Object showSeasons(Map<String, ?> params) { return request("justwatch-show-seasons", params); }
    public Object title(Map<String, ?> params) { return request("justwatch-title", params); }
    public Object titleAnalysis(Map<String, ?> params) { return request("justwatch-title-analysis", params); }
    public Object titleById(Map<String, ?> params) { return request("justwatch-title-by-id", params); }
    public Object titleMedia(Map<String, ?> params) { return request("justwatch-title-media", params); }
    public Object titleOffers(Map<String, ?> params) { return request("justwatch-title-offers", params); }
    public Object titleSimilar(Map<String, ?> params) { return request("justwatch-title-similar", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
