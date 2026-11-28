import { XClient } from "../src/index.js";

const client = new XClient({ apiKey: "test-key" });
void client.post({"id": "sample"});
void client.request("x-post", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("x-post", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("x-post", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.post({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("x-post", {"id": "sample", "username": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("x-post", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.trending();
void client.request("x-trending");
// @ts-expect-error The selected operation requires its documented params.
void client.post();
