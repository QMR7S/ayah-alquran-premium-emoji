from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
files=sorted((root/"assets"/"webp").glob("*.webp"))
assert len(files)==190, f"Expected 190 WEBP files, found {len(files)}"
for p in files:
    with Image.open(p) as im:
        assert im.size==(100,100), f"{p.name}: wrong size {im.size}"
        assert im.mode in ("RGBA","RGB"), f"{p.name}: wrong mode {im.mode}"
print(f"OK: {len(files)} emoji files; all are readable and exactly 100x100.")
