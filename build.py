"""サギヨケの公開ページ（日本語だけ）を作る。  uv run --with pillow python3 build.py

アプリの設定と課金の画面が /terms.html /privacy.html /support.html を開くので、パスを変えない。
アイコンと絵は ~/sagiyoke の Assets から作る。App Store に並んだら APP_ID を入れて作り直す。
"""
import json
import os

from PIL import Image

import pages

HOST = "sagiyoke.process-craft-ai.com"
BASE = f"https://{HOST}/"
APP_ID = ""
NAME = "サギヨケ"
MAIL = "rintaro.sakino@process-craft-ai.com"
ASSETS = os.path.expanduser("~/sagiyoke/Sagiyoke/Resources/Assets.xcassets")
UPDATED = "2026年12月25日"
NAV = [("", "トップ"), ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約"), ("support.html", "サポート")]


def store_url():
    return f"https://apps.apple.com/jp/app/id{APP_ID}" if APP_ID else ""


def cta():
    """App Store のボタン（APP_ID が決まるまでは出さない）。"""
    return f'<p><a class="cta" href="{store_url()}">App Store でダウンロード</a></p>\n' if APP_ID else ""


def json_ld():
    site = {"@type": "WebSite", "@id": BASE + "#website", "name": NAME, "alternateName": ["Sagiyoke", "サギヨケ 迷惑電話ブロック"],
            "url": BASE, "inLanguage": "ja"}
    app = {"@type": "MobileApplication", "name": NAME, "operatingSystem": "iOS", "applicationCategory": "UtilitiesApplication",
           "url": store_url() or BASE}
    data = {"@context": "https://schema.org", "@graph": [site, app]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"


def meta(path, title, desc):
    itunes = f'<meta name="apple-itunes-app" content="app-id={APP_ID}">\n' if APP_ID else ""
    return f"""<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}icon-512.png">
{itunes}"""


def head(path, title, desc):
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta(path, title, desc)}<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{json_ld() if path == "" else ""}</head>
<body>
<header><a class="brand" href="/"><img src="/icon-192.png" alt="" width="40" height="40">{NAME}</a></header>
<main>
"""


def foot():
    links = "".join(f'<a href="/{path}">{label}</a>' for path, label in NAV)
    return f"""</main>
<footer><nav>{links}</nav>
<p>© 2026 Process Craft AI</p></footer>
</body>
</html>
"""


def write(path, title, desc, body):
    text = body.format(mail=MAIL, updated=UPDATED, cta=cta())
    with open(path or "index.html", "w") as f:
        f.write(head(path, title, desc) + text + foot())


def images():
    icon = Image.open(os.path.join(ASSETS, "AppIcon.appiconset", "icon.png")).convert("RGB")
    for size, name in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        icon.resize((size, size), Image.LANCZOS).save(name)
    icon.save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    for name in ("art-police", "art-sms", "art-call"):
        folder = os.path.join(ASSETS, name + ".imageset")
        source = max((f for f in os.listdir(folder) if f.endswith(".png")), key=lambda f: os.path.getsize(os.path.join(folder, f)))
        art = Image.open(os.path.join(folder, source)).convert("RGBA")
        art.thumbnail((640, 640), Image.LANCZOS)
        art.save(name + ".png", optimize=True)


def sitemap():
    urls = "".join(f"<url><loc>{BASE}{path}</loc></url>\n" for path, _ in NAV)
    with open("sitemap.xml", "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    images()
    for path, (title, desc, body) in pages.PAGES.items():
        write(path, title, desc, body)
    sitemap()
    open(".nojekyll", "w").close()
    with open("CNAME", "w") as f:
        f.write(HOST)
    print("ok")
