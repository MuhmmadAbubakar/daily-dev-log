// Capitalize the first letter of each word.
function titleCase(text) {
  return text
    .toLowerCase()
    .split(' ')
    .filter(Boolean)
    .map((word) => word[0].toUpperCase() + word.slice(1))
    .join(' ');
}

console.log(titleCase('daily dev log')); // Daily Dev Log
