// Turn a title into a URL friendly slug.
export function slugify(text) {
  return String(text)
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

// slugify("Hello, World! 2026") -> "hello-world-2026"
