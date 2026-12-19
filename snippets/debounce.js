// Debounce: run a function only after calls stop for `wait` ms.
// Useful for search inputs and resize handlers.
function debounce(fn, wait = 300) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), wait);
  };
}

// const onSearch = debounce((q) => fetchResults(q), 250);
// input.addEventListener('input', (e) => onSearch(e.target.value));
