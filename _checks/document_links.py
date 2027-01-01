"""Check the public legal document contract across all three working trees."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
mobile = (root.parent / "mobile/constants/legal.ts").read_text()
layout = (root / "_layouts/default.html").read_text()
errors = []
for slug, name in (("terms", "TERMS"), ("privacy", "PRIVACY"), ("usage-analytics", "USAGE_ANALYTICS")):
    url = f"https://roomeightapp.com/{slug}/"
    metadata = (root / f"{slug}.md").read_text().split("---", 2)[1]
    if f"canonical_url: {url}" not in metadata.splitlines():
        errors.append(f"{slug} front matter")
    if not re.search(rf"export const {name}_URL\s*=\s*['\"]{re.escape(url)}['\"]", mobile):
        errors.append(f"{slug} mobile link")
    page = (root.parent / "website" / slug / "index.html").read_text()
    if f'<link rel="canonical" href="{url}">' not in page:
        errors.append(f"{slug} website metadata")

if "page.canonical_url | default: local_url" not in layout or layout.count("{{ canonical | escape }}") != 2:
    errors.append("mirror canonical and Open Graph metadata")
if errors:
    raise SystemExit("Check " + ", ".join(errors))
print("Legal document addresses match across legal, website and mobile.")
