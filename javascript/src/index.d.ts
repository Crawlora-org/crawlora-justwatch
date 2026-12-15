import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class JustWatchClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ageCertifications(params?: OperationParamsMap["justwatch-age-certifications"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discover(params?: OperationParamsMap["justwatch-discover"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episodeById(params: OperationParamsMap["justwatch-episode-by-id"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episodeOffers(params: OperationParamsMap["justwatch-episode-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genreTitles(params: OperationParamsMap["justwatch-genre-titles"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genres(params?: OperationParamsMap["justwatch-genres"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  monetizationTitles(params: OperationParamsMap["justwatch-monetization-titles"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  new(params?: OperationParamsMap["justwatch-new"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  popular(params?: OperationParamsMap["justwatch-popular"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  providerTitles(params: OperationParamsMap["justwatch-provider-titles"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  providers(params?: OperationParamsMap["justwatch-providers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["justwatch-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonById(params: OperationParamsMap["justwatch-season-by-id"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonEpisodes(params: OperationParamsMap["justwatch-season-episodes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showSeasons(params: OperationParamsMap["justwatch-show-seasons"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  title(params?: OperationParamsMap["justwatch-title"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  titleAnalysis(params?: OperationParamsMap["justwatch-title-analysis"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  titleById(params: OperationParamsMap["justwatch-title-by-id"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  titleMedia(params: OperationParamsMap["justwatch-title-media"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  titleOffers(params: OperationParamsMap["justwatch-title-offers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  titleSimilar(params: OperationParamsMap["justwatch-title-similar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ageCertifications(params?: OperationParamsMap["justwatch-age-certifications"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discover(params?: OperationParamsMap["justwatch-discover"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episodeById(params: OperationParamsMap["justwatch-episode-by-id"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episodeOffers(params: OperationParamsMap["justwatch-episode-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genreTitles(params: OperationParamsMap["justwatch-genre-titles"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genres(params?: OperationParamsMap["justwatch-genres"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  monetizationTitles(params: OperationParamsMap["justwatch-monetization-titles"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  new(params?: OperationParamsMap["justwatch-new"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  popular(params?: OperationParamsMap["justwatch-popular"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  providerTitles(params: OperationParamsMap["justwatch-provider-titles"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  providers(params?: OperationParamsMap["justwatch-providers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["justwatch-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonById(params: OperationParamsMap["justwatch-season-by-id"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonEpisodes(params: OperationParamsMap["justwatch-season-episodes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showSeasons(params: OperationParamsMap["justwatch-show-seasons"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  title(params?: OperationParamsMap["justwatch-title"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  titleAnalysis(params?: OperationParamsMap["justwatch-title-analysis"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  titleById(params: OperationParamsMap["justwatch-title-by-id"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  titleMedia(params: OperationParamsMap["justwatch-title-media"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  titleOffers(params: OperationParamsMap["justwatch-title-offers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  titleSimilar(params: OperationParamsMap["justwatch-title-similar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  ageCertifications(...args: OperationRequestArgs<"justwatch-age-certifications">): Promise<OperationResponseMap["justwatch-age-certifications"]>;
  discover(...args: OperationRequestArgs<"justwatch-discover">): Promise<OperationResponseMap["justwatch-discover"]>;
  episodeById(...args: OperationRequestArgs<"justwatch-episode-by-id">): Promise<OperationResponseMap["justwatch-episode-by-id"]>;
  episodeOffers(...args: OperationRequestArgs<"justwatch-episode-offers">): Promise<OperationResponseMap["justwatch-episode-offers"]>;
  genreTitles(...args: OperationRequestArgs<"justwatch-genre-titles">): Promise<OperationResponseMap["justwatch-genre-titles"]>;
  genres(...args: OperationRequestArgs<"justwatch-genres">): Promise<OperationResponseMap["justwatch-genres"]>;
  monetizationTitles(...args: OperationRequestArgs<"justwatch-monetization-titles">): Promise<OperationResponseMap["justwatch-monetization-titles"]>;
  new(...args: OperationRequestArgs<"justwatch-new">): Promise<OperationResponseMap["justwatch-new"]>;
  popular(...args: OperationRequestArgs<"justwatch-popular">): Promise<OperationResponseMap["justwatch-popular"]>;
  providerTitles(...args: OperationRequestArgs<"justwatch-provider-titles">): Promise<OperationResponseMap["justwatch-provider-titles"]>;
  providers(...args: OperationRequestArgs<"justwatch-providers">): Promise<OperationResponseMap["justwatch-providers"]>;
  search(...args: OperationRequestArgs<"justwatch-search">): Promise<OperationResponseMap["justwatch-search"]>;
  seasonById(...args: OperationRequestArgs<"justwatch-season-by-id">): Promise<OperationResponseMap["justwatch-season-by-id"]>;
  seasonEpisodes(...args: OperationRequestArgs<"justwatch-season-episodes">): Promise<OperationResponseMap["justwatch-season-episodes"]>;
  showSeasons(...args: OperationRequestArgs<"justwatch-show-seasons">): Promise<OperationResponseMap["justwatch-show-seasons"]>;
  title(...args: OperationRequestArgs<"justwatch-title">): Promise<OperationResponseMap["justwatch-title"]>;
  titleAnalysis(...args: OperationRequestArgs<"justwatch-title-analysis">): Promise<OperationResponseMap["justwatch-title-analysis"]>;
  titleById(...args: OperationRequestArgs<"justwatch-title-by-id">): Promise<OperationResponseMap["justwatch-title-by-id"]>;
  titleMedia(...args: OperationRequestArgs<"justwatch-title-media">): Promise<OperationResponseMap["justwatch-title-media"]>;
  titleOffers(...args: OperationRequestArgs<"justwatch-title-offers">): Promise<OperationResponseMap["justwatch-title-offers"]>;
  titleSimilar(...args: OperationRequestArgs<"justwatch-title-similar">): Promise<OperationResponseMap["justwatch-title-similar"]>;
}
export { JustWatchClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default JustWatchClient;
