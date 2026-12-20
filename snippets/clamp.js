// Keep a number inside a range.
// Useful for sliders, opacity, and scroll progress values.
export function clamp(value, min, max) {
  return Math.min(max, Math.max(min, value));
}

// clamp(120, 0, 100) -> 100
// clamp(-5, 0, 100) -> 0
