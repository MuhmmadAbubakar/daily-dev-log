# HTTP status codes I actually use

- 200 OK: the request worked and here is the result.
- 201 Created: a new resource was made. Return it or link to it.
- 204 No Content: it worked and there is nothing to send back, common after a delete.
- 301 and 302: permanent and temporary redirects. Pick based on whether the old URL should be remembered.
- 400 Bad Request: the client sent something invalid. Say which field and why.
- 401 Unauthorized: not signed in, or the token is missing or expired.
- 403 Forbidden: signed in, but not allowed to do this.
- 404 Not Found: no such resource. Do not leak whether a private one exists.
- 409 Conflict: the request clashes with current state, like a duplicate.
- 429 Too Many Requests: slow down. Include retry guidance when possible.
- 500: our bug. Log the detail server side, keep the client message plain.
