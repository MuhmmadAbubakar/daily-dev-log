# IAM and least privilege

Notes from Advent of Cyber Day 23 (IAM Home Alone).

- Least privilege means giving an identity only the permissions it needs for its job, nothing extra for convenience.
- A policy that allows everything on everything is easy to write and hard to defend. Scope actions and resources as narrowly as the task allows.
- Check who can assume a role, not only what the role can do. Trust policy and permission policy answer different questions.
- Unused permissions are still risk. Review and remove them instead of letting old access pile up.
- When something breaks after tightening a policy, read the denied action name first. It usually tells you the one permission that is actually missing.
