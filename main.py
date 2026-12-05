import os
import shutil
from pathlib import Path


# Gambar brief disalin utuh ke folder keluaran.
def main():
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "entry.png"
    else:
        destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
