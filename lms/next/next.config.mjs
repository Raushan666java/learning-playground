const origin = (
  process.env.LMS_SERVICE_ORIGIN || "http://127.0.0.1:3028"
).replace(/\/$/, "");
export default {
  basePath: "/lms",
  trailingSlash: true,
  async rewrites() {
    return [
      "account.php",
      "studio.css",
      "studio.js",
      "interviews.js",
      "sw.js",
      "manifest.webmanifest",
      "icon-192.png",
      "icon-512.png",
      "data/:path*",
      "img/:path*",
    ].map((asset) => ({
      source: "/" + asset,
      destination: origin + "/" + asset,
    }));
  },
};
