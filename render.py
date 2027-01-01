"""Картинки, feed.json и галерея в README: python3 render.py

id вышедшего поста не менять: по нему бот помнит, что уже опубликовано.
Новые посты добавлять после вышедших, подписи — в captions.json.
"""

import json
import re
from pathlib import Path

from art import *  # noqa: F403
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
FONTS = (ROOT / "assets/fonts").as_uri()

CSS = f"""
@font-face{{font-family:U;src:url({FONTS}/unbounded-cyrillic-wght-normal.woff2);font-weight:200 900;unicode-range:U+0400-04FF,U+2116}}
@font-face{{font-family:U;src:url({FONTS}/unbounded-latin-wght-normal.woff2);font-weight:200 900;unicode-range:U+0000-00FF,U+2000-206F}}
@font-face{{font-family:O;src:url({FONTS}/onest-cyrillic-wght-normal.woff2);font-weight:100 900;unicode-range:U+0400-04FF,U+2116}}
@font-face{{font-family:O;src:url({FONTS}/onest-latin-wght-normal.woff2);font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font:500 40px/1.35 O,sans-serif}}
svg{{position:absolute;inset:0}}
main{{position:relative;padding:68px 80px}}
header{{display:flex;justify-content:space-between;font:600 30px/1 O,sans-serif}}
h1{{font:700 var(--h,78px)/1.12 U,sans-serif;letter-spacing:-.02em;margin-top:58px;text-wrap:balance}}
p{{margin-top:26px;max-width:var(--w,860px);text-wrap:pretty}}
"""


def slide(bg: str, title: str, sub: str, art: str, dark: bool = False, h: int = 78,
          right: str = "weistudio.dev", w: int = 860) -> str:
    color = WHITE if dark else INK
    sub = f"<p>{sub}</p>" if sub else ""
    return (f'<body style="background:{bg};color:{color};--h:{h}px;--w:{w}px">'
            f'<svg viewBox="0 0 1080 1350">{art}</svg><main><header><span>Wei Studio</span>'
            f"<span>{right}</span></header><h1>{title}</h1>{sub}</main>")


def bars(x: float, y: float, w: float, values: list[int], tones: list) -> str:
    out = ""
    for i, v in enumerate(values):
        left, d = x + i * (w + 22), 16
        out += poly(tones[i][1], (left, y - v), (left + w, y - v), (left + w, y), (left, y))
        out += poly(tones[i][2], (left + w, y - v), (left + w + d, y - v - d), (left + w + d, y), (left + w, y))
        out += poly(tones[i][0], (left, y - v), (left + d, y - v - d), (left + w + d, y - v - d), (left + w, y - v))
    return out


def lines(x: float, y: float, widths: list[int], color: str = "#9fb0c0") -> str:
    return "".join(f'<rect x="{x}" y="{y + i * 36}" width="{w}" height="14" rx="7" fill="{color}"/>'
                   for i, w in enumerate(widths))


def ceny() -> list[str]:
    rows = (("Новый дизайн сайта", "от 45 000", CORAL, 900), ("Лендинг", "от 30 000", TEAL, 720),
            ("Настройка SEO", "20 000", PLUM, 610), ("Настройка Google Ads", "15 000", DEEP, 550))
    art = trail("M700 1290 C 960 1270, 1010 1130, 890 1040") + plane(878, 1026, 1.5, -128)
    for i, (name, price, tone, width) in enumerate(rows):
        art += ribbon(540 + i * 182, width, 158, tone, name, price, INK if tone is TEAL else WHITE)
    return [slide(PAPER, "Сколько стоит сайт и реклама", "Цены в сомах, оплата один раз", art)]


