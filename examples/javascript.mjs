import { XClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new XClient({ apiKey });

  const trending = await client.trending({  });
  console.log("trending", trending);
  const post = await client.post({ id: "1234567890" });
  console.log("post", post);
