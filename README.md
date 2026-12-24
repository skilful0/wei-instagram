# Посты Wei Studio для Instagram

Отсюда бот берёт посты для [@wei.outsourcing](https://www.instagram.com/wei.outsourcing/).
Репозиторий публичный, потому что картинку скачивает сам Instagram. Ключи и пароли сюда не класть.

- `posts.json` — очередь: id, картинки, подпись. Бот идёт по порядку.
- `render.py` — рисует картинки и собирает `posts.json`: `python3 render.py` (нужен Playwright).
- id вышедшего поста не менять: по нему бот помнит, что уже опубликовано.