def proverka() -> list[str]:
    ring = f'<circle cx="186" cy="330" r="92" fill="{TEAL[1]}"/>' + poly(TEAL[0], (120, 266), (252, 266), (186, 330))
    cover = (trail("M-20 1230 C 120 1210, 150 1000, 330 940", WHITE)
             + trail("M430 900 C 560 830, 800 800, 1100 560", WHITE) + g(phone(
        poly(CORAL[1], (0, 0), (372, 0), (372, 220), (0, 220)) + poly(CORAL[0], (0, 0), (372, 0), (0, 200))
        + lines(50, 270, [250, 190, 230]) + f'<rect x="50" y="420" width="270" height="86" rx="43" fill="{TEAL[1]}"/>'
        + lines(50, 560, [210, 260])), 500, 640, 1.18, 9)
        + plane(450, 892, 1.9, -24, wing=WHITE))
    one = (trail("M-20 560 C 60 640, 120 760, 230 800")
           + trail("M400 900 C 380 1010, 420 1180, 560 1216 S 900 1190, 1100 1000") + g(phone(ring
        + text(186, 366, "?", 104, WHITE, "middle") + lines(76, 480, [220, 160])
        + f'<rect x="56" y="570" width="260" height="70" rx="35" fill="{CORAL[1]}"/>'), 430, 640, 1.1, -7)
        + plane(420, 858, 1.7, 38))
    two = (trail("M-20 1000 C 100 860, 200 780, 330 790") + g(tag("5 000", SUN, size=68), 290, 690, 1.7, 11)
           + trail("M920 1180 C 990 1190, 1040 1170, 1100 1120") + plane(270, 806, 1.4, 14))
    three = (trail("M-20 1120 C 60 1060, 80 960, 60 860") + g(bubble(CORAL, "RU"), 90, 610, 1.12, -4)
             + g(bubble(DEEP, "EN", flip=True), 500, 930, 1.12, 4) + trail("M640 720 C 780 640, 920 640, 1100 760") + plane(800, 672, 1.6, 6))
    four = (trail("M-20 760 C 40 800, 90 840, 150 900") + g(calendar("2023"), 270, 690, 1.08, -5)
            + trail("M880 960 C 960 930, 1020 960, 1100 1040") + plane(196, 944, 1.4, 44))
    five = (trail("M-20 1040 C 60 1140, 130 1200, 240 1170") + g(stopwatch(), 260, 610, 1.12, 5)
            + trail("M860 760 C 940 700, 1010 700, 1100 740") + plane(1010, 706, 1.5, 4))
    last = (trail("M-20 740 C 140 800, 180 900, 330 860 S 600 640, 780 700", WHITE) + plane(840, 728, 3.6, 22, True)
            + mountain(-120, 1360, 700, 300, DEEP, False) + mountain(380, 1360, 860, 390, TEAL, False))
    tips = [(WHITE, "1. Нажмите на свой номер", "Должен открыться ваш чат, а не чужой или старый номер", one),
            (PAPER, "2. Найдите цену", "Если её нет в списке услуг, часть людей уйдёт туда, где она есть", two),
            (WHITE, "3. Сравните языки", "Цены и условия на русском и английском должны совпадать", three),
            (PAPER, "4. Поищите старые даты", "Прошлый год в заголовке выглядит так, будто вы закрылись", four),
            (WHITE, "5. Оставьте заявку", "Сами, как клиент. Через сколько минут вы её увидели?", five)]
    return ([slide(CORAL[1], "Проверьте свой сайт за 10 минут", "Пять мест, где теряются заявки", cover, True, 84, "Листайте")]
            + [slide(bg, t, s, a, h=70) for bg, t, s, a in tips]
            + [slide(INK, "Нет времени проверять?", "Пришлите адрес сайта в Direct. Посмотрю бесплатно и отвечу списком, что исправить", last, True)])


def muzstore() -> list[str]:
    search = ('<rect x="80" y="560" width="920" height="116" rx="58" fill="#fff"/>'
              f'<circle cx="146" cy="612" r="20" fill="none" stroke="{INK}" stroke-width="8"/>'
              f'<path d="M161 627l18 18" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
              + text(206, 632, "музыкальный магазин бишкек", 42, INK, font="O", weight=500))
    result = g(window(560, 330, bar=DEEP[0], body=text(40, 138, "MUZSTORE", 46, CORAL[1]) + lines(42, 178, [420, 340, 380])), 80, 770, 1, -3)
    art = (search + trail("M-20 1270 C 160 1300, 420 1290, 560 1190", WHITE) + result
           + g(guitar(), 800, 712, 0.66, 16) + plane(610, 1168, 1.5, -38, True))
    return [slide(INK, "Первая страница Google за месяц", "MUZSTORE, ноябрь–декабрь 2026 года", art, True, 74)]


