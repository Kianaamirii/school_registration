"""Install the final UI/features update in an EXISTING school_registration project.
Existing models, migrations, settings, and SQLite data are intentionally untouched.
"""
from datetime import datetime
from pathlib import Path
import shutil
import sys

package_dir = Path(__file__).resolve().parent
project_dir = package_dir.parent
files_dir = package_dir / "files"

if not (project_dir / "manage.py").is_file():
    print("ERROR: Unzip the school_final_update folder directly inside your school_registration project.")
    print("Expected: school_registration\\school_final_update\\apply_update.py")
    print("Current directory:", project_dir)
    sys.exit(1)

required = ["accounts", "academics", "admissions", "pages", "config", "templates", "static"]
missing = [p for p in required if not (project_dir / p).is_dir()]
if missing:
    print("ERROR: Project folders missing:", ", ".join(missing))
    sys.exit(1)

backup_dir = project_dir / ("_backup_before_final_update_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
changes = 0

for source in sorted(files_dir.rglob("*")):
    if not source.is_file():
        continue
    relative = source.relative_to(files_dir)
    dest = project_dir / relative
    if dest.exists():
        old = backup_dir / relative
        old.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dest, old)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
    changes += 1

print("SUCCESS:", changes, "project files updated.")
print("Current database, models, migration files, and settings.py were NOT overwritten.")
if backup_dir.exists():
    print("Previous modified files backed up at:", backup_dir)
else:
    print("No earlier files needed backup.")
settings = (project_dir / 'config' / 'settings.py').read_text(encoding='utf-8')
for needle in ('"accounts"', '"academics"', '"admissions"', '"pages"', 'AUTH_USER_MODEL'):
    if needle.strip('"') not in settings:
        print("WARNING: Please check config/settings.py for", needle)
print("NEXT: python manage.py check")
print("NEXT: python manage.py runserver")
