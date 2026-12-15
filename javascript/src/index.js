import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class JustWatchClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-justwatch-js/0.1.0" });
    this["ageCertifications"] = (...args) => this.request("justwatch-age-certifications", ...args);
    this["discover"] = (...args) => this.request("justwatch-discover", ...args);
    this["episodeById"] = (...args) => this.request("justwatch-episode-by-id", ...args);
    this["episodeOffers"] = (...args) => this.request("justwatch-episode-offers", ...args);
    this["genreTitles"] = (...args) => this.request("justwatch-genre-titles", ...args);
    this["genres"] = (...args) => this.request("justwatch-genres", ...args);
    this["monetizationTitles"] = (...args) => this.request("justwatch-monetization-titles", ...args);
    this["new"] = (...args) => this.request("justwatch-new", ...args);
    this["popular"] = (...args) => this.request("justwatch-popular", ...args);
    this["providerTitles"] = (...args) => this.request("justwatch-provider-titles", ...args);
    this["providers"] = (...args) => this.request("justwatch-providers", ...args);
    this["search"] = (...args) => this.request("justwatch-search", ...args);
    this["seasonById"] = (...args) => this.request("justwatch-season-by-id", ...args);
    this["seasonEpisodes"] = (...args) => this.request("justwatch-season-episodes", ...args);
    this["showSeasons"] = (...args) => this.request("justwatch-show-seasons", ...args);
    this["title"] = (...args) => this.request("justwatch-title", ...args);
    this["titleAnalysis"] = (...args) => this.request("justwatch-title-analysis", ...args);
    this["titleById"] = (...args) => this.request("justwatch-title-by-id", ...args);
    this["titleMedia"] = (...args) => this.request("justwatch-title-media", ...args);
    this["titleOffers"] = (...args) => this.request("justwatch-title-offers", ...args);
    this["titleSimilar"] = (...args) => this.request("justwatch-title-similar", ...args);
  }
}

export { JustWatchClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default JustWatchClient;
