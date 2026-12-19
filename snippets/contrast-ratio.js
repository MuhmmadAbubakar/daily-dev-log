// WCAG contrast ratio between two hex colours.
// Body text should be at least 4.5:1, large text at least 3:1.
function luminance(hex) {
  const rgb = hex.replace('#', '').match(/.{2}/g).map((h) => {
    const c = parseInt(h, 16) / 255;
    return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2];
}

function contrastRatio(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return ((hi + 0.05) / (lo + 0.05)).toFixed(2);
}

// contrastRatio('#ffffff', '#5b1220') -> high, readable
