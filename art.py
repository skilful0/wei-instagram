"""Рисунки в едином стиле: всё сложено из бумаги, как самолётик в логотипе.

У каждого цвета три тона: свет, основной, тень. Предмет собирается из граней этих тонов.
"""

import math

INK, PAPER, WHITE = "#13212e", "#eef2f6", "#ffffff"
CORAL = ("#ff7d92", "#ef4565", "#b82e4c")
TEAL = ("#74d9d3", "#37b9b7", "#1d8689")
PLUM = ("#80607a", "#4b3245", "#321f2d")
DEEP = ("#1c5f78", "#003a4f", "#00293a")
SUN = ("#ffe08a", "#f3c847", "#cf9f22")
SHEET = ("#ffffff", "#e3eaf1", "#c2cfdb")


def poly(fill: str, *points: tuple[float, float], extra: str = "") -> str:
    # Обводка того же цвета закрывает щели между гранями.
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return (f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" stroke-width="1.2" '
            f'stroke-linejoin="round" {extra}/>')


def g(body: str, x: float = 0, y: float = 0, scale: float = 1, rotate: float = 0) -> str:
    return f'<g transform="translate({x} {y}) rotate({rotate}) scale({scale})">{body}</g>'


def text(x: float, y: float, value: str, size: int, fill: str, anchor: str = "start",
         font: str = "U", weight: int = 700) -> str:
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" '
            f'font-size="{size}" fill="{fill}" text-anchor="{anchor}">{value}</text>')


def plane(x: float, y: float, scale: float = 1, rotate: float = 0, dark: bool = False,
          wing: str = CORAL[1]) -> str:
    """Самолётик из логотипа, нос в точке (x, y). На тёмном фоне тени светлее."""
    plum, deep = (PLUM[0], DEEP[0]) if dark else (PLUM[1], DEEP[1])
    body = (poly(wing, (-88, -42), (0, 0), (-54, 0)) + poly(plum, (-64, -22), (0, 0), (-48, 0))
            + poly(TEAL[1], (-54, 0), (0, 0), (-74, 44)) + poly(deep, (-48, 0), (0, 0), (-62, 32)))
    return g(body, x, y, scale, rotate)


def trail(path: str, color: str = INK) -> str:
    return (f'<path d="{path}" fill="none" stroke="{color}" stroke-width="6" '
            f'stroke-linecap="round" stroke-dasharray="2 22"/>')


def ribbon(y: float, width: float, height: float, tone: tuple, name: str, price: str,
           ink: str = WHITE) -> str:
    """Бумажная лента от левого края с загнутым концом."""
    mid, tip = y + height / 2, 74
    return (poly(tone[1], (-10, y), (width, y), (width + tip, mid), (width, y + height), (-10, y + height))
            + poly(tone[0], (width - 96, y), (width, y), (width + tip, mid), (width - 22, mid))
            + poly(tone[2], (width - 22, mid), (width + tip, mid), (width, y + height), (width - 96, y + height))
            + text(80, y + 55, name, 36, ink, font="O", weight=600)
            + text(80, y + height - 27, price, 54, ink))


def window(w: float, h: float, tone: tuple = SHEET, bar: str = INK, body: str = "") -> str:
    """Окно сайта из бумаги: загнутый угол и тень по диагонали."""
    c = 62
    dots = "".join(f'<circle cx="{34 + i * 30}" cy="33" r="9" fill="{col}"/>'
                   for i, col in enumerate((CORAL[1], SUN[1], TEAL[1])))
    return (poly(tone[0], (3, 6), (w - 3, 6), (w, h - c), (w - c, h), (0, h))
            + poly(tone[1], (w, 66), (w, h - c), (w - c, h), (w * 0.34, h))
            + poly(tone[2], (w, h - c), (w - c, h - c), (w - c, h))
            + poly(bar, (0, 0), (w, 0), (w, 66), (0, 66)) + dots + body)


