const { createHash } = require("node:crypto");
const { createReadStream } = require("node:fs");

function sha256File(path) {
  return new Promise((resolve, reject) => {
    const hash = createHash("sha256");
    createReadStream(path)
      .on("data", (chunk) => hash.update(chunk))
      .on("error", reject)
      .on("end", () => resolve(hash.digest("hex")));
  });
}

module.exports = { sha256File };
// Reviewed 2026-04-04
