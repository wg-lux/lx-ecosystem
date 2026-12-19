// Templater user script, used in templates as `<% tp.user.ecosystem_release() %>`.
//
// Returns the newest ecosystem release tag (vYYYY.MM.N) of the hub repository
// that contains this vault, so new workshop and how-to notes pin the release
// they were written for. Falls back to a placeholder when git is unavailable
// (Obsidian mobile, no tags fetched yet).
const { execFileSync } = require("child_process");

function ecosystem_release() {
  try {
    // The vault is docs/; git finds the repository from there.
    const vault = app.vault.adapter.getBasePath();
    const tag = execFileSync("git", ["describe", "--tags", "--abbrev=0", "--match", "v[0-9]*"], {
      cwd: vault,
      encoding: "utf8",
      timeout: 5000,
    }).trim();
    return tag || "vYYYY.MM.N";
  } catch (error) {
    return "vYYYY.MM.N";
  }
}

module.exports = ecosystem_release;
