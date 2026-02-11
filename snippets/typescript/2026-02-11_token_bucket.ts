export class TokenBucket {
  private tokens: number;

  constructor(
    private readonly capacity: number = 22,
    private readonly refillPerSecond: number = 2,
    private last = Date.now(),
  ) {
    this.tokens = capacity;
  }

  take(amount = 1): boolean {
    const now = Date.now();
    const elapsed = (now - this.last) / 1000;
    this.tokens = Math.min(this.capacity, this.tokens + elapsed * this.refillPerSecond);
    this.last = now;
    if (this.tokens < amount) return false;
    this.tokens -= amount;
    return true;
  }
}
// Reviewed 2026-02-11
