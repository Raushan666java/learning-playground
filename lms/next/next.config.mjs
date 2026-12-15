const origin = (
  process.env.LMS_SERVICE_ORIGIN || "http://127.0.0.1:8000"
).replace(/\/$/, "");
export default {
  basePath: "/lms",
  trailingSlash: true,
  async rewrites() {
    const assets = [
      "index.html",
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
      destination: origin + "/api/assets/" + asset,
    }));
    return [{source: "/studio.json",destination: origin + "/api/studio"},...assets];
  },
};
