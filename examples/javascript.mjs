import { JustWatchClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new JustWatchClient({ apiKey });

  const search = await client.search({ query: "The Matrix", country: "US", limit: 3 });
  console.log("search", search);
  const providers = await client.providers({ country: "US" });
  console.log("providers", providers);
