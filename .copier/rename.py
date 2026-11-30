"""Replace the template's names and titles with the project's. Runs inside the generated module."""

from pathlib import Path
import sys

module_type, project_name, project_slug = sys.argv[1:4]


def package_name(old):
    return (f'"name": "{old}"', f'"name": "{project_slug}-{module_type}"')


REPLACEMENTS = {
    "project": {
        "stack/docker-compose.yml": [("name: refarch-stack", f"name: {project_slug}-stack")],
    },
    "frontend": {
        "index.html": [("<title>refarch-frontend</title>", f"<title>{project_name}</title>")],
        "package.json": [package_name("refarch-frontend")],
        "package-lock.json": [package_name("refarch-frontend")],
    },
    "webcomponent": {
        "index.html": [("<title>refarch-webcomponent</title>", f"<title>{project_name}</title>")],
        "package.json": [package_name("refarch-webcomponent")],
        "package-lock.json": [package_name("refarch-webcomponent")],
    },
    "docs": {
        "index.md": [('name: "RefArch Docs Template"', f'name: "{project_name}"')],
        ".vitepress/config.mts": [('title: "RefArch Docs Template"', f'title: "{project_name}"')],
        "package.json": [package_name("refarch-templates-docs")],
        "package-lock.json": [package_name("refarch-templates-docs")],
    },
}

for file, pairs in REPLACEMENTS.get(module_type, {}).items():
    path = Path(file)
    # the project may have deleted it
    if not path.exists():
        continue
    text = path.read_text()
    for old, new in pairs:
        text = text.replace(old, new)
    path.write_text(text)