def phone(body: str = "") -> str:
    """Телефон 360×700."""
    return (poly(PLUM[2], (360, 26), (398, 58), (398, 690), (360, 700))
            + '<rect width="372" height="710" rx="46" fill="#13212e"/>'
            + '<clipPath id="ph"><rect x="18" y="18" width="336" height="674" rx="32"/></clipPath>'
            + f'<g clip-path="url(#ph)">{poly(SHEET[0], (0, 0), (372, 0), (372, 710), (0, 710))}'
            + f'{poly(SHEET[1], (372, 180), (372, 710), (70, 710))}{body}</g>'
            + '<rect x="136" y="34" width="100" height="22" rx="11" fill="#13212e"/>')


def tag(label: str, tone: tuple = SUN, ink: str = INK, size: int = 58) -> str:
    """Ценник 380×200, отверстие слева."""
    return (poly(tone[1], (0, 100), (84, 0), (380, 0), (380, 200), (84, 200))
            + poly(tone[0], (0, 100), (84, 0), (380, 0), (300, 60))
            + poly(tone[2], (0, 100), (84, 200), (200, 200))
            + f'<circle cx="70" cy="100" r="17" fill="{INK}"/>'
            + text(236, 100 + size * 0.36, label, size, ink, "middle"))


def lock(tone: tuple = CORAL) -> str:
    """Замок 180×220."""
    return ('<path d="M42 100V66a48 48 0 0 1 96 0v34" fill="none" stroke="#c2cfdb" stroke-width="24"/>'
            + poly(tone[1], (0, 92), (180, 92), (180, 220), (0, 220))
            + poly(tone[0], (0, 92), (180, 92), (90, 150))
            + poly(tone[2], (0, 220), (180, 220), (90, 150))
            + f'<circle cx="90" cy="148" r="17" fill="{INK}"/>'
            + poly(INK, (83, 150), (97, 150), (102, 192), (78, 192)))


def rocket() -> str:
    """Ракета, нос вверх, 260×560, низ пламени в y=560."""
    return (poly(SUN[1], (92, 400), (168, 400), (130, 560)) + poly(SUN[0], (92, 400), (130, 400), (130, 560))
            + poly(PLUM[1], (74, 250), (0, 400), (74, 372)) + poly(PLUM[2], (186, 250), (260, 400), (186, 372))
            + poly(SHEET[0], (130, 0), (66, 150), (66, 372), (130, 408))
            + poly(SHEET[2], (130, 0), (194, 150), (194, 372), (130, 408))
            + poly(DEEP[0], (130, 0), (66, 150), (130, 172)) + poly(DEEP[1], (130, 0), (194, 150), (130, 172))
            + f'<circle cx="130" cy="240" r="34" fill="{INK}"/><circle cx="130" cy="240" r="21" fill="{TEAL[0]}"/>')


def tree() -> str:
    """Дерево из трёх ярусов, 340×600."""
    out = poly(PLUM[0], (146, 470), (170, 470), (170, 600), (146, 600)) + poly(PLUM[2], (170, 470), (194, 470), (194, 600), (170, 600))
    for top, base, half in ((290, 500, 170), (140, 350, 136), (0, 200, 100)):
        out += (poly(DEEP[0], (170, top), (170 - half, base), (170, base + 26))
                + poly(DEEP[1], (170, top), (170 + half, base), (170, base + 26)))
    return out


def mountain(x: float, base: float, w: float, h: float, tone: tuple, snow: bool = True) -> str:
    px, top = x + w * 0.46, base - h
    ridge = (x + w * 0.56, base)
    out = poly(tone[0], (x, base), (px, top), ridge) + poly(tone[2], (px, top), (x + w, base), ridge)
    out += poly(tone[1], (px, top), (x + w * 0.3, base), ridge)
    if snow:
        k = 0.27
        left = (px - (px - x) * k, top + h * k)
        right = (px + (x + w - px) * k, top + h * k)
        mid = (px + (ridge[0] - px) * k * 1.6, top + h * k * 1.6)
        out += poly(SHEET[0], (px, top), left, (px - w * 0.03, top + h * k * 0.8), mid)
        out += poly(SHEET[2], (px, top), mid, (px + w * 0.07, top + h * k * 0.85), right)
    return out


