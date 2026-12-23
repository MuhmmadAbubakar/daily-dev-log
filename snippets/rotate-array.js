// Rotate an array right by k places, in place, using reversals.
// O(n) time, O(1) extra space.
function reverse(arr, lo, hi) {
  while (lo < hi) { [arr[lo], arr[hi]] = [arr[hi], arr[lo]]; lo++; hi--; }
}
function rotate(arr, k) {
  if (!arr.length) return arr;
  k %= arr.length;
  reverse(arr, 0, arr.length - 1);
  reverse(arr, 0, k - 1);
  reverse(arr, k, arr.length - 1);
  return arr;
}

console.log(rotate([1, 2, 3, 4, 5], 2)); // [4, 5, 1, 2, 3]
