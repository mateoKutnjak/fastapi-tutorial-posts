import uuid
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

# * Where do we store images (already mounted in main.py)
PROFILE_PICS_DIR = Path("media/profile_pics")

# * Image procesing is CPU intensive, so we run it in a
# * separate thread using run_in_executor


def process_profile_image(content: bytes) -> str:
    with Image.open(BytesIO(content)) as original:
        img = ImageOps.exif_transpose(original)

        img = ImageOps.fit(img, (300, 300), method=Image.Resampling.LANCZOS)

        if img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGB")

        filename = f"{uuid.uuid4().hex}.jpg"

        # * Append filename to the directory path
        filepath = PROFILE_PICS_DIR / filename

        # * Check if directory exists
        PROFILE_PICS_DIR.mkdir(parents=True, exist_ok=True)

        img.save(filepath, "JPEG", quality=85, optimize=True)

    return filename


def delete_profile_image(filename: str | None) -> None:
    if filename is None:
        return

    filepath = PROFILE_PICS_DIR / filename
    if filepath.exists():
        filepath.unlink()
