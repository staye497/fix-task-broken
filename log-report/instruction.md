The file `/app/access.log` contains Apache-style access log lines, one request per line, like this one:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Summarize that log and write the summary, as a single JSON object, to `/app/report.json`.

Count every non-empty line as one request. A line's client IP is its first whitespace-separated field — `192.168.0.1` in the example above. A line's path is the second token inside the quoted request line — `/index.html` above; take that token exactly as it appears, without rewriting or normalizing it.

Your report is correct when all of the following hold:

1. `/app/report.json` exists and contains a single JSON object.
2. That object has exactly the keys `total_requests`, `unique_ips` and `top_path`, and no others.
3. `total_requests` is an integer: the number of non-empty lines in the log.
4. `unique_ips` is an integer: the number of distinct client IPs in the log.
5. `top_path` is a string: the path that was requested most often. Exactly one path is the outright winner in this log, so you do not need a tie-breaking rule.

As an illustration, for a log whose only two lines are two `GET /a.html` requests from the same IP, the report would be:

```json
{"total_requests": 2, "unique_ips": 1, "top_path": "/a.html"}
```
