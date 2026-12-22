const http = require("http");

const articles = [
  {
    title: "Local Startup Raises Series A",
    datePublished: "2026-12-20T09:00:00Z",
    link: "https://example.com/news/local-startup-raises-series-a",
    summary: "A local startup announced a new funding round to expand its engineering team."
  },
  {
    title: "City Opens New Public Library",
    datePublished: "2026-12-21T12:30:00Z",
    link: "https://example.com/news/city-opens-new-public-library",
    summary: "The new library features a community workspace and a large digital archive."
  },
  {
    title: "Weather Alert For The Weekend",
    datePublished: "2026-12-22T07:15:00Z",
    link: "https://example.com/news/weather-alert-for-the-weekend",
    summary: "Forecasters expect heavy rain and strong winds across the region."
  }
];

function send(res, status, body) {
  res.writeHead(status, { "Content-Type": "application/json" });
  res.end(JSON.stringify(body));
}

const server = http.createServer((req, res) => {
  const method = req.method;
  const path = req.url.split("?")[0];

  // @endpoint GET /api/articles/
  if (method === "GET" && (path === "/api/articles/" || path === "/api/articles")) {
    return send(res, 200, articles);
  }

  // @endpoint GET /api/articles/:title/
  const match = path.match(/^\/api\/articles\/([^/]+)\/?$/);
  if (method === "GET" && match) {
    const wanted = decodeURIComponent(match[1]).toLowerCase();
    const found = articles.find((a) => a.title.toLowerCase() === wanted);
    if (found) return send(res, 200, found);
    return send(res, 404, { detail: "Not found." });
  }

  send(res, 404, { detail: "Not found." });
});

server.listen(process.env.PORT || 4500);
