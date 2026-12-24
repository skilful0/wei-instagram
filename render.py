"""Картинки и подписи для Instagram: python3 render.py.

Бот wei-ig-bot берёт их прямо из этого репозитория. id опубликованного поста не менять:
по нему бот помнит, что уже вышло. Новые посты добавлять в конец списка POSTS.
"""

import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = OUT = Path(__file__).resolve().parent
FONTS = (ROOT / "assets/fonts").as_uri()
MARK = (ROOT / "assets/wei-mark.svg").as_uri()

INK, SNOW, PAGE, COBALT, SIGNAL = "#13212e", "#ffffff", "#eef2f6", "#2a47e6", "#f3c847"
LINK = "\n\nНапишите в Direct или через weistudio.dev, ссылка в профиле."

CSS = f"""
@font-face{{font-family:U;src:url({FONTS}/unbounded-cyrillic-wght-normal.woff2);font-weight:200 900;unicode-range:U+0400-04FF,U+2116}}
@font-face{{font-family:U;src:url({FONTS}/unbounded-latin-wght-normal.woff2);font-weight:200 900;unicode-range:U+0000-00FF,U+2000-206F,U+2190-2193}}
@font-face{{font-family:O;src:url({FONTS}/onest-cyrillic-wght-normal.woff2);font-weight:100 900;unicode-range:U+0400-04FF,U+2116}}
@font-face{{font-family:O;src:url({FONTS}/onest-latin-wght-normal.woff2);font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;padding:96px 92px 84px;display:flex;flex-direction:column;font:500 40px/1.35 O,sans-serif;overflow:hidden}}
h1{{font:700 76px/1.14 U,sans-serif;letter-spacing:-.02em;text-wrap:balance}}
.big{{font:700 136px/1.05 U,sans-serif;letter-spacing:-.04em;white-space:nowrap}}
p{{margin-top:36px;max-width:860px;text-wrap:pretty}}
.fill{{flex:1;min-height:0;margin:52px 0 48px;display:flex;flex-direction:column}}
.end{{justify-content:flex-end}} .mid{{justify-content:center}}
footer{{display:flex;align-items:center;gap:18px;font:600 32px/1 O,sans-serif}}
footer b{{width:62px;height:62px;border-radius:50%;background:#fff url({MARK}) center/40px no-repeat}}
footer i{{margin-left:auto;font-style:normal;font-weight:500}}
.row{{display:flex;justify-content:space-between;align-items:baseline;gap:32px;padding:30px 0;border-top:2px solid currentColor;font-size:42px}}
.row strong{{font:700 42px/1.2 U,sans-serif;white-space:nowrap}}
li{{padding-left:0;list-style:none;display:flex;gap:28px;margin-top:30px;font-size:42px;line-height:1.3}}
li:before{{content:"";flex:none;width:22px;height:22px;border-radius:50%;background:var(--dot);margin-top:17px}}
.bars{{flex:1;display:flex;align-items:stretch;gap:16px}}
.bars div{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;text-align:center;font-size:28px}}
.bars span{{background:{SIGNAL};border-radius:10px 10px 0 0;margin:10px 0 14px}}
.shot{{width:896px;border-radius:22px;display:block;box-shadow:0 0 0 2px #2a3a52}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:36px}}
.two>div{{border-radius:30px;padding:44px 40px;font-size:36px;line-height:1.35}}
.two h2{{font:700 50px/1.1 U,sans-serif;margin-bottom:26px}}
"""

GROWTH = [("фев", 15), ("мар", 15), ("апр", 34), ("май", 35), ("июн", 72), ("июл", 100),
          ("авг", 98), ("сен", 181), ("окт", 296), ("ноя", 374)]
BARS = '<div class="bars">' + "".join(
    f'<div>{v}<span style="height:{v / 374 * 82:.1f}%"></span>{m}</div>' for m, v in GROWTH
) + "</div>"


def rows(*items: tuple[str, str]) -> str:
    return "".join(f'<div class="row">{a}<strong>{b}</strong></div>' for a, b in items)


