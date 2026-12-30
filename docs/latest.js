// Shows the version and date of the latest release, and points the download
// button at its installer. Without it the button opens the latest release page.
(function () {
  var line = document.getElementById("version");
  var button = document.getElementById("download");
  if (!line || !button || !window.fetch) return;

  fetch("https://api.github.com/repos/S-100ExpertTeam/khoa-s100-viewer/releases/latest", {
    headers: { Accept: "application/vnd.github+json" }
  })
    .then(function (response) { return response.ok ? response.json() : null; })
    .then(function (release) {
      if (!release || !release.tag_name) return;
      var version = String(release.tag_name).replace(/^v/i, "");
      var date = String(release.published_at || "").slice(0, 10);
      var installer = (release.assets || []).filter(function (asset) {
        return /\.exe$/i.test(asset.name);
      })[0];
      if (installer && /^https:\/\/github\.com\//.test(installer.browser_download_url)) {
        button.href = installer.browser_download_url;
      }
      var text = line.getAttribute("data-template") || "{version} ({date})";
      line.textContent = text.replace("{version}", version).replace("{date}", date);
    })
    .catch(function () {});
})();
