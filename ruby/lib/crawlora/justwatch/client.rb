require "json"
require "net/http"
require "uri"

module Crawlora
  module Justwatch
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"justwatch-age-certifications": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-age-certifications", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/justwatch/age-certifications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-discover": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-discover", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}, {"description": "Comma-separated JustWatch genre short names", "in": "query", "name": "genres", "type": "string", "x-example": "act,scf"}, {"description": "Comma-separated JustWatch provider short names", "in": "query", "name": "providers", "type": "string", "x-example": "nfx,amp"}, {"description": "Comma-separated two-letter ISO production-country codes", "in": "query", "name": "production_countries", "type": "string", "x-example": "KR,JP"}, {"description": "Comma-separated monetization types: FLATRATE, FREE, ADS, RENT, BUY", "enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_types", "type": "string", "x-example": "FLATRATE,FREE"}, {"description": "Minimum release year", "in": "query", "name": "year_min", "type": "integer", "x-example": 2020}, {"description": "Maximum release year", "in": "query", "name": "year_max", "type": "integer", "x-example": 2026}], "path": "/justwatch/discover", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "genres", "type": "string"}, {"in": "query", "name": "providers", "type": "string"}, {"in": "query", "name": "production_countries", "type": "string"}, {"enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_types", "type": "string"}, {"in": "query", "name": "year_min", "type": "integer"}, {"in": "query", "name": "year_max", "type": "integer"}], "security": ["ApiKeyAuth"]}, "justwatch-episode-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-episode-by-id", "method": "GET", "params": [{"description": "Raw JustWatch episode id matching tse[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tse5550494"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/episode/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-episode-offers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-episode-offers", "method": "GET", "params": [{"description": "Raw JustWatch episode id matching tse[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tse5550494"}, {"default": "US", "description": "One to five comma-separated two-letter country codes", "in": "query", "name": "countries", "type": "string", "x-example": "US,GB"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/episode/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "countries", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-genre-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-genre-titles", "method": "GET", "params": [{"description": "JustWatch genre short name", "in": "query", "name": "genre", "required": true, "type": "string", "x-example": "act"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/genre/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "genre", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-genres": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-genres", "method": "GET", "params": [{"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-monetization-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-monetization-titles", "method": "GET", "params": [{"description": "Monetization type: FLATRATE, FREE, ADS, RENT, BUY", "enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_type", "required": true, "type": "string", "x-example": "FLATRATE"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/monetization/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["FLATRATE", "FREE", "ADS", "RENT", "BUY"], "in": "query", "name": "monetization_type", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-new": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-new", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/new", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-popular": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-popular", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}, {"description": "Opaque next_cursor from the prior response; omit for the first page", "in": "query", "name": "cursor", "type": "string", "x-example": "MQ=="}], "path": "/justwatch/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-provider-titles": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-provider-titles", "method": "GET", "params": [{"description": "JustWatch provider short name", "in": "query", "name": "provider", "required": true, "type": "string", "x-example": "nfx"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 20 and clamps to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": "all", "description": "Title type: all, movie, show", "enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string", "x-example": "all"}], "path": "/justwatch/provider/titles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "provider", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["all", "movie", "show"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-providers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-providers", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/justwatch/providers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-search": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "inception"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 10 and clamps to 25", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/justwatch/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "justwatch-season-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-season-by-id", "method": "GET", "params": [{"description": "Raw JustWatch season id matching tss[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tss297253"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/season/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-season-episodes": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-season-episodes", "method": "GET", "params": [{"description": "Raw JustWatch season id matching tss[0-9]+", "in": "query", "name": "season_id", "required": true, "type": "string", "x-example": "tss297253"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/season/episodes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-show-seasons": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-show-seasons", "method": "GET", "params": [{"description": "Raw JustWatch show id matching ts[0-9]+", "in": "query", "name": "show_id", "required": true, "type": "string", "x-example": "ts287292"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/show/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "show_id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title", "method": "GET", "params": [{"description": "JustWatch title path", "in": "query", "name": "path", "type": "string", "x-example": "/us/movie/inception"}, {"description": "Absolute https://www.justwatch.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.justwatch.com/us/movie/inception"}], "path": "/justwatch/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-analysis": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-analysis", "method": "GET", "params": [{"description": "JustWatch title path", "in": "query", "name": "path", "type": "string", "x-example": "/us/movie/inception"}, {"description": "Absolute https://www.justwatch.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.justwatch.com/us/movie/inception"}], "path": "/justwatch/title/analysis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-by-id": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-by-id", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/by-id", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-media": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-media", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/media", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-offers": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-offers", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "One to five comma-separated two-letter country codes", "in": "query", "name": "countries", "type": "string", "x-example": "US,GB"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/justwatch/title/offers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "countries", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "justwatch-title-similar": {"bodyParam": null, "bodyRequired": false, "id": "justwatch-title-similar", "method": "GET", "params": [{"description": "Raw JustWatch movie/show id matching tm[0-9]+ or ts[0-9]+", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "tm92641"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"default": "en", "description": "Two-letter language code", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Maximum results, defaults to 10 and clamps to 25", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/justwatch/title/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["justwatch-age-certifications", "justwatch-discover", "justwatch-episode-by-id", "justwatch-episode-offers", "justwatch-genre-titles", "justwatch-genres", "justwatch-monetization-titles", "justwatch-new", "justwatch-popular", "justwatch-provider-titles", "justwatch-providers", "justwatch-search", "justwatch-season-by-id", "justwatch-season-episodes", "justwatch-show-seasons", "justwatch-title", "justwatch-title-analysis", "justwatch-title-by-id", "justwatch-title-media", "justwatch-title-offers", "justwatch-title-similar"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-justwatch-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('age_certifications') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-age-certifications', params, response_type: response_type)
      end
      define_method('discover') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-discover', params, response_type: response_type)
      end
      define_method('episode_by_id') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-episode-by-id', params, response_type: response_type)
      end
      define_method('episode_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-episode-offers', params, response_type: response_type)
      end
      define_method('genre_titles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-genre-titles', params, response_type: response_type)
      end
      define_method('genres') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-genres', params, response_type: response_type)
      end
      define_method('monetization_titles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-monetization-titles', params, response_type: response_type)
      end
      define_method('new') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-new', params, response_type: response_type)
      end
      define_method('popular') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-popular', params, response_type: response_type)
      end
      define_method('provider_titles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-provider-titles', params, response_type: response_type)
      end
      define_method('providers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-providers', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-search', params, response_type: response_type)
      end
      define_method('season_by_id') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-season-by-id', params, response_type: response_type)
      end
      define_method('season_episodes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-season-episodes', params, response_type: response_type)
      end
      define_method('show_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-show-seasons', params, response_type: response_type)
      end
      define_method('title') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title', params, response_type: response_type)
      end
      define_method('title_analysis') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title-analysis', params, response_type: response_type)
      end
      define_method('title_by_id') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title-by-id', params, response_type: response_type)
      end
      define_method('title_media') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title-media', params, response_type: response_type)
      end
      define_method('title_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title-offers', params, response_type: response_type)
      end
      define_method('title_similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('justwatch-title-similar', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
