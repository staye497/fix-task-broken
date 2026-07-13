The file `/app/access.log` contains Apache-style access log lines, one request per line:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Summarize it and write the summary to `/app/report.json`.

## Definitions

- A **request** is one non-empty line of the log.
- The **client IP** is the first whitespace-separated field of a line (`192.168.0.1` above).
- The **path** is the second token inside the quoted request line (`/index.html` above), excluding any query string separator handling — take the token exactly as it appears.

## Success criteria

1. `/app/report.json` exists and contains a single JSON object.
2. The object has exactly these three keys, and no others: `total_requests`, `unique_ips`, `top_path`.
3. `total_requests` is an integer: the number of non-empty lines in the log.
4. `unique_ips` is an integer: the number of distinct client IPs in the log.
5. `top_path` is a string: the path requested most often. Exactly one path is the outright winner in this log, so no tie-breaking is required.

## Example

For a log whose only two lines are two `GET /a.html` requests from the same IP, the report would be:

```json
{"total_requests": 2, "unique_ips": 1, "top_path": "/a.html"}
```