def bullets(*items: str) -> str:
    return "<ul style='padding:0'>" + "".join(f"<li><div>{i}</div></li>" for i in items) + "</ul>"


def shot(path: str) -> str:
    return f'<img class="shot" src="{(ROOT / "assets" / path).as_uri()}">'


def tip(n: int, title: str, text: str) -> tuple[str, str]:
    return (SNOW if n % 2 else PAGE,
            f'<div class="big" style="color:{COBALT}">{n}</div><div class="fill end">'
            f"<h1>{title}</h1><p>{text}</p></div>")


# id, [(фон, содержимое)], подпись
POSTS = [
    ("onlinepatent-rost", [(INK,
        '<div class="big">15 → 374</div><p>перехода из Google в месяц. Сайт и SEO с нуля, '
        f'февраль–ноябрь 2026 года.</p><div class="fill">{BARS}</div>')],
     "С 15 до 374 переходов из Google в месяц.\n\n"
     "Это сайт ОнлайнПатент, регистрация товарных знаков в Кыргызстане. В феврале 2026 года он "
     "только появился в поиске. Сайт и SEO я сделал с нуля.\n\n"
     "Первые месяцы на графике почти ровные. Так бывает у нового сайта: Google сначала "
     "присматривается, рост приходит позже. Поэтому SEO стоит начинать до того, как заявки "
     "срочно понадобились.\n\nХотите узнать, что мешает вашему сайту? Пришлите адрес в Direct, "
     "посмотрю бесплатно.\n\n#seoбишкек #продвижениесайтов #бишкек"),

    ("ceny", [(SNOW,
        '<h1>Сколько стоит сайт и реклама</h1><div class="fill end">' + rows(
            ("Лендинг", "от 30 000"), ("Новый дизайн сайта", "от 45 000"),
            ("Настройка SEO", "20 000"), ("Настройка Google Ads", "15 000"))
        + "<p>Цены в сомах, оплата один раз.</p></div>")],
     "Цены без «напишите, рассчитаем».\n\n"
     "Лендинг: от 30 000 сом.\nНовый дизайн сайта: от 45 000 сом, 2–3 недели.\n"
     "Настройка SEO: 20 000 сом, сайт до 20 страниц, 7–10 дней.\n"
     "Настройка Google Ads: 15 000 сом, 3–5 дней. Бюджет на рекламу вы платите сами "
     "напрямую Google.\n\nОплата разовая. Продолжать ли дальше, решаете вы."
     + LINK + "\n\n#созданиесайтов #сайтбишкек #бишкек"),

    ("proverka-sajta", [
        (COBALT, '<div class="fill end"><h1 style="font-size:92px">Проверьте свой сайт за '
                 "10 минут</h1><p>Пять мест, где теряются заявки. Нужен только телефон.</p></div>"),
        tip(1, "Нажмите на свой номер", "И на кнопку WhatsApp. Должен открыться ваш чат, "
            "а не чужой или старый номер."),
        tip(2, "Найдите цену", "Если её нет в списке услуг, часть людей уйдёт туда, "
            "где она есть."),
        tip(3, "Сравните языки", "Цены и условия на русской и английской версии должны "
            "совпадать."),
        tip(4, "Поищите старые даты", "Прошлый год в заголовке и старые новости выглядят так, "
            "будто вы закрылись."),
        tip(5, "Оставьте заявку", "Сами, как клиент. Засеките, через сколько минут вы её "
            "увидели."),
        (INK, '<div class="fill end"><h1>Нет времени проверять?</h1><p>Пришлите адрес сайта '
              "в Direct. Посмотрю бесплатно и отвечу списком, что исправить.</p></div>")],
     "Откройте свой сайт с телефона и пройдите пять шагов.\n\n"
     "1. Нажмите на номер и на кнопку WhatsApp.\n2. Найдите цену.\n"
     "3. Сравните русскую и английскую версии.\n4. Поищите старые даты.\n"
     "5. Оставьте заявку и засеките время.\n\nОшибки в этих местах обычные, и исправляются они "
     "быстро. Но пока их никто не заметил, клиент просто уходит и ничего вам не говорит.\n\n"
     "Сохраните, чтобы проверить вечером. Или пришлите адрес в Direct, посмотрю бесплатно.\n\n"
     "#бизнесбишкек #сайтдлябизнеса #бишкек"),

    ("muzstore-seo", [(INK,
        '<h1>Первая страница Google за месяц</h1><p>MUZSTORE по запросу «музыкальный магазин '
        f'бишкек», ноябрь–декабрь 2026 года.</p><div class="fill end">{shot("muzstore.jpg")}'
        "</div>")],
     "Новый сайт MUZSTORE вышел на первую страницу Google за месяц по запросу «музыкальный "
     "магазин бишкек».\n\nДо этого на домене висела заглушка. За первые четыре недели из Google "
     "пришли 264 перехода.\n\nЧто сделал:\n— отдельную страницу под каждый раздел, бренд и товар;\n"
     "— гайды для покупателей: синтезатор или цифровое пианино, как выбрать укулеле.\n\n"
     "Честно: часть переходов — от тех, кто искал магазин по названию. И так быстро бывает не "
     "всегда, это зависит от конкуренции в нише." + LINK + "\n\n#seoбишкек #интернетмагазин #бишкек"),

    ("reklama-ili-seo", [(SIGNAL,
        '<h1>Реклама в Google или SEO?</h1><div class="fill mid"><div class="two">'
        f'<div style="background:{INK};color:#fff"><h2>Ads</h2>Заявки нужны сейчас<br><br>'
        "Платите за каждый клик<br><br>Выключили — переходы закончились</div>"
        f'<div style="background:#fff"><h2>SEO</h2>Есть несколько месяцев<br><br>'
        "За клики не платите<br><br>Копится со временем</div></div></div>")],
     "Реклама или SEO? Зависит от того, когда вам нужны заявки.\n\n"
     "Реклама в Google начинает показываться через несколько дней. Но работает, только пока вы "
     "платите.\n\nSEO набирает силу месяцами, зато за переходы из поиска платить не нужно.\n\n"
     "Если клиенты нужны уже сейчас, начните с рекламы, а SEO делайте параллельно. Если бюджет "
     "маленький и время есть, начните с SEO.\n\nНапишите в Direct, чем занимаетесь и в каком "
     "городе. Бесплатно посчитаю, сколько стоит клик в вашей нише.\n\n"
     "#googleads #рекламабишкек #бишкек"),

    ("sajt-k-letu", [(PAGE,
        '<h1>Сайт к лету готовят зимой</h1><p>Туристы выбирают тур и машину ещё до прилёта.</p>'
        '<div class="fill end">' + rows(
            ("Сайт и цены", "январь"), ("Google его изучает", "февраль"),
            ("Туристы сравнивают", "весна"), ("Сезон", "лето")) + "</div>")],
     "Туристы ищут тур, жильё и машину ещё до прилёта. Если сайт появится в июне, часть из них "
     "уже выбрала других.\n\nПоиску нужно время, чтобы узнать новый сайт. Поэтому к лету "
     "лучше готовиться сейчас.\n\nЧто сделать в первую очередь:\n— английскую версию;\n"
     "— цены прямо в списке туров или машин;\n— отдельную страницу под каждый тур или услугу;\n"
     "— кнопку WhatsApp, которая открывает нужный номер.\n\nРаботаете с туристами? Пришлите "
     "адрес сайта в Direct, бесплатно напишу, что исправить до сезона.\n\n"
     "#туризмкыргызстан #турыкыргызстан #бишкек"),

    ("cena-v-spiske", [(COBALT,
        '<h1 style="font-size:92px">«Цена по запросу»</h1><div class="fill end"><p>Клиент '
        "сравнивает три сайта. На двух цена есть.</p><p>Третьему он не напишет.</p></div>")],
     "«Цена по запросу» кажется удобной: можно посчитать под каждого.\n\n"
     "Но клиент открывает сразу несколько сайтов. Проще написать туда, где сумма уже видна.\n\n"
     "Если точной цены нет, напишите:\n— «от 5 000 сом»;\n"
     "— пример: «такой заказ стоил 12 000 сом»;\n— от чего зависит сумма.\n\n"
     "И поставьте цену в список услуг, а не только внутрь страницы.\n\n"
     "А у вас на сайте цены есть?\n\n#маркетингбишкек #бизнесбишкек #сайтдлябизнеса"),

    ("seo-razovo", [(SNOW,
        f'<h1>SEO без абонентки</h1><p>20 000 сом один раз, 7–10 дней.</p>'
        f'<div class="fill end" style="--dot:{COBALT}">' + bullets(
            "Исправляю ошибки, а не только присылаю отчёт",
            "До 30 запросов, по которым вас ищут",
            "Заголовки и тексты до 10 главных страниц",
            "Карточки в Google Картах и 2ГИС",
            "Через месяц — цифры до и после") + "</div>")],
     "Не всем нужно SEO с оплатой каждый месяц. Часто хватает один раз навести порядок.\n\n"
     "За 20 000 сом (сайт до 20 страниц):\n— нахожу и исправляю ошибки;\n"
     "— подбираю до 30 запросов;\n— переписываю заголовки и тексты до 10 главных страниц;\n"
     "— подключаю Google Search Console и Яндекс Вебмастер на ваш аккаунт;\n"
     "— настраиваю карточки в Google Картах и 2ГИС.\n\nЧерез месяц сравниваем цифры до и после.\n\n"
     "Место в выдаче не гарантирую: это решает Google. Если увижу, что SEO вам не поможет, "
     "скажу до оплаты." + LINK + "\n\n#seoбишкек #продвижениесайтов #бишкек"),

    ("besplatnyj-razbor", [(SIGNAL,
        '<h1 style="font-size:92px">Разберу ваш сайт бесплатно</h1><div class="fill end" '
        f'style="--dot:{INK}">' + bullets(
            "Пришлите адрес в Direct", "Посмотрю, как его видят клиент и Google",
            "Отвечу списком: что исправить и в каком порядке") + "</div>")],
     "Пришлите адрес сайта в Direct, и я напишу, что бы исправил.\n\n"
     "Проверю:\n— работают ли телефон, WhatsApp и форма;\n— понятны ли цены;\n"
     "— удобно ли с телефона;\n— находит ли вас Google.\n\n"
     "Отвечу списком прямо в чате, без созвона. Исправить можно самим или поручить мне.\n\n"
     "Я Адиль, делаю сайты, SEO, рекламу в Google и ботов в Бишкеке.\n\n"
     "#аудитсайта #сайтбишкек #бишкек"),
]


