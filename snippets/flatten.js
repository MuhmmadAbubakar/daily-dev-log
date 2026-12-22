// Flatten nested arrays to any depth.
function flatten(items) {
  const out = [];
  for (const item of items) {
    if (Array.isArray(item)) out.push(...flatten(item));
    else out.push(item);
  }
  return out;
}

console.log(flatten([1, [2, [3, 4]], 5])); // [1, 2, 3, 4, 5]
