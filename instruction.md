# Task

An Apache-style access log is provided at `/app/access.log`.

Analyze the log and generate a JSON summary report.

## Success Criteria

1. Create a file named `/app/report.json`.

2. The file must contain a valid JSON object with exactly these fields:

   * `total_requests`
   * `unique_ips`
   * `top_path`

3. Populate the fields with the correct values computed from `/app/access.log`:

   * `total_requests`: the total number of log entries.
   * `unique_ips`: the number of unique client IP addresses.
   * `top_path`: the most frequently requested request path.

No additional fields should be included in the output JSON.