def reklama() -> list[str]:
    art = (poly(CORAL[1], (0, 520), (560, 520), (520, 1350), (0, 1350)) + poly(CORAL[2], (0, 1130), (532, 1130), (520, 1350), (0, 1350))
           + poly(TEAL[1], (560, 520), (1080, 520), (1080, 1350), (520, 1350)) + poly(TEAL[2], (532, 1130), (1080, 1130), (1080, 1350), (520, 1350))
           + g(rocket(), 150, 552, 1.0, 8) + g(tree(), 634, 545, 0.98)
           + plane(1010, 640, 1.1, -14, True)
           + text(80, 1206, "Реклама", 48, WHITE) + text(80, 1258, "Заявки через дни,", 33, WHITE, font="O", weight=500) + text(80, 1300, "но пока вы платите", 33, WHITE, font="O", weight=500)
           + text(590, 1206, "SEO", 48, WHITE) + text(590, 1258, "Растёт месяцами,", 33, WHITE, font="O", weight=500) + text(590, 1300, "за клики не платите", 33, WHITE, font="O", weight=500))
    return [slide(PAPER, "Реклама в Google или SEO?", "Зависит от того, когда вам нужны заявки", art)]


def leto() -> list[str]:
    def month(x: float, y: float, name: str, color: str = INK, anchor: str = "start") -> str:
        dx = 28 if anchor == "start" else -28
        return f'<circle cx="{x}" cy="{y}" r="13" fill="{CORAL[1]}" stroke="#fff" stroke-width="6"/>' + text(x + dx, y + 13, name, 36, color, anchor)
    art = (sun(935, 590, 105) + mountain(480, 1200, 760, 350, PLUM) + mountain(-150, 1200, 880, 560, DEEP)
           + poly(TEAL[1], (0, 1170), (1080, 1170), (1080, 1350), (0, 1350)) + poly(TEAL[0], (0, 1170), (1080, 1170), (420, 1236))
           + poly(TEAL[2], (0, 1350), (1080, 1350), (1080, 1240), (560, 1296))
           + trail("M330 1284 C 390 1276, 430 1262, 470 1236 S 590 1090, 640 1010 S 720 860, 752 800", WHITE)
           + month(120, 1288, "январь", WHITE) + month(470, 1236, "февраль", WHITE) + month(640, 1010, "весна", WHITE)
           + plane(812, 706, 1.7, -57))
    return [slide("#d8ecf0", "Сайт к лету готовят зимой", "Туристы выбирают тур и машину ещё до прилёта", art)]


def cena() -> list[str]:
    def shop(x: float, y: float, rot: float, extra: str) -> str:
        return g(window(420, 480, body=poly(TEAL[1], (36, 100), (384, 100), (384, 260), (36, 260)) + poly(TEAL[0], (36, 100), (384, 100), (36, 220)) + lines(38, 300, [300, 220])) + extra, x, y, 1, rot)
    art = (shop(50, 640, -6, g(tag("5 000", size=64), 30, 92, 0.9, -5)) + shop(620, 594, 6, g(tag("4 500", size=64), 34, 92, 0.9, 5))
           + g(window(420, 480, ("#a9b7c5", "#93a3b3", "#7a8b9c"), PLUM[2], lines(38, 320, [300, 220], "#7a8b9c") + g(lock(), 120, 90, 1)), 330, 900, 1, 0)
           + trail("M800 1300 C 900 1310, 960 1270, 948 1210", WHITE) + plane(936, 1150, 1.5, -104, True))
    return [slide(PLUM[1], "«Цена по запросу»", "Клиент открыл три сайта. На двух цена есть. Куда он напишет?", art, True, 80)]


def seo() -> list[str]:
    inner = poly(SHEET[1], (600, 0), (600, 600), (0, 600)) + bars(128, 455, 62, [70, 110, 170, 250], [DEEP, TEAL, SUN, CORAL])
    art = (trail("M-20 1240 C 120 1260, 240 1130, 420 1000 S 640 760, 760 700") + g(magnifier(inner), 170, 560, 1.12)
           + plane(1000, 560, 2.1, -34) + trail("M800 690 C 850 660, 880 640, 900 625"))
    return [slide(PAPER, "SEO без абонентки", "20 000 сом один раз. Готово за 7–10 дней", art, h=82)]


def razbor() -> list[str]:
    art = (trail("M700 860 C 760 790, 800 730, 870 690") + g(envelope(g(checklist(4), 100, -330, 1)), 120, 900, 1, 0)
           + poly(SUN[2], (0, 1350), (120, 1330), (880, 1330), (1080, 1350)) + plane(1010, 620, 1.9, -30))
    return [slide(SUN[1], "Разберу ваш сайт бесплатно", "Пришлите адрес в Direct, отвечу списком правок", art)]


