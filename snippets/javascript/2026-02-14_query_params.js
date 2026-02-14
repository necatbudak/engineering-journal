function readParams(url) {
  const parsed = new URL(url);
  return Object.fromEntries(parsed.searchParams.entries());
}

module.exports = { readParams };
// Reviewed 2026-02-14
