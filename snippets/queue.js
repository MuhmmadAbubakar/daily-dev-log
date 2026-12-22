// A small queue with a head index, so dequeue stays O(1)
// instead of shifting the whole array each time.
class Queue {
  constructor() {
    this.items = [];
    this.head = 0;
  }
  enqueue(value) {
    this.items.push(value);
  }
  dequeue() {
    if (this.head >= this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  get size() {
    return this.items.length - this.head;
  }
}

const q = new Queue();
q.enqueue('first');
q.enqueue('second');
console.log(q.dequeue(), q.size); // first 1
