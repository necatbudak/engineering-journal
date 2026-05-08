class LRUCache {
  constructor(limit = 64) {
    this.limit = limit;
    this.items = new Map();
  }

  get(key) {
    if (!this.items.has(key)) return undefined;
    const value = this.items.get(key);
    this.items.delete(key);
    this.items.set(key, value);
    return value;
  }

  set(key, value) {
    if (this.items.has(key)) this.items.delete(key);
    this.items.set(key, value);
    if (this.items.size > this.limit) {
      this.items.delete(this.items.keys().next().value);
    }
  }
}

module.exports = { LRUCache };
// Reviewed 2026-05-08
