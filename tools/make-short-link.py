#!/usr/bin/env python3
"""Make qualhalla.com/s/<name>/ point at a stack or ritual shared from the app.

  python3 tools/make-short-link.py starseed 'https://qualhalla.com/s/#1...'

Share the stack as a link from the app, run this, then commit and push s/<name>/.
"""
import base64, html, json, pathlib, re, sys, zlib

if len(sys.argv) != 3:
    sys.exit(__doc__)
slug, link = sys.argv[1], sys.argv[2]
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
    sys.exit("Use lowercase letters, numbers and dashes for the name, like heart-opener.")
found = re.search(r"#1([A-Za-z0-9_-]+)", link)
if not found:
    sys.exit("That doesn't look like a share link from the app.")
packed = found.group(1)
try:
    data = json.loads(zlib.decompress(
        base64.urlsafe_b64decode(packed + "=" * (-len(packed) % 4)), -15))
except (ValueError, zlib.error):
    sys.exit("The link is incomplete. Copy the whole thing.")
name = data.get("name") or slug
title = html.escape(name, quote=True)
folder = pathlib.Path(__file__).resolve().parent.parent / "s" / slug
folder.mkdir(exist_ok=True)
(folder / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Woo Woo</title>
<meta property="og:title" content="{title}">
<meta property="og:description" content="Open it in Woo Woo Frequency Generator.">
<script>location.replace("/s/#1{packed}")</script>
</head>
<body><a href="/s/#1{packed}">Open {title}</a></body>
</html>
""", encoding="utf-8")
print(f"{name}: https://qualhalla.com/s/{slug}/")
