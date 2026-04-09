from pathlib import Path

INSPECTION_FOLDER = Path(
    r"C:\Users\A\Desktop\wind_blade_damage_project\inspection_45_T6_65d76edc-252a-4298-9e0d-a6260c2740c7"
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

deleted_count = 0
kept_count = 0
unknown_count = 0

for file_path in INSPECTION_FOLDER.rglob("*"):
    if not file_path.is_file():
        continue

    if file_path.suffix.lower() not in IMAGE_EXTENSIONS:
        continue

    name_upper = file_path.name.upper()

    if "_V_" in name_upper:
        kept_count += 1
        continue

    if "_T_" in name_upper:
        file_path.unlink()
        deleted_count += 1
        print(f"Deleted thermal: {file_path}")
    else:
        unknown_count += 1
        print(f"Skipped unknown naming pattern: {file_path}")

print("\nDone.")
print(f"Kept visible images: {kept_count}")
print(f"Deleted thermal images: {deleted_count}")
print(f"Skipped unknown files: {unknown_count}")