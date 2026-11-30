"""Generate the PoultryGuard AI poster QR code and set the site URL in index.html.

Usage:
    python scripts/make_qr.py https://<user>.github.io/poultryguard-ai/

Outputs:
    assets/qr/poultryguard-qr.png  (raster, >= 1200 x 1200 px)
    assets/qr/poultryguard-qr.svg  (vector, for print)

Also replaces every "__SITE_URL__" in index.html with the URL (safe to re-run).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QR_DIR = ROOT / "assets" / "qr"
PNG_PATH = QR_DIR / "poultryguard-qr.png"
SVG_PATH = QR_DIR / "poultryguard-qr.svg"
INDEX_PATH = ROOT / "index.html"
PLACEHOLDER = "__SITE_URL__"

DARK = "#8B1E14"
LIGHT = "#FFFFFF"
BORDER = 4
MIN_PX = 1200


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def get_url():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        fail("missing URL.\nUsage: python scripts/make_qr.py https://<user>.github.io/poultryguard-ai/")
    url = sys.argv[1].strip()
    if not url.startswith("https://"):
        fail(f"URL must start with https:// (got: {url!r}).\n"
             "Tip: if this is empty, run Step 2 of QUICKSTART.md again in this terminal.")
    if not url.endswith("/"):
        url += "/"  # og:image is built as URL + "assets/...", so a trailing slash is required
    return url


def build_qr(url):
    try:
        import qrcode
        from qrcode.constants import ERROR_CORRECT_H
    except ImportError:
        fail("the 'qrcode' package is not installed. Run: python -m pip install -r scripts/requirements.txt")

    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=BORDER, box_size=10)
    qr.add_data(url)
    qr.make(fit=True)
    return qr


def write_png(qr):
    modules = qr.modules_count + 2 * BORDER
    qr.box_size = max(10, -(-MIN_PX // modules))  # ceil division -> at least MIN_PX
    img = qr.make_image(fill_color=DARK, back_color=LIGHT).convert("RGB")
    img.save(PNG_PATH)
    return img.size


def write_svg(qr):
    # Hand-written SVG: one path, solid white background, no external dependencies.
    n = qr.modules_count
    size = n + 2 * BORDER
    parts = []
    for r, row in enumerate(qr.modules):
        for c, on in enumerate(row):
            if on:
                parts.append(f"M{c + BORDER},{r + BORDER}h1v1h-1z")
    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
        f'width="{size * 10}" height="{size * 10}" shape-rendering="crispEdges">\n'
        f'<rect width="{size}" height="{size}" fill="{LIGHT}"/>\n'
        f'<path fill="{DARK}" d="{"".join(parts)}"/>\n'
        "</svg>\n"
    )
    SVG_PATH.write_text(svg, encoding="utf-8")


def verify(url):
    try:
        import cv2
    except ImportError:
        print("WARNING: OpenCV (cv2) not available; skipping QR decode check.")
        return True
    img = cv2.imread(str(PNG_PATH))
    if img is None:
        print("QR VERIFY: FAIL (could not read PNG)")
        return False
    # OpenCV's detector struggles with very large modules, so also try
    # grayscale copies scaled to typical phone-camera sizes.
    detector = cv2.QRCodeDetector()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    candidates = [img] + [cv2.resize(gray, (s, s), interpolation=cv2.INTER_AREA)
                          for s in (800, 600, 400, 300)]
    data = ""
    for candidate in candidates:
        data, _, _ = detector.detectAndDecode(candidate)
        if data:
            break
    if data == url:
        print("QR VERIFY: PASS")
        return True
    print(f"QR VERIFY: FAIL (decoded {data!r}, expected {url!r})")
    return False


def update_index(url):
    if not INDEX_PATH.exists():
        print("WARNING: index.html not found; site URL not inserted.")
        return
    html = INDEX_PATH.read_text(encoding="utf-8")
    count = html.count(PLACEHOLDER)
    if count == 0:
        print("index.html: no __SITE_URL__ placeholder left (already set). Nothing changed.")
        return
    INDEX_PATH.write_text(html.replace(PLACEHOLDER, url), encoding="utf-8", newline="")
    print(f"index.html: replaced {count} x __SITE_URL__ with {url}")


def main():
    url = get_url()
    QR_DIR.mkdir(parents=True, exist_ok=True)
    qr = build_qr(url)
    w, h = write_png(qr)
    write_svg(qr)
    print(f"URL: {url}")
    print(f"Saved {PNG_PATH.relative_to(ROOT)} ({w}x{h} px)")
    print(f"Saved {SVG_PATH.relative_to(ROOT)}")
    if not verify(url):
        sys.exit(2)
    update_index(url)


if __name__ == "__main__":
    main()
