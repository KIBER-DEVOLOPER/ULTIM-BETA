"""Свежие новости напрямую с главной страницы РБК через сквозной HTML RegEx-парсер."""

import requests
import re
import traceback

# Твоя фирменная полная палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args):
    print(f" {Y}●{E} Чтение главной страницы РБК...")
    try:
        # Раз сервер перекидывает нас сюда, будем парсить главную страницу напрямую
        url = "https://rbc.ru"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers, timeout=5)
        response.encoding = 'utf-8'
        html_content = response.text

        # На главной РБК ссылки новостей содержат класс 'main__feed__link' или 'news-feed__item'
        # Вытаскиваем сразу пары: href (ссылка) и внутренний текст тега span (заголовок новости)
        # Шаблон ищет: <a href="ссылка" ...> ... <span ... class="...title..."> заголовок </span> ... </a>
        pattern = r'href="([^"]+?rbc\.ru/[^"]+?)".*?<span[^>]*?class="[^"]*?title[^"]*?"[^>]*?>(.*?)</span>'
        raw_matches = re.findall(pattern, html_content, re.IGNORECASE | re.DOTALL)

        print(f"\n {B}{L}ГЛАВНЫЕ НОВОСТИ РБК:{E}")

        # Передаем найденные пары во вторую часть для очистки и вывода
        _clean_and_print_web_news(raw_matches)

    except Exception as e:
        print(f"\n {R}● [КРИТИЧЕСКАЯ ОШИБКА СЕТИ]:{E} {Y}{e}{E}")
        print(f" {GR}{'─' * 50}{E}")
        traceback.print_exc()
        print(f" {GR}{'─' * 50}{E}\n")


def _clean_and_print_web_news(matches):
    """Очищает заголовки от HTML-тегов и выводит уникальные кликабельные строки"""
    if not matches:
        print(f" {R}●{E} {Y}Не удалось извлечь блоки новостей с веб-страницы.{E}")
        return

    printed_count = 0
    seen_urls = set()  # Множество для фильтрации дубликатов ссылок

    for url, title_html in matches:
        if printed_count >= 20:
            break

        full_url = url.strip()

        # Пропускаем дубликаты, чтобы список был чистым
        if full_url in seen_urls:
            continue

        # Очищаем заголовок от внутренних HTML-тегов (например, если внутри попадутся <strong> или <br>)
        title_text = re.sub(r'<[^>]+?>', '', title_html).strip()
        # Заменяем частые HTML-сущности на нормальные символы
        title_text = title_text.replace("&nbsp;", " ").replace("&quot;", '"').replace("&amp;", "&")

        # Пропускаем пустые строки или служебные разделы
        if not title_text or len(title_text) < 10:
            continue

        seen_urls.add(full_url)
        printed_count += 1

        # ANSI-последовательность для создания скрытой гиперссылки
        link_start = f"\033]8;;{full_url}\033\\"
        link_end = "\033]8;;\033\\"

        # Твоя фирменная золотая подчеркнутая кнопка перехода
        clickable_button = f"{link_start}{B}{L}{U}[ Читать на РБК ]{E}{link_end}"

        # Финальный красивый вывод в консоль Беты
        print(f"  {G}●{E} {W}{title_text}{E}  {clickable_button}")

    print()


if __name__ == "__main__":
    run([])
