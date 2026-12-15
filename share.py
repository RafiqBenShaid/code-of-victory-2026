"""Bundle the Bengali viewer, measured ray contrasts and media for offline use."""
import base64
from pathlib import Path

MEDIA = (
    ("preview.jpg", "image/jpeg"),
    ("Victory-Day-2026.mp4", "video/mp4"),
    ("motion.gif", "image/gif"),
    ("keepsakes.jpg", "image/jpeg"),
)


def bundle(directory):
    template = (directory / "index.html").read_text(encoding="utf-8")
    script = (directory / "output" / "rays.js").read_text(encoding="utf-8")
    template = template.replace('<script src="output/rays.js"></script>',
                                f'<script>\n{script}</script>')
    for name, mime in MEDIA:
        data = (directory / "output" / name).read_bytes()
        uri = "data:" + mime + ";base64," + base64.b64encode(data).decode("ascii")
        resource = "output/" + name
        if template.count(resource) != 1:
            raise ValueError(f"Expected exactly one reference to {resource}")
        template = template.replace(resource, uri)
    return template


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    target = root.parent / "Victory-Day-Interactive.html"
    target.write_text(bundle(root), encoding="utf-8")
    print(target)
