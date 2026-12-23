// A tiny stack with a fixed capacity.
// Useful when you want overflow to fail loudly instead of growing forever.
class Stack {
  constructor(capacity = Infinity) {
    this.capacity = capacity;
    this.items = [];
  }
  push(value) {
    if (this.items.length >= this.capacity) throw new Error('Stack overflow');
    this.items.push(value);
  }
  pop() { return this.items.pop(); }
  peek() { return this.items[this.items.length - 1]; }
  get size() { return this.items.length; }
  get isEmpty() { return this.items.length === 0; }
}

const s = new Stack(3);
s.push('a'); s.push('b');
console.log(s.peek()); // b
console.log(s.pop()); // b
