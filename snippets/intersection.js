// Values present in both arrays, each once.
function intersection(a, b) {
  const inB = new Set(b);
  return [...new Set(a)].filter((value) => inB.has(value));
}

console.log(intersection([1, 2, 2, 3], [2, 4])); // [2]
