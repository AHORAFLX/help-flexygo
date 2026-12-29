"""Split the updater folder in two menu sections, keeping the address of every page.

The menu follows the folders, but the guides on what to prepare before an update are
not about the updater itself. They can't move to another folder: published packages,
the news and the release notes link to them. So only the menu changes.
"""
from pathlib import PurePosixPath

from mkdocs.plugins import event_priority
from mkdocs.structure.nav import Section

FOLDER = "1Deployment/3Updater"
TITLES = {
    "es": ("Antes de actualizar", "Recomendaciones", "Guías paso a paso"),
    "en": ("Before you update", "Recommendations", "Step-by-step guides"),
}
# What to check in every version, all in one page
BEFORE = ["UpgradeNotes"]
# What is recommended for any version
RECOMMENDED = ["DocumentsOutsideCustom", "LogTables"]
# The guides that page links to: a new version adds its own here
GUIDES = ["Net10Runtime", "JQuery3", "SecurityChanges"]
UPDATER = ["VersionManagement", "UpdateFlow", "DockerUpdate"]


def _name(item):
    if not getattr(item, "is_page", False):
        return None
    path = PurePosixPath(item.file.src_uri)
    return path.name.split(".")[0] if str(path.parent) == FOLDER else None


def _find(items):
    for position, item in enumerate(items):
        if item.is_section:
            if any(_name(child) for child in item.children):
                return items, position
            found = _find(item.children)
            if found:
                return found
    return None


# Runs after mkdocs_static_i18n (-100), which translates the menu
@event_priority(-200)
def on_nav(nav, config, files, **kwargs):
    found = _find(nav.items)
    if not found:
        return nav
    siblings, position = found
    updater = siblings[position]
    pages = {_name(child): child for child in updater.children if _name(child)}

    titles = TITLES.get(str(config.theme.get("language", "es"))[:2], TITLES["es"])

    def section(title, names, parent):
        made = Section(title, [pages[name] for name in names if name in pages])
        made.parent = parent
        for page in made.children:
            page.parent = made
        return made

    before = section(titles[0], BEFORE, updater.parent)
    before.children.append(section(titles[1], RECOMMENDED, before))
    before.children.append(section(titles[2], GUIDES, before))

    # A new page of the folder stays in the updater section
    rest = [child for child in updater.children if _name(child) not in BEFORE + RECOMMENDED + GUIDES + UPDATER]
    updater.children = [pages[name] for name in UPDATER if name in pages] + rest
    siblings.insert(position, before)

    # Previous and next follow the new order
    ordered = []

    def walk(items):
        for item in items:
            if item.is_page:
                ordered.append(item)
            elif item.is_section:
                walk(item.children)

    walk(nav.items)
    for index, page in enumerate(ordered):
        page.previous_page = ordered[index - 1] if index else None
        page.next_page = ordered[index + 1] if index + 1 < len(ordered) else None
    nav.pages[:] = ordered
    return nav
