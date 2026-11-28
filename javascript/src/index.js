import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class XClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-x-js/0.1.0" });
    this["post"] = (...args) => this.request("x-post", ...args);
    this["postDetail"] = (...args) => this.request("x-post-detail", ...args);
    this["profile"] = (...args) => this.request("x-profile", ...args);
    this["profileHighlights"] = (...args) => this.request("x-profile-highlights", ...args);
    this["profilePosts"] = (...args) => this.request("x-profile-posts", ...args);
    this["trending"] = (...args) => this.request("x-trending", ...args);
    this["trends"] = (...args) => this.request("x-trends", ...args);
    this["trendsLocations"] = (...args) => this.request("x-trends-locations", ...args);
  }
}

export { XClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default XClient;