def sun(x: float, y: float, r: float) -> str:
    out = ""
    for i in range(12):
        a, b = math.radians(i * 30), math.radians(i * 30 + 30)
        out += poly(SUN[(0, 1, 0, 1, 1, 2, 1, 2, 1, 1, 0, 0)[i]], (x, y),
                    (x + r * math.cos(a), y + r * math.sin(a)), (x + r * math.cos(b), y + r * math.sin(b)))
    return out


def guitar() -> str:
    """Электрогитара грифом вверх, 420×1040."""
    body = (poly(CORAL[0], (60, 560), (176, 640), (210, 800), (40, 760))
            + poly(CORAL[1], (40, 760), (210, 800), (210, 1040), (90, 1010), (0, 900))
            + poly(CORAL[1], (176, 640), (244, 640), (210, 800))
            + poly(CORAL[2], (380, 600), (244, 640), (210, 800), (372, 780))
            + poly(PLUM[1], (372, 780), (210, 800), (210, 1040), (330, 1010), (420, 890)))
    neck = (poly(SUN[2], (184, 150), (210, 150), (210, 700), (184, 700)) + poly(PLUM[1], (210, 150), (236, 150), (236, 700), (210, 700))
            + poly(SHEET[0], (178, 150), (166, 20), (210, 0), (210, 150)) + poly(SHEET[2], (242, 150), (262, 40), (210, 0), (210, 150)))
    frets = "".join(f'<path d="M184 {y}H236" stroke="#eef2f6" stroke-width="4"/>' for y in range(200, 640, 48))
    pegs = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{TEAL[1]}"/>' for x, y in ((158, 48), (160, 88), (164, 126), (266, 70), (260, 106), (254, 138)))
    strings = "".join(f'<path d="M{x} 60V900" stroke="#ffffff" stroke-width="2.5" opacity=".85"/>' for x in (196, 205, 215, 224))
    metal = "".join(f'<rect x="162" y="{y}" width="96" height="30" rx="6" fill="{INK}"/>' for y in (735, 800)) + f'<rect x="156" y="884" width="108" height="26" rx="5" fill="{SHEET[1]}"/>'
    return body + neck + frets + pegs + metal + strings + f'<circle cx="318" cy="880" r="17" fill="{SUN[1]}"/><circle cx="292" cy="940" r="17" fill="{SUN[1]}"/>'


def magnifier(inner: str) -> str:
    """Лупа: стекло радиусом 270 с центром в (300, 300), ручка вправо вниз."""
    ring = ""
    for i in range(16):
        a, b = math.radians(i * 22.5), math.radians(i * 22.5 + 22.6)
        p = [(300 + r * math.cos(t), 300 + r * math.sin(t)) for r, t in ((318, a), (318, b), (262, b), (262, a))]
        ring += poly(CORAL[(2, 2, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2)[i]], *p)
    handle = g(poly(PLUM[1], (300, -44), (640, -56), (640, 0), (300, 0)) + poly(PLUM[2], (300, 0), (640, 0), (640, 56), (300, 44))
               + poly(SUN[1], (300, -44), (350, -46), (350, 0), (300, 0)) + poly(SUN[2], (300, 0), (350, 0), (350, 46), (300, 44)), 300, 300, 1, 45)
    return (handle + f'<circle cx="300" cy="300" r="268" fill="{WHITE}"/><clipPath id="lens"><circle cx="300" cy="300" r="264"/></clipPath>'
            f'<g clip-path="url(#lens)">{inner}</g>{ring}')


