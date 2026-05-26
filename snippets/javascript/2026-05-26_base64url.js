function decodeBase64Url(input) {
  const padded = input.replace(/-/g, "+").replace(/_/g, "/");
  return Buffer.from(padded, "base64").toString("utf8");
}

module.exports = { decodeBase64Url };
// Reviewed 2026-05-26
