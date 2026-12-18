from pathlib import Path
import re
import sys

template_type, java_package, project_slug, module_name = sys.argv[1:5]

OLD_GROUP = "de.muenchen.oss.refarch"
old_package = f"{OLD_GROUP}.{template_type}"
new_group = java_package.rsplit(".", 1)[0]
OLD_APP = "MicroServiceApplication"
new_app = "".join(part.capitalize() for part in re.split(r"[^A-Za-z0-9]+", f"{project_slug}-{module_name}")) + "Application"

for app in Path("src/main/java").rglob(f"{OLD_APP}.java"):
    app.replace(app.with_name(f"{new_app}.java"))

# Full package only: the bare OLD_GROUP is also the groupId of the external refarch-pmd dependency.
for path in Path("src").rglob("*"):
    if path.is_file() and path.suffix in {".java", ".yml", ".yaml", ".properties", ".xml"}:
        text = path.read_text()
        new_text = text.replace(old_package, java_package)
        if path.suffix == ".java":
            new_text = new_text.replace(OLD_APP, new_app)
        if new_text != text:
            path.write_text(new_text)

for yml in Path("src/main/resources").glob("application*.yml"):
    yml.write_text(yml.read_text().replace(f"{OLD_GROUP}:", f"{new_group}:"))

# Only the project's own groupId, which is directly followed by its artifactId.
pom = Path("pom.xml")
text, count = re.subn(
    rf"<groupId>{re.escape(OLD_GROUP)}</groupId>(\s*)<artifactId>refarch-{template_type}</artifactId>",
    rf"<groupId>{new_group}</groupId>\1<artifactId>{project_slug}-{template_type}</artifactId>",
    pom.read_text(),
    count=1,
)
if count != 1:
    sys.exit("replace.py: project groupId not found in pom.xml")
pom.write_text(text.replace(f"<name>refarch-{template_type}</name>", f"<name>{project_slug}-{template_type}</name>", 1))

for root in (Path("src/main/java"), Path("src/test/java")):
    old_dir = root / old_package.replace(".", "/")
    new_dir = root / java_package.replace(".", "/")
    if not old_dir.exists() or old_dir == new_dir:
        continue
    # Move file by file: on `copier update` the template is rendered again into the project,
    # where new_dir already exists, so the folders have to be merged.
    for file in [f for f in old_dir.rglob("*") if f.is_file()]:
        target = new_dir / file.relative_to(old_dir)
        target.parent.mkdir(parents=True, exist_ok=True)
        file.replace(target)
    # remove the now empty folders, from the deepest up to the de/muenchen/... parents
    for folder in [*sorted(old_dir.rglob("*"), reverse=True), old_dir, *old_dir.parents]:
        if folder == root:
            break
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