def bubble(tone: tuple, label: str, ink: str = WHITE, flip: bool = False) -> str:
    """Реплика 440×300 с хвостиком."""
    tail = [(300, 260), (400, 260), (400, 360)] if flip else [(40, 260), (140, 260), (40, 360)]
    return (poly(tone[2], *tail) + poly(tone[1], (0, 0), (440, 0), (440, 270), (0, 270))
            + poly(tone[0], (0, 0), (440, 0), (0, 150)) + text(220, 185, label, 130, ink, "middle"))


def calendar(year: str) -> str:
    """Отрывной календарь 520×560 с отгибающимся листом."""
    return (poly(SHEET[2], (22, 60), (540, 60), (540, 580), (22, 580))
            + poly(SHEET[0], (0, 40), (520, 40), (520, 380), (340, 560), (0, 560))
            + poly(SHEET[1], (520, 150), (520, 380), (340, 560), (130, 560))
            + poly(SUN[0], (520, 380), (340, 560), (330, 400))
            + poly(CORAL[1], (0, 0), (520, 0), (520, 130), (0, 130)) + poly(CORAL[0], (0, 0), (520, 0), (0, 80))
            + "".join(f'<rect x="{x}" y="-30" width="24" height="76" rx="12" fill="{INK}"/>' for x in (110, 386))
            + text(252, 320, year, 124, INK, "middle"))


def stopwatch() -> str:
    """Секундомер, центр (270, 330), радиус 250."""
    face = ""
    for i in range(16):
        a, b = math.radians(i * 22.5), math.radians(i * 22.5 + 22.6)
        face += poly(TEAL[(2, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 2, 2)[i]], (270, 330), (270 + 262 * math.cos(a), 330 + 262 * math.sin(a)), (270 + 262 * math.cos(b), 330 + 262 * math.sin(b)))
    ticks = "".join(f'<path d="M270 {330 - 180}v-22" stroke="{INK}" stroke-width="9" stroke-linecap="round" transform="rotate({i * 30} 270 330)"/>' for i in range(12))
    return (poly(PLUM[1], (236, 0), (270, 0), (270, 80), (236, 80)) + poly(PLUM[2], (270, 0), (304, 0), (304, 80), (270, 80))
            + g(poly(SUN[1], (-22, -300), (22, -300), (22, -250), (-22, -250)), 270, 330, 1, 42) + face
            + f'<circle cx="270" cy="330" r="212" fill="{WHITE}"/>' + poly(CORAL[0], (270, 330), (270, 150), (400, 205)) + ticks
            + f'<path d="M270 330L384 222" stroke="{CORAL[1]}" stroke-width="15" stroke-linecap="round"/><circle cx="270" cy="330" r="21" fill="{INK}"/>')


def checklist(lines: int = 4) -> str:
    """Лист 560×620 с галочками."""
    out = poly(SHEET[0], (0, 0), (490, 0), (560, 70), (560, 640), (0, 640)) + poly(SHEET[1], (560, 200), (560, 640), (180, 640)) + poly(SHEET[2], (490, 0), (490, 70), (560, 70))
    for i in range(lines):
        y = 96 + i * 104
        color = (TEAL[1], CORAL[1], TEAL[1], SUN[1])[i % 4]
        out += (f'<rect x="54" y="{y}" width="58" height="58" rx="10" fill="{color}"/>'
                f'<path d="M68 {y + 30}l13 13 22-26" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<rect x="146" y="{y + 8}" width="{(300, 240, 330, 200)[i % 4]}" height="16" rx="8" fill="{INK}"/>'
                f'<rect x="146" y="{y + 38}" width="{(210, 300, 180, 270)[i % 4]}" height="12" rx="6" fill="#9fb0c0"/>')
    return out


def envelope(inner: str) -> str:
    """Открытый конверт 760×470, письмо выглядывает сверху."""
    return (poly(CORAL[2], (0, 0), (380, -250), (760, 0)) + inner
            + poly(CORAL[0], (0, 0), (400, 270), (0, 480)) + poly(CORAL[1], (760, 0), (360, 270), (760, 480))
            + poly(CORAL[2], (0, 480), (380, 215), (760, 480)))
