from pathlib import Path

from pathlib import Path

SRC_DIR = Path("data_original/leaves")

def rename_images():
    for class_dir in sorted(SRC_DIR.iterdir()):
        if not class_dir.is_dir():
            continue

        files = sorted(class_dir.glob("*.jpg"))

        for i, f in enumerate(files, start=1):
            new_name = f"{class_dir.name}_{i:03d}_a.jpg"
            f.rename(f.with_name(new_name))

        print(class_dir.name, len(files))


if __name__ == "__main__":
    rename_images()