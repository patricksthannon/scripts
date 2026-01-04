# -*- coding: utf-8 -*-
import json
from datetime import datetime

def to_unix(ts):
    if not ts:
        return 0
    try:
        return int(datetime.fromisoformat(ts.replace("Z", "")).timestamp())
    except Exception:
        return 0

with open("backup.json", "r", encoding="utf-8") as f:
    data = json.load(f)

collections = data.get("collections", [])

print("""<!DOCTYPE NETSCAPE-Bookmark-file-1>
<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">
<TITLE>Bookmarks</TITLE>
<H1>Bookmarks</H1>
<DL><p>""")

for col in collections:
    col_name = col.get("name", "Unsorted")
    col_date = to_unix(col.get("createdAt"))

    # Collection folder
    print(f'  <DT><H3 ADD_DATE="{col_date}">{col_name}</H3>')
    print("  <DL><p>")

    for b in col.get("links", []):
        url = b.get("url")
        if not url:
            continue

        title = b.get("name") or url
        desc = b.get("description") or ""
        add_date = to_unix(b.get("createdAt"))

        # Tags
        # Linkwarden tags look like: [{ "id": ..., "name": "linux" }]
        tags = []
        for t in b.get("tags", []):
            name = t.get("name")
            if name:
                tags.append(name)

        tag_attr = f' TAGS="{",".join(tags)}"' if tags else ""

        print(
            f'    <DT><A HREF="{url}" ADD_DATE="{add_date}"{tag_attr}>{title}</A>'
        )
        if desc:
            print(f'    <DD>{desc}')

    print("  </DL><p>")

print("</DL><p>")
