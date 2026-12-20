// Split an array into chunks of a fixed size.
// Handy for batching API calls or rendering rows.
export function chunk(items, size) {
  if (!Number.isInteger(size) || size < 1) {
    throw new RangeError("size must be a positive integer");
  }
  const out = [];
  for (let i = 0; i < items.length; i += size) {
    out.push(items.slice(i, i + size));
  }
  return out;
}

// chunk([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]
