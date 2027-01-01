# Flask intro

Notes from a TryHackMe room introducing Flask, a small Python web framework.

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "hello"

if __name__ == "__main__":
    app.run(debug=True)
```

- Routes map URLs to functions with the `@app.route` decorator.
- `request.args` reads query parameters, `request.form` reads form data.
- Templates use Jinja2, and user input must be escaped to avoid XSS.
- Debug mode is for local work only, never for a public server.
