# Focused Shiba barista pouring a perfect rosetta — entry writer.
# Copies the original 1024x1024 picture beside this file to the
# grader output path, byte for byte, on every run.
import os
import shutil
from pathlib import Path


def picture_path() -> Path:
    here = Path(__file__).resolve().parent
    for candidate in (here / "entry.jpg", Path.cwd() / "entry.jpg"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.jpg not found beside main.py")


def main() -> None:
    source = picture_path()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    with source.open("rb") as src, target.open("wb") as dst:
        shutil.copyfileobj(src, dst, length=65536)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
