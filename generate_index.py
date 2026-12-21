"""Generate portable static indexes for the Maven repository in docs/."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import subprocess
from urllib.parse import quote

SITE = Path("docs")
GROUP = SITE / "com/tozyx/actionlimits"
TODAY = datetime.now(timezone.utc).date().isoformat()


def modified_dates():
    # Use commit dates, since checkout timestamps change on every CI run.
    log = subprocess.check_output(
        ["git", "log", "--format=@%ct", "--name-only", "--", "docs/com"], text=True
    )
    dates = {}
    for line in log.splitlines():
        if line.startswith("@"):
            date = datetime.fromtimestamp(int(line[1:]), timezone.utc).date().isoformat()
        elif line:
            dates.setdefault(Path(line), date)
    for path in subprocess.check_output(
        ["git", "diff", "--name-only", "HEAD", "--", "docs/com"], text=True
    ).splitlines():
        dates[Path(path)] = TODAY
    return dates


def home():
    modules = sorted(p for p in GROUP.iterdir() if p.is_dir())
    links = " · ".join(
        f'<a href="{quote(p.relative_to(SITE).as_posix())}/">{escape(p.name)}</a>'
        for p in modules
    )
    return f"""<section>
<h2>Action Limits</h2>
<p>{links}</p>
<p>Primary · <a href="https://tozyx.github.io/maven/">GitHub Pages</a><br>
Mirror · <a href="https://tozyx-maven.pages.dev/">Cloudflare Pages</a></p>
<details><summary>Gradle repository</summary>
<pre>repositories {{
    maven {{
        url = uri(providers.gradleProperty('tozyx_maven_url').getOrElse('https://tozyx.github.io/maven/'))
        content {{ includeGroup 'com.tozyx.actionlimits' }}
    }}
}}</pre>
<p>To switch to the mirror, add this line to <code>gradle.properties</code> and reload Gradle.</p>
<pre>tozyx_maven_url=https://tozyx-maven.pages.dev/</pre></details>
</section>"""


def render(folder, dates):
    parts = folder.relative_to(SITE).parts
    prefix = "../" * len(parts) or "./"
    path = "/" + "".join(f"{escape(p)}/" for p in parts)
    entries = [p for p in folder.iterdir() if p.name != "index.html"]
    if not parts:
        entries = [p for p in entries if p.is_dir()]
    rows = []
    if parts:
        rows.append('<tr><td><a href="../">../</a></td><td></td><td></td></tr>')
    updated = ""
    for p in sorted(entries, key=lambda p: (not p.is_dir(), p.name)):
        directory = p.is_dir()
        suffix = "/" if directory else ""
        date = render(p, dates) if directory else dates.get(p, TODAY)
        updated = max(date, updated)
        size = "—" if directory else f"{p.stat().st_size:,}"
        cls = "dir" if directory else "file"
        rows.append(f'<tr><td><a class="{cls}" href="{quote(p.name)}{suffix}">'
                    f'{escape(p.name)}{suffix}</a></td><td>{date}</td><td>{size}</td></tr>')
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Index of {path} · Tozyx Maven</title>
<link rel="icon" type="image/png" href="{prefix}icon.png">
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
<header><a class="brand" href="{prefix}"><img src="{prefix}icon.png" alt="" width="42" height="42">Tozyx Maven</a>
<nav><a href="https://github.com/tozyx/ActionLimits/wiki/API">API guide</a>
<a href="https://github.com/tozyx/maven">GitHub</a></nav></header>
<main>
<h1>Index of {path}</h1>
<table>
<thead><tr><th>Name</th><th>Modified (UTC)</th><th>Bytes</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody>
</table>
{home() if not parts else ""}
</main>
</body>
</html>
"""
    (folder / "index.html").write_text(page, encoding="utf-8", newline="\n")
    return updated


if __name__ == "__main__":
    render(SITE, modified_dates())
