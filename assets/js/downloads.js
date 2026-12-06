/* XFSA downloads page: renders downloads/releases.json (edit that file to publish a release). */
(function () {
  "use strict";
  var latestEl = document.getElementById("dl-latest");
  var prevSection = document.getElementById("previous");
  var prevBody = document.getElementById("dl-prev");
  var hashCmd = document.getElementById("dl-hashcmd");
  var docsWrap = document.getElementById("dl-docs-wrap");
  var docsEl = document.getElementById("dl-docs");

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fmtDate(s) {
    if (!s) return "";
    var d = new Date(s + (s.length === 10 ? "T00:00:00" : ""));
    return isNaN(d) ? s : d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  }
  // Only links on the official download domain are shown (never the r2.dev development URL)
  function safeUrl(u) { return /^https:\/\/downloads\.xploit-security\.com\//i.test(u || "") ? u : ""; }
  function contactBlock(msg) {
    return '<div class="dl-card"><h2>' + esc(msg) + "</h2><p>Please email <a class=\"text-red\" href=\"mailto:hello@xploit-security.com?subject=XFSA%20download%20link\">hello@xploit-security.com</a> or message us on <a class=\"text-red\" href=\"https://wa.me/14073074965\" target=\"_blank\" rel=\"noopener\">WhatsApp</a> and we'll send your download link right away.</p></div>";
  }

  function renderDocs(docs) {
    docs = (docs || []).filter(function (x) { return safeUrl(x.url); });
    if (!docs.length || !docsEl) return;
    docsEl.innerHTML = docs.map(function (x) {
      var meta = [x.format || "PDF", x.version ? "v" + x.version : "", x.size_mb ? x.size_mb + " MB" : ""].filter(Boolean).join(" · ");
      return '<div class="dl-doc"><div class="dl-doc-ico" aria-hidden="true">PDF</div><div class="dl-doc-body"><h3>' + esc(x.title) + "</h3>" +
        (x.description ? "<p>" + esc(x.description) + "</p>" : "") + '<span class="dl-doc-meta">' + esc(meta) + "</span></div>" +
        '<div class="dl-doc-actions"><a class="btn btn-ghost btn-sm" href="' + esc(x.url) + '" target="_blank" rel="noopener">View</a>' +
        '<a class="btn btn-primary btn-sm" href="' + esc(x.url) + '" download="' + esc(x.file || "") + '">Download</a></div></div>';
    }).join("");
    docsWrap.hidden = false;
  }

  function render(data) {
    renderDocs(data && data.documents);
    var list = (data && data.releases) || [];
    if (!list.length) { latestEl.innerHTML = contactBlock("No release is published yet."); return; }
    var r = list[0];
    var link = safeUrl(r.url);
    var notes = (r.notes || []).filter(Boolean);
    var meta = [
      ["Version", r.version], ["Released", fmtDate(r.released)], ["File", r.file],
      ["Size", r.size_mb ? r.size_mb + " MB" : ""], ["Platform", r.platform]
    ].filter(function (x) { return x[1]; });

    var html = '<div class="dl-card reveal in">' +
      '<div class="dl-head"><div><span class="badge-latest">LATEST</span><h2>' + esc(r.product || "Xploit Firewall Security Analyzer") + " " + esc(r.version) + "</h2></div>" +
      (link
        ? '<a class="btn btn-primary btn-lg" href="' + esc(link) + '" download="' + esc(r.file) + '" rel="noopener" id="dl-btn">Download ' + esc(r.file) + "</a>"
        : '<a class="btn btn-ghost" href="mailto:hello@xploit-security.com?subject=XFSA%20download%20link">Request download link</a>') +
      "</div>" +
      '<dl class="dl-meta">' + meta.map(function (m) { return "<div><dt>" + esc(m[0]) + "</dt><dd>" + esc(m[1]) + "</dd></div>"; }).join("") + "</dl>";
    if (r.sha256) {
      html += '<div class="dl-hash"><span>SHA-256</span><code id="dl-sha">' + esc(r.sha256.toLowerCase()) + '</code><button type="button" class="btn btn-ghost btn-sm" id="dl-copy">Copy</button></div>';
    }
    if (notes.length) {
      html += '<div class="dl-notes"><h3>What\'s new</h3><ul class="check-list">' + notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul></div>";
    }
    if (!link) html += '<p class="note">The download for this version is being prepared. Contact us and we\'ll send it directly.</p>';
    html += "</div>";
    latestEl.innerHTML = html;

    if (hashCmd && r.file) hashCmd.textContent = "Get-FileHash .\\" + r.file + " -Algorithm SHA256";
    var copy = document.getElementById("dl-copy");
    if (copy) copy.addEventListener("click", function () {
      var t = document.getElementById("dl-sha").textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
        copy.textContent = "Copied"; setTimeout(function () { copy.textContent = "Copy"; }, 1800);
      }).catch(function () { copy.textContent = "Select & copy"; });
    });

    var older = list.slice(1);
    if (older.length && prevSection) {
      prevBody.innerHTML = older.map(function (o) {
        var l = safeUrl(o.url);
        return "<tr><td>" + esc(o.version) + "</td><td>" + esc(fmtDate(o.released)) + "</td><td>" + esc(o.file) + "</td><td>" +
          (l ? '<a class="text-red" href="' + esc(l) + '" download="' + esc(o.file) + '">Download</a>' : "On request") + "</td></tr>";
      }).join("");
      prevSection.hidden = false;
    }
  }

  fetch("releases.json", { cache: "no-store" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(render)
    .catch(function () {
      latestEl.innerHTML = contactBlock(window.location.protocol === "file:"
        ? "Releases load once the page is online."
        : "We couldn't load the release list right now.");
    });
})();
