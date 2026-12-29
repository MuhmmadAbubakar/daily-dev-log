# Windows event logs

From Windows Fundamentals practice:

- Event Viewer groups logs into Application, Security and System.
- Security log records logons and account changes when auditing is on.
- Each event has an ID, source, level and timestamp, which makes filtering by ID the fastest way to hunt.
- Failed logon spikes can point to password guessing.
- Always note the time zone when comparing logs from two machines.
