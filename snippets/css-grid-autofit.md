# Responsive grid without media queries

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
}
```

Cards wrap on their own as the container shrinks. `minmax` sets the smallest useful card width, and `1fr` shares leftover space evenly.
