# map, filter, reduce

Quick notes from practice:

- `map` changes every item and returns a new array.
- `filter` keeps only items that pass a condition.
- `reduce` combines an array into one value, like a total.

```js
const marks = [45, 67, 82, 39, 90];
const increased = marks.map(m => m + 5);
const passing = increased.filter(m => m >= 50);
const total = increased.reduce((sum, m) => sum + m, 0);
```
