#!/usr/bin/env python3
"""Writes every page from _src/<language>/<page>.html and one header and footer. Run: python3 -I build.py

Home is English only. Support, privacy and terms are in English, Turkish (tr/) and Arabic (ar/, right to left).
The app opens tr/ and ar/ on phones in those languages, so their addresses must not change.
"""
import pathlib

MAIL = "yunuscagliyan97@gmail.com"
OUT = pathlib.Path(__file__).resolve().parent
NAMES = {"en": "English", "tr": "Türkçe", "ar": "العربية"}
TEXTS = {
    "en": {
        "updated": "29 December 2026", "pages": "Pages", "languages": "Languages", "home": "Home",
        "nav": {"support": "Support", "privacy": "Privacy", "terms": "Terms"},
        "names": {"support": "Support", "privacy": "Privacy Policy", "terms": "Terms of Use"},
        "about": {
            "support": "Answers to common questions about SafeClean, and how to reach us.",
            "privacy": "How SafeClean handles your data: your photos never leave your phone.",
            "terms": "The terms for using SafeClean and SafeClean Pro.",
        },
    },
    "tr": {
        "updated": "29 Aralık 2026", "pages": "Sayfalar", "languages": "Diller", "home": "Ana sayfa (İngilizce)",
        "nav": {"support": "Destek", "privacy": "Gizlilik", "terms": "Koşullar"},
        "names": {"support": "Destek", "privacy": "Gizlilik Politikası", "terms": "Kullanım Koşulları"},
        "about": {
            "support": "SafeClean hakkında sık sorulan soruların yanıtları ve bize ulaşma yolu.",
            "privacy": "SafeClean verilerinizi nasıl kullanır: fotoğraflarınız telefonunuzdan çıkmaz.",
            "terms": "SafeClean ve SafeClean Pro'yu kullanma koşulları.",
        },
        "binding": 'Bu sayfa bir çeviridir. Bağlayıcı olan <a href="../{file}" hreflang="en">İngilizce metindir</a>.',
    },
    "ar": {
        "updated": "29 ديسمبر 2026", "pages": "الصفحات", "languages": "اللغات", "home": "الصفحة الرئيسية (بالإنجليزية)",
        "nav": {"support": "الدعم", "privacy": "الخصوصية", "terms": "الشروط"},
        "names": {"support": "الدعم", "privacy": "سياسة الخصوصية", "terms": "شروط الاستخدام"},
        "about": {
            "support": "إجابات عن الأسئلة الشائعة حول SafeClean وطريقة التواصل معنا.",
            "privacy": "كيف يتعامل SafeClean مع بياناتك: صورك لا تغادر هاتفك.",
            "terms": "شروط استخدام SafeClean وSafeClean Pro.",
        },
        "binding": 'هذه الصفحة ترجمة. النص الملزم هو <a href="../{file}" hreflang="en">النص الإنجليزي</a>.',
    },
}


def write(language, name):
    texts = TEXTS[language]
    root = "" if language == "en" else "../"
    file = "index.html" if name == "home" else f"{name}.html"
    body = (OUT / "_src" / language / f"{name}.html").read_text().replace("{mail}", MAIL).replace("{updated}", texts["updated"])
    if name == "home":
        title = "SafeClean: the safe photo cleaner"
        about = "SafeClean finds photos and videos you may not need. You review first and delete once. No ads. No tracking."
        switch = ""
    else:
        title, about = f"{texts['names'][name]} · SafeClean", texts["about"][name]
        if language != "en":
            note = f'<p class="note">{texts["binding"].format(file=file)}</p>'
            body = body.replace("</h1>", f"</h1>\n{note}", 1)
        links = "".join(
            f'<a href="{root}{"" if other == "en" else other + "/"}{file}" lang="{other}" hreflang="{other}"'
            f'{" aria-current=" + chr(34) + "true" + chr(34) if other == language else ""}>{NAMES[other]}</a>'
            for other in NAMES
        )
        switch = f'<nav class="languages" aria-label="{texts["languages"]}">{links}</nav>\n'
    current = ' aria-current="page"'
    nav = f'<a href="{root}index.html"{current if name == "home" else ""}>{texts["home"]}</a>' + "".join(
        f'<a href="{page}.html"{current if page == name else ""}>{label}</a>' for page, label in texts["nav"].items()
    )
    footer = " · ".join(f'<a href="{page}.html">{texts["names"][page]}</a>' for page in ("privacy", "terms", "support"))
    folder = OUT if language == "en" else OUT / language
    folder.mkdir(exist_ok=True)
    (folder / file).write_text(f'''<!doctype html>
<html lang="{language}"{' dir="rtl"' if language == "ar" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="icon" href="{root}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header class="top">
<a class="brand" href="{root}index.html"><img src="{root}icon.svg" alt="" width="36" height="36">SafeClean</a>
<nav aria-label="{texts["pages"]}">{nav}</nav>
</header>
<main>
{switch}{body}
<footer>
<span>© 2026 Yunus Cagliyan</span>
<span>{footer}</span>
</footer>
</main>
</body>
</html>
''')


write("en", "home")
for language in NAMES:
    for name in ("support", "privacy", "terms"):
        write(language, name)
