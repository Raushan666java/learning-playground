/**
 * URL Shortener — Low-Level Design
 *
 * Core operations: encode long URL → short code, decode short code → long URL
 * Uses Base62 encoding (a-z A-Z 0-9) for collision-free short codes
 * In-memory Map storage
 *
 * ┌──────────────────────────────────────────────┐
 * │              Class Diagram                   │
 * └──────────────────────────────────────────────┘
 *
 * ┌───────────────────┐
 * │   UrlShortener    │
 * │───────────────────│
 * │ -counter: number  │
 * │ -store: Map       │
 * │ -reverse: Map     │
 * │───────────────────│
 * │ +shorten(url): str│
 * │ +resolve(code):url│
 * │ +getStats(code):  │
 * │  {url,clicks,ts}  │
 * └───────────────────┘
 */

const BASE62 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";

interface UrlEntry {
  longUrl: string;
  createdAt: Date;
  clicks: number;
}

class UrlShortener {
  private counter = 1_000_000;
  private store: Map<string, UrlEntry> = new Map();
  private reverse: Map<string, string> = new Map();
  private readonly baseUrl: string;

  constructor(baseUrl = "https://short.url") {
    this.baseUrl = baseUrl;
  }

  private encode(num: number): string {
    let code = "";
    while (num > 0) {
      code = BASE62[num % 62] + code;
      num = Math.floor(num / 62);
    }
    return code.padStart(6, "0");
  }

  private decode(code: string): number {
    let num = 0;
    for (const ch of code) {
      num = num * 62 + BASE62.indexOf(ch);
    }
    return num;
  }

  shorten(longUrl: string): string {
    if (this.reverse.has(longUrl)) {
      return `${this.baseUrl}/${this.reverse.get(longUrl)}`;
    }

    const code = this.encode(this.counter++);
    this.store.set(code, {
      longUrl,
      createdAt: new Date(),
      clicks: 0,
    });
    this.reverse.set(longUrl, code);
    return `${this.baseUrl}/${code}`;
  }

  resolve(shortCode: string): string | null {
    const entry = this.store.get(shortCode);
    if (!entry) return null;
    entry.clicks++;
    return entry.longUrl;
  }

  getStats(shortCode: string): UrlEntry | null {
    return this.store.get(shortCode) ?? null;
  }
}

// Demo
const shortener = new UrlShortener();
const urls = [
  "https://example.com/very/long/url/1",
  "https://example.com/very/long/url/2",
  "https://example.com/very/long/url/1",
];

for (const url of urls) {
  const short = shortener.shorten(url);
  console.log(`${url} → ${short}`);
}

const code = "0614821";
shortener.store.set(code, {
  longUrl: "https://example.com/manual",
  createdAt: new Date(),
  clicks: 0,
});
console.log(`Resolve ${code}:`, shortener.resolve(code));
console.log(`Resolve ${code}:`, shortener.resolve(code));
console.log(`Stats:`, shortener.getStats(code));
