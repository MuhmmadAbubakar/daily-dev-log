// Group an array of objects by a key, using reduce.
function groupBy(items, key) {
  return items.reduce((groups, item) => {
    const value = item[key];
    (groups[value] ??= []).push(item);
    return groups;
  }, {});
}

// groupBy([{ status: 'open' }, { status: 'done' }], 'status')
// -> { open: [...], done: [...] }
