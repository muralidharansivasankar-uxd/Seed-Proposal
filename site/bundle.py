"""Build one self-contained HTML file from index.html and assets/.
Usage: python3 bundle.py OUTPUT.html"""
import base64, pathlib, re, sys

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
types = {".webp": "image/webp", ".png": "image/png", ".woff2": "font/woff2"}

def uri(name):
    f = root / name
    return f"data:{types[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()

html = re.sub(r'<link rel="preload"[^>]*>\n', "", html)
html = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", html)
html = html.replace('<script src="assets/lenis.min.js"></script>',
                    "<script>" + (root / "assets/lenis.min.js").read_text() + "</script>")
html = re.sub(r'(src=|href=)"(assets/[^"]+)"', lambda m: f'{m[1]}"{uri(m[2])}"', html)
html = html.replace("url(assets/anek-latin.woff2)", f"url({uri('assets/anek-latin.woff2')})")
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