def main() -> None:
    feed = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350})
        temporary = OUT / "_.html"
        for post_id, slides, caption in POSTS:
            names = []
            for n, (background, body) in enumerate(slides, 1):
                color = "#fff" if background in (INK, COBALT) else INK
                swipe = "Листайте" if len(slides) > 1 and n == 1 else "weistudio.dev"
                temporary.write_text(
                    f'<meta charset="utf-8"><style>{CSS}</style><body style="background:'
                    f'{background};color:{color}">{body}<footer><b></b>Wei Studio<i>{swipe}</i>'
                    "</footer>", encoding="utf-8")
                page.goto(temporary.as_uri())
                page.evaluate("document.fonts.ready")
                over = page.evaluate("""() => [...document.querySelectorAll('h1,p,.big,.row,li,.two>div,footer')]
                    .filter(e => {const r=e.getBoundingClientRect(); return r.right>1000||r.bottom>1275||r.top<80||e.scrollWidth>e.clientWidth+2})
                    .map(e => e.className+e.innerText.slice(0,40))""")
                if over:
                    print("НЕ ПОМЕСТИЛОСЬ", post_id, n, over)
                name = f"{post_id}-{n}.jpg"
                page.screenshot(path=OUT / name, type="jpeg", quality=92)
                names.append(name)
            assert len(caption) <= 2200 and len(re.findall(r"#\w", caption)) <= 30
            feed.append({"id": post_id, "images": names, "caption": caption})
        temporary.unlink()
        browser.close()
    (OUT / "posts.json").write_text(
        json.dumps(feed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
