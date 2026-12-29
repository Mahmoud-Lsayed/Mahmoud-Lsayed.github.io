import base64, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
ASSETS = os.path.join(ROOT, "assets")
FONTS = os.path.join(SRC, "fonts")

def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def b64_file(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

css = "\n".join(
    read(os.path.join(SRC, name))
    for name in ["styles-base.css", "styles-hero.css", "styles-sections.css", "styles-layout.css"]
)
html = (
    read(os.path.join(SRC, "head_open.html"))
    + css
    + "\n"
    + read(os.path.join(SRC, "body-top.html"))
    + read(os.path.join(SRC, "body-mid.html"))
    + read(os.path.join(SRC, "body-end.html"))
)

replacements = {
    "__SORA__": b64_file(os.path.join(FONTS, "sora.woff2")),
    "__MANROPE__": b64_file(os.path.join(FONTS, "manrope.woff2")),
    "__ARABIC_FONT__": b64_file(os.path.join(FONTS, "arabic.woff2")),
    "__ICON_B64__": b64_file(os.path.join(ASSETS, "logo-icon.webp")),
    "__WORDMARK_B64__": b64_file(os.path.join(ASSETS, "logo-wordmark.webp")),
    "__FAVICON_B64__": b64_file(os.path.join(ASSETS, "favicon.png")),
}
for key, value in replacements.items():
    if key not in html:
        print("WARNING: placeholder not found:", key)
    html = html.replace(key, value)

remaining = re.findall(r"__[A-Z_]+__", html)
if remaining:
    print("ERROR: unresolved placeholders:", set(remaining))
    sys.exit(1)

outputs = ["index.html", "Deathcoders-Studio.html"]
for name in outputs:
    out = os.path.join(ROOT, name)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("written:", out)
    print("  size:", os.path.getsize(out), "bytes =", round(os.path.getsize(out) / 1024, 1), "KB")

print("chars:", len(html))