def rost() -> list[str]:
    data = (("фев", 15), ("мар", 15), ("апр", 34), ("май", 35), ("июн", 72), ("июл", 100),
            ("авг", 98), ("сен", 181), ("окт", 296), ("ноя", 374))
    k, base = 1.62, 1258
    art = trail("M-20 1130 C 330 1130, 560 1010, 690 830 S 760 700, 800 640")
    art += bars(80, base, 68, [round(v * k) for _, v in data], [DEEP] * 9 + [CORAL])
    for i, (month, v) in enumerate(data):
        x = 80 + i * 90 + 34
        art += text(x + 8, base - v * k - 32, str(v), 30, INK, "middle", "O", 700)
        art += text(x, base + 44, month, 28, INK, "middle", "O", 600)
    return [slide(TEAL[1], "С 15 до 374 переходов в месяц", "ОнлайнПатент: сайт и SEO с нуля, 2026 год",
                  art + plane(850, 566, 1.9, -52))]


def podgotovka() -> list[str]:
    rows = (("3–5 услуг, с которых начать", TEAL), ("Цены, хотя бы «от»", CORAL), ("Фото: ваши, не из интернета", SUN),
            ("Частые вопросы клиентов", DEEP), ("Сайты, которые нравятся", PLUM))
    sheet = (poly(SHEET[0], (0, 0), (760, 0), (840, 80), (840, 720), (0, 720)) + poly(SHEET[1], (840, 230), (840, 720), (260, 720))
             + poly(SHEET[2], (760, 0), (760, 80), (840, 80)))
    for i, (name, tone) in enumerate(rows):
        y = 76 + i * 124
        sheet += (poly(tone[1], (52, y), (122, y), (122, y + 70), (52, y + 70)) + poly(tone[0], (52, y), (122, y), (52, y + 70))
                  + f'<path d="M69 {y + 36}l15 15 25-30" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                  + text(158, y + 49, name, 40, INK, font="O", weight=600))
    art = (g(sheet, 130, 560, 1, -3) + trail("M-20 1310 C 200 1330, 520 1345, 760 1300 S 930 1290, 960 1262", INK)
           + plane(1030, 1200, 1.5, -42, wing=WHITE))
    return [slide(SUN[1], "Заказываете сайт? Приготовьте это", "Тогда он выйдет быстрее и не зависнет на полпути", art, h=72)]


def botrutina() -> list[str]:
    def say(x: float, y: float, w: float, label: str, tone: str, ink: str) -> str:
        return f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="20" fill="{tone}"/>' + text(x + 20, y + 40, label, 25, ink, font="O", weight=600)
    chat = (poly(TEAL[1], (0, 0), (372, 0), (372, 110), (0, 110)) + text(186, 94, "Бот", 30, WHITE, "middle")
            + say(116, 140, 226, "Сколько стоит?", TEAL[0], INK) + say(34, 218, 200, "От 1 500 сом", WHITE, INK)
            + say(88, 296, 254, "Запишите на 15:00", TEAL[0], INK) + say(34, 374, 142, "Готово", WHITE, INK)
            + say(162, 452, 180, "Где заказ?", TEAL[0], INK) + say(34, 530, 236, "Уже у курьера", WHITE, INK))
    chat = poly("#dfe7ee", (0, 0), (372, 0), (372, 710), (0, 710)) + chat
    art = (trail("M-20 760 C 60 660, 170 660, 300 740", WHITE) + g(phone(chat), 350, 520, 1.16, 5)
           + g(stopwatch(), -40, 930, 0.6, -8) + trail("M810 1060 C 900 1090, 960 1010, 966 920", WHITE) + plane(980, 800, 2.1, -72, True))
    return [slide(DEEP[1], "Что бот делает вместо вас", "Отвечает, записывает и сообщает статус, даже ночью", art, True, 76)]


def karta() -> list[str]:
    def pin(x: float, y: float, s: float, tone: tuple) -> str:
        return g(poly(tone[1], (-110, -250), (0, -310), (110, -250), (120, -140), (0, 0), (-120, -140)) + poly(tone[0], (-110, -250), (0, -310), (0, 0), (-120, -140))
                 + poly(tone[2], (120, -140), (0, 0), (0, -100)) + f'<circle cx="0" cy="-185" r="48" fill="#fff"/>', x, y, s)
    def road(d: str, w: int) -> str:
        return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linejoin="round"/>'
    def label(x: float, y: float, name: str) -> str:
        return f'<rect x="{x - 96}" y="{y}" width="192" height="60" rx="30" fill="{INK}"/>' + text(x, y + 41, name, 32, WHITE, "middle", "O", 600)
    base = (poly("#cfe3df", (60, 700), (380, 620), (380, 1230), (60, 1310)) + poly("#dcebe6", (380, 620), (700, 700), (700, 1310), (380, 1230))
            + poly("#c3dbd6", (700, 700), (1020, 620), (1020, 1230), (700, 1310))
            + poly(TEAL[0], (420, 1010), (640, 1060), (640, 1230), (420, 1180)) + poly(SUN[0], (760, 760), (930, 718), (930, 850), (760, 892))
            + road("M60 960L380 880L700 960L1020 880", 30) + road("M220 660L220 1270", 20) + road("M850 663L850 1272", 20))
    art = (base + pin(300, 905, 1.0, CORAL) + pin(800, 1130, 0.9, DEEP)
           + label(300, 945, "в картах") + label(800, 1165, "на сайте")
           + trail("M360 830 C 420 740, 500 700, 560 730") + plane(652, 800, 1.6, 40))
    return [slide(PAPER, "Один адрес или два разных?", "Проверьте, что пишут о вас карты, сайт и Booking", art, h=74)]


# id → рисунки, в порядке выхода. В профиле последний пост стоит первым.
# None: пост уже вышел, его картинку не трогаем.
# Строка вместо функции — готовый ролик: рядом лежат <имя>.mp4 и обложка <имя>.jpg.
POSTS = {
    "cena-v-spiske": cena,
    "reklama-ili-seo": reklama,
    "seo-razovo": seo,
    "sajt-k-letu": leto,
    "muzstore-seo": muzstore,
    "proverka-sajta": proverka,
    "reel-lalawatch": "reel-lalawatch",
    "chto-podgotovit": podgotovka,
    "reel-noutbuk": "reel-noutbuk",
    "bot-vmesto-vas": botrutina,
    "odin-adres": karta,
    "reel-cargo": "reel-cargo",
    "ceny": ceny,
    "onlinepatent-rost-2": rost,
    "besplatnyj-razbor": razbor,
}


def gallery(feed: list[dict]) -> None:
    """Обновляет в README всё, что ниже отметки «Все посты»."""
    readme = ROOT / "README.md"
    head = readme.read_text(encoding="utf-8").split("## Все посты")[0]
    out = [head + "## Все посты\n\nПо порядку выхода. Что уже опубликовано, подскажет бот: `/queue`.\n"]
    for n, post in enumerate(feed, 1):
        width = 420 if len(post["images"]) == 1 else 260
        images = " ".join(f'<img src="{name}" width="{width}">' for name in post["images"])
        quote = "\n".join(f"> {line}  " if line else ">" for line in post["caption"].replace("#", "\\#").split("\n"))
        if "video" in post:
            images += f"\n\n[▶ Ролик]({post['video']})"
        out.append(f"### {n}. {post['caption'].splitlines()[0]}\n\n{images}\n\n{quote}\n")
    readme.write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    captions = json.loads((ROOT / "captions.json").read_text(encoding="utf-8"))
    feed = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350})
        temporary = ROOT / "_.html"
        for post_id, draw in POSTS.items():
            caption = captions[post_id]
            assert len(caption) <= 2200 and len(re.findall(r"#\w", caption)) <= 30
            if isinstance(draw, str):
                feed.append({"id": post_id, "images": [f"{draw}.jpg"], "video": f"{draw}.mp4", "caption": caption})
                continue
            slides = draw()
            for n, html in enumerate(slides, 1):
                temporary.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{html}', encoding="utf-8")
                page.goto(temporary.as_uri())
                page.evaluate("document.fonts.ready")
                page.screenshot(path=ROOT / f"{post_id}-{n}.jpg", type="jpeg", quality=92)
            images = [f"{post_id}-{n}.jpg" for n in range(1, max(len(slides), 1) + 1)]
            feed.append({"id": post_id, "images": images, "caption": caption})
        temporary.unlink(missing_ok=True)
        browser.close()
    # feed.json читает бот. posts.json — то же без роликов, для старой версии бота: она приняла бы ролик за фото.
    for name, items in (("feed.json", feed), ("posts.json", [p for p in feed if "video" not in p])):
        (ROOT / name).write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    gallery(feed)


if __name__ == "__main__":
    main()
