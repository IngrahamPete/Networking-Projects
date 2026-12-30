# NGINX connection limits and timeouts

**Pete Ingraham · December 5, 2025 · Controlled lab**

I compared two NGINX configurations to see how they handled connections that stayed open without useful application traffic. The baseline accumulated idle sessions. With connection limits and timeouts in place, concurrent connections stayed bounded in the monitoring view.

## What I compared

I reviewed the connection and timeout settings in `/etc/nginx/conf.d/default.conf` and compared the Netdata dashboard with TCP packet captures from the two lab configurations. I looked for three signals: how many connections remained open, how many new connections the server accepted or dropped, and how idle sessions ended.

| Signal | What I observed | How I interpreted it |
| --- | --- | --- |
| Open connections | The baseline accumulated long-lived sessions. The configured server showed a ceiling on concurrent connections. | The pattern is consistent with a connection limit. |
| Accepted and dropped connections | The dropped count rose while accepted connections leveled off in the configured environment. | I compared these counters with current connections. A cumulative counter by itself cannot show how many sessions are open. |
| TCP session lifetime | Idle streams persisted in the baseline capture. In the comparison capture I saw fewer long-lived idle streams and more resets. | A TCP reset shows an abrupt close. Identifying the responsible component requires matching timestamps, endpoints and server logs. |

## What the results support

The combination of shorter idle sessions and bounded concurrency was consistent with the intended controls. Neither a reset packet nor a dashboard counter alone identifies the exact rule responsible. I would also check normal client requests before tightening the timeouts further: a setting that frees sockets sooner can interrupt a legitimate slow client.

## Evidence and limits

This is a qualitative lab report. The repository does not include the original packet captures, dashboard exports or a redacted configuration snapshot. The observations do not establish a percentage improvement, a production capacity limit or a guarantee of availability.

For a repeat comparison, I would record the same time window for both configurations, preserve the metric names and units, and compare successful requests and latency for ordinary clients. That would help distinguish a server that stays available from one that simply refuses more connections.

[Back to the labs](README.md)
