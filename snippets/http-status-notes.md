# HTTP status codes I mix up

- 401 means authentication is missing or invalid. The client should log in.
- 403 means the server understood the request but refuses it. Logging in again may not help.
- 409 is a conflict with current state, for example editing a record that changed.
- 422 means the request was well formed but the values failed validation.

Remembering 401 vs 403 saves debugging time on API work.
