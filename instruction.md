There is an access log at /app/access.log. Parse it and write a JSON summary
report to /app/report.json.

The report must be a single JSON object with exactly these keys:
- total_requests: integer, the total number of log lines (requests) in the file
- unique_ips: integer, the number of distinct client IP addresses that appear
- top_path: string, the request path (e.g. "/index.html") that appears most
  often across all requests; if there is a tie, any of the tied paths is acceptable

Success criteria:
1. /app/report.json exists and is valid JSON.
2. total_requests equals the true number of requests in /app/access.log.
3. unique_ips equals the true number of distinct client IPs in /app/access.log.
4. top_path equals a path with the maximum request count in /app/access.log.
