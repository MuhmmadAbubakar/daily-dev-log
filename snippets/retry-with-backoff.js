// Retry an async job with growing delays.
// Handy in automations where an API sometimes times out.
// Only retry safe, repeatable calls. Never blindly retry a payment.
async function retry(fn, tries = 3, delayMs = 500) {
  let lastError;
  for (let attempt = 1; attempt <= tries; attempt++) {
    try {
      return await fn();
    } catch (err) {
      lastError = err;
      if (attempt < tries) {
        await new Promise((r) => setTimeout(r, delayMs * attempt));
      }
    }
  }
  throw lastError;
}
