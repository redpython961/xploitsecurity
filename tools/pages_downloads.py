"""Hidden XFSA downloads page (not in the menu, not in the sitemap, noindex).
The page reads downloads/releases.json at runtime, so a new release only needs that JSON edited."""
import os, json
from lib import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STARTER_RELEASES = json.loads(r"""{
    "_help": "Edit this file to publish a release. Newest release first. Each release lists its download packages (MSI, ZIP). Use only https://downloads.xploit-security.com/ links. SHA-256 in PowerShell: (Get-FileHash .\\XploitFSA-2.1.9-x64.msi -Algorithm SHA256).Hash",
    "releases": [
        {
            "product": "Xploit Firewall Security Analyzer",
            "version": "2.1.9",
            "released": "2026-12-05",
            "platform": "Windows 64-bit (x64)",
            "notes": [],
            "packages": [
                {
                    "format": "MSI",
                    "label": "MSI installer",
                    "recommended": true,
                    "description": "Standard Windows installer. Recommended for most users.",
                    "file": "XploitFSA-2.1.9-x64.msi",
                    "url": "https://downloads.xploit-security.com/XploitFSA-2.1.9-x64.msi",
                    "size_mb": 56.3,
                    "sha256": "ee0624290a3d55023e36ac54e99e80d87396941aff29f406bd6c966b06cb2597"
                },
                {
                    "format": "ZIP",
                    "label": "ZIP archive",
                    "recommended": false,
                    "description": "The same release as a ZIP archive, for networks or browsers that block .msi downloads. Extract it before installing.",
                    "file": "XploitFSA-2.1.9-x64.zip",
                    "url": "https://downloads.xploit-security.com/XploitFSA-2.1.9-x64.zip",
                    "size_mb": 55.3,
                    "sha256": "eb11c508ca91ff553a51f0eea3badf3a0c783ceda2bb2af843b531a731b901ca"
                }
            ]
        }
    ],
    "documents": [
        {
            "title": "XFSA Desktop End User Manual",
            "description": "Installation, activation, running assessments and understanding your reports.",
            "version": "1.0",
            "file": "XFSA_Desktop_End_User_Manual_v1.0.pdf",
            "url": "https://downloads.xploit-security.com/XFSA_Desktop_End_User_Manual_v1.0.pdf",
            "size_mb": 10.8,
            "format": "PDF"
        }
    ]
}""")


def ensure_releases_json():
    """Create downloads/releases.json once. Never overwrite it: it's edited by hand on GitHub."""
    p = os.path.join(ROOT, "downloads", "releases.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        with open(p, "w", encoding="utf-8") as f:
            json.dump(STARTER_RELEASES, f, indent=2, ensure_ascii=False)


def downloads():
    ensure_releases_json()
    d = 1
    path = "downloads/"
    body = f'''<section class="page-hero grid-bg"><div class="container">
<span class="eyebrow">Client downloads · Xploit Firewall Security Analyzer</span>
<h1>Download XFSA</h1>
<p class="lead">Thank you for registering. Download the latest XFSA desktop installer (MSI or ZIP) and the End User Manual below, verify the installer, and activate it with the license or trial key we sent you.</p>
<div class="trust-row"><span>{icon("check")}Windows 64-bit</span><span>{icon("check")}Verified with SHA-256</span><span>{icon("check")}Licensed per firewall</span></div>
</div></section>

<section class="section"><div class="container">
<div id="dl-latest" aria-live="polite">
  <div class="dl-card"><p class="muted">Loading the latest release…</p></div>
</div>
<div id="dl-docs-wrap" hidden>
  <h2 class="dl-sub">Documentation</h2>
  <div class="dl-docs" id="dl-docs"></div>
</div>
<noscript><div class="dl-card"><p>This page needs JavaScript to list releases. Please email <a class="text-red" href="mailto:{SITE["email"]}">{SITE["email"]}</a> for your download link.</p></div></noscript>
</div></section>

<section class="section section-alt"><div class="container">
{section_head("Installation", "Install in four steps.")}
<div class="steps">
<div class="step reveal"><span class="num">01</span><h3>Download</h3><p>Download the MSI installer, or the ZIP archive if your network blocks .msi files, then extract it.</p></div>
<div class="step reveal"><span class="num">02</span><h3>Verify</h3><p>Check the file's SHA-256 matches the value on this page (command below), and that the installer's digital signature shows Xploit Cyber Security Services.</p></div>
<div class="step reveal"><span class="num">03</span><h3>Install</h3><p>Run the MSI on a Windows 64-bit machine with administrator rights and follow the setup wizard.</p></div>
<div class="step reveal"><span class="num">04</span><h3>Activate</h3><p>Open XFSA and enter the license or trial key from your welcome email. The End User Manual covers activation and your first assessment step by step.</p></div>
</div>
<div class="split" style="margin-top:40px;align-items:start">
<div class="card reveal"><h3>Verify the download (PowerShell)</h3>
<p>Run this in the folder where you saved the file and compare the result with the SHA-256 shown for the file you downloaded:</p>
<pre class="code" id="dl-hashcmd">Get-FileHash .\\XploitFSA-x64.msi -Algorithm SHA256</pre>
<p class="small muted">To check the signature: right-click the MSI → Properties → Digital Signatures.</p></div>
<div class="card reveal"><h3>Need help?</h3>
<p>Our team can help with installation, activation or your first assessment.</p>
<div class="footer-contact" style="margin-top:14px">
<a href="mailto:{SITE["email"]}">{icon("mail")}{SITE["email"]}</a>
<a href="{SITE["wa"]}" target="_blank" rel="noopener">{icon("message")}WhatsApp {SITE["wa_display"]}</a></div>
<p class="note">This page is for registered XFSA clients. Please don't share the link. Your license key controls access to the product.</p></div>
</div>
</div></section>

<section class="section" id="previous" hidden><div class="container">
{section_head("Previous versions", "Earlier releases.")}
<div class="table-wrap reveal"><table class="data"><caption class="sr-only">Previous XFSA versions</caption>
<thead><tr><th scope="col">Version</th><th scope="col">Released</th><th scope="col">File</th><th scope="col">Download</th></tr></thead><tbody id="dl-prev"></tbody></table></div>
</div></section>
<script src="{url(d, "assets/js/downloads.js")}" defer></script>'''
    html_ = page(d, path, "XFSA Downloads", "Download the Xploit Firewall Security Analyzer (XFSA) desktop installer. For registered clients.",
                 body, robots="noindex,nofollow")
    html_ = html_.replace('<meta name="theme-color"', '<meta name="referrer" content="no-referrer">\n<meta name="theme-color"', 1)
    return path, html_


ALL = []  # deliberately not part of the normal page list: built separately and kept out of the sitemap
