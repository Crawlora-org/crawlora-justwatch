require_relative "lib/crawlora/justwatch/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-justwatch"
  spec.version = Crawlora::Justwatch::VERSION
  spec.summary = "JustWatch API client for Crawlora (21 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted JustWatch API. Access streaming availability, title discovery, episodes, country-specific offers, and providers. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=justwatch-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-justwatch", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-justwatch/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
