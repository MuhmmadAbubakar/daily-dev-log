# CSS grid basics

- `display: grid` turns a container into rows and columns you control.
- `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr))` makes cards wrap on their own, no media query needed for the basic case.
- `gap` handles spacing between tracks, so margins on children are usually not needed.
- `1fr` means one share of the leftover space.

Check the narrow phone width first. If it works there, wider screens are easy.
