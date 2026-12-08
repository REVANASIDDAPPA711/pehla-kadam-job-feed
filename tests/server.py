
"""Small dependency-free HTTP API for the job feed."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import json

from jobfeed.feed import load, search


class JobFeedHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(parsed.query)
        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]
        fresher_value = params.get("fresher_only", ["true"])[0]
        fresher_only = fresher_value.lower() not in {
            "0", "false", "no"
        }

        jobs = search(
            load(),
            city=city,
            role_contains=role,
            fresher_only=fresher_only
        )

        body = json.dumps(jobs).encode("utf-8")
        self.send_response(200)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Job feed API running on port 8000")
    HTTPServer(
        ("0.0.0.0", 8000), JobFeedHandler
    ).serve_forever()
