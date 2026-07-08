There is an Apache-style access log at /app/access.log.

Write a program that parses it and writes a JSON summary report to
/app/report.json containing exactly these three fields:

- total_requests (integer): the total number of non-empty log lines.
- unique_ips (integer): the number of distinct client IP addresses.
- top_path (string): the request path (e.g. /index.html) that was
  requested most often across all methods.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. total_requests exactly matches the number of non-empty lines in
   access.log.
3. unique_ips exactly matches the number of distinct client IPs in
   access.log.
4. top_path exactly matches the most frequently requested path in
   access.log.