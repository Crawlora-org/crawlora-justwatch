import { JustWatchClient } from "../src/index.js";

const client = new JustWatchClient({ apiKey: "test-key" });
void client.episodeById({"id": "sample"});
void client.request("justwatch-episode-by-id", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("justwatch-episode-by-id", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("justwatch-episode-by-id", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.episodeById({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("justwatch-episode-by-id", {"id": "sample", "country": "sample", "language": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("justwatch-episode-by-id", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.ageCertifications();
void client.request("justwatch-age-certifications");
// @ts-expect-error The selected operation requires its documented params.
void client.episodeById();
