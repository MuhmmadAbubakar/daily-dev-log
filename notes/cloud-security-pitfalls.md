# Cloud security pitfalls

Notes from a TryHackMe room on common cloud mistakes.

- Public storage buckets: one wrong permission exposes every file.
- Overly broad IAM roles: give each service only what it needs.
- Keys in code or public repos: scanners find leaked keys in minutes.
- Open security groups: a database port open to 0.0.0.0/0 is an invite.
- No logging: without audit logs you cannot tell what happened.
- Forgotten test resources: old instances still run and still get attacked.

Shared responsibility: the provider secures the cloud itself,
you secure what you put in it.
