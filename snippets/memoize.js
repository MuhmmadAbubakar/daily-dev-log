// Memoize a pure function with a simple Map cache.
// Useful when the same inputs repeat and the work is not cheap.
function memoize(fn) {
  const cache = new Map();
  return (...args) => {
    const key = JSON.stringify(args);
    if (!cache.has(key)) cache.set(key, fn(...args));
    return cache.get(key);
  };
}

const square = memoize((n) => n * n);
console.log(square(9)); // 81
console.log(square(9)); // 81, from cache
