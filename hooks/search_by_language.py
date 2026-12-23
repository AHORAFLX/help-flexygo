"""Give each language its own search index.

mkdocs_static_i18n merges every language into one index, so readers got results
in the other language. The Spanish index stays at the root and the English one
goes to en/search; overrides/main.html points the English pages to it.
"""
import json
from pathlib import Path

from mkdocs.plugins import event_priority

PREFIX = "en/"


# Runs after mkdocs_static_i18n (-100), which writes the merged index
@event_priority(-200)
def on_post_build(config, **kwargs):
    site = Path(config.site_dir)
    source = site / "search" / "search_index.json"
    index = json.loads(source.read_text(encoding="utf-8"))

    # The merged index repeats the entries of the default language
    entries = {entry["location"]: entry for entry in index["docs"]}.values()
    spanish = [e for e in entries if not e["location"].startswith(PREFIX)]
    english = [
        {**e, "location": e["location"][len(PREFIX):]}
        for e in entries
        if e["location"].startswith(PREFIX)
    ]

    for docs, target in ((spanish, source), (english, site / PREFIX / "search" / "search_index.json")):
        target.parent.mkdir(parents=True, exist_ok=True)
        content = json.dumps({**index, "docs": docs}, ensure_ascii=False, separators=(",", ":"))
        target.write_text(content, encoding="utf-8")
