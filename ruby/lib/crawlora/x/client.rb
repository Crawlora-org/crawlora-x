require "json"
require "net/http"
require "uri"

module Crawlora
  module X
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
      {"x-post": {"bodyParam": null, "bodyRequired": false, "id": "x-post", "method": "GET", "params": [{"description": "X post id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "2071148560779976947"}, {"description": "Expected author username. When provided, mismatched authors return 404.", "in": "query", "name": "username", "type": "string"}], "path": "/x/post/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "type": "string"}], "security": ["ApiKeyAuth"]}, "x-post-detail": {"bodyParam": null, "bodyRequired": false, "id": "x-post-detail", "method": "GET", "params": [{"description": "X post id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "2120606353953587303"}], "path": "/x/post/{id}/detail", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "x-profile": {"bodyParam": null, "bodyRequired": false, "id": "x-profile", "method": "GET", "params": [{"description": "X username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "Ansel_Flipradio"}], "path": "/x/profile/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "x-profile-highlights": {"bodyParam": null, "bodyRequired": false, "id": "x-profile-highlights", "method": "GET", "params": [{"description": "X username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "openai"}, {"description": "Maximum posts returned per page. Defaults to 20 and must be 1-50.", "in": "query", "name": "limit", "type": "integer"}, {"description": "Opaque pagination cursor from a previous page's next_cursor.", "in": "query", "name": "cursor", "type": "string"}], "path": "/x/profile/{username}/highlights", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "x-profile-posts": {"bodyParam": null, "bodyRequired": false, "id": "x-profile-posts", "method": "GET", "params": [{"description": "X username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "Ansel_Flipradio"}, {"description": "Maximum posts returned from the first page payload. Defaults to 20 and must be 1-50.", "in": "query", "name": "limit", "type": "integer"}], "path": "/x/profile/{username}/posts", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "x-trending": {"bodyParam": null, "bodyRequired": false, "id": "x-trending", "method": "GET", "params": [], "path": "/x/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "x-trends": {"bodyParam": null, "bodyRequired": false, "id": "x-trends", "method": "GET", "params": [{"description": "X trends location WOEID. Defaults to 1 (Worldwide); use x_trends_locations to list valid values.", "in": "query", "name": "woeid", "type": "integer", "x-example": 1}], "path": "/x/trends", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "woeid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "x-trends-locations": {"bodyParam": null, "bodyRequired": false, "id": "x-trends-locations", "method": "GET", "params": [{"description": "Latitude (-90 to 90) for nearest-location resolution; requires long.", "in": "query", "name": "lat", "type": "number", "x-example": 37.77}, {"description": "Longitude (-180 to 180) for nearest-location resolution; requires lat.", "in": "query", "name": "long", "type": "number", "x-example": -122.42}], "path": "/x/trends/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "long", "type": "number"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["x-post", "x-post-detail", "x-profile", "x-profile-highlights", "x-profile-posts", "x-trending", "x-trends", "x-trends-locations"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-x-ruby/0.1.0", transport: nil)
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

            define_method('post') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-post', params, response_type: response_type)
      end
      define_method('post_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-post-detail', params, response_type: response_type)
      end
      define_method('profile') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-profile', params, response_type: response_type)
      end
      define_method('profile_highlights') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-profile-highlights', params, response_type: response_type)
      end
      define_method('profile_posts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-profile-posts', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-trending', params, response_type: response_type)
      end
      define_method('trends') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-trends', params, response_type: response_type)
      end
      define_method('trends_locations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('x-trends-locations', params, response_type: response_type)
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
