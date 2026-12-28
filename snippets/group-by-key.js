// Group an array of objects by a key, without a library.

function groupBy(items, key) {
  return items.reduce((acc, item) => {
    const k = item[key];
    (acc[k] = acc[k] || []).push(item);
    return acc;
  }, {});
}

console.log(groupBy([{t:'a',v:1},{t:'b',v:2},{t:'a',v:3}], 't'));
// { a: [{t:'a',v:1},{t:'a',v:3}], b: [{t:'b',v:2}] }
