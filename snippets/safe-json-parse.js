// Parse JSON without throwing on bad input.
// Returns the fallback when parsing fails.
export function safeJsonParse(text, fallback = null) {
  try {
    return JSON.parse(text);
  } catch {
    return fallback;
  }
}
