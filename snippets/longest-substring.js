// Longest substring without repeating characters.
// Sliding window: move right, and when a character repeats,
// move left past its previous position.

function longestSubstring(s) {
  const lastSeen = new Map();
  let left = 0;
  let best = 0;
  for (let right = 0; right < s.length; right++) {
    const ch = s[right];
    if (lastSeen.has(ch) && lastSeen.get(ch) >= left) {
      left = lastSeen.get(ch) + 1;
    }
    lastSeen.set(ch, right);
    best = Math.max(best, right - left + 1);
  }
  return best;
}

console.log(longestSubstring('abcabcbb')); // 3
console.log(longestSubstring('pwwkew')); // 3
