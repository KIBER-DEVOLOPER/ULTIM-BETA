"""Управление библиотекой Steam: глубокий автоматический поиск и запуск игр"""
import os
import sys
import re
import time
import webbrowser
import winreg


def slow_print(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def get_installed_games():
    library_folders = set()
    # Автоматический поиск основного пути Steam через системный реестр Windows
    steam_path = None
    try:
        # Проверяем 64-битный и 32-битный пути в реестре
        for hkey in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                key = winreg.OpenKey(hkey, r"Software\Valve\Steam")
                steam_path, _ = winreg.QueryValueEx(key, "SteamPath")
                winreg.CloseKey(key)
                if steam_path:
                    break
            except FileNotFoundError:
                continue
    except Exception:
        pass

    # Если в реестре чисто, пробуем стандартные дефолтные пути на диске C:\
    if not steam_path:
        possible_defaults = [
            r"C:\Program Files (x86)\Steam",
            r"C:\Program Files\Steam",
            r"D:\Games\Steam\steamapps",
        ]
        for p in possible_defaults:
            if os.path.exists(p):
                steam_path = p
                break
    # Если папка Steam найдена, формируем путь к основному steamapps
    if steam_path:
        default_path = os.path.normpath(os.path.join(steam_path, "steamapps")).lower()
        if os.path.exists(default_path):
            library_folders.add(default_path)

        # Читаем дополнительные библиотеки (другие диски D:\, E:\ и т.д.) из libraryfolders.vdf
        vdf_path = os.path.join(default_path, "libraryfolders.vdf")
        if os.path.exists(vdf_path):
            try:
                with open(vdf_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    # Ищем все пути к сторонним библиотекам
                    paths = re.findall(r'"path"\s+"([^"]+)"', content)
                    for p in paths:
                        # Корректно экранируем двойные слэши из VDF и нормализуем путь
                        p_cleaned = p.replace("\\\\", "\\")
                        p_norm = os.path.normpath(os.path.join(p_cleaned, "steamapps")).lower()
                        if os.path.exists(p_norm):
                            library_folders.add(p_norm)
            except:
                pass

    # Если вообще ничего не нашли (Steam не установлен), возвращаем пустой список
    if not library_folders:
        return []

    games = []
    # Сканируем манифесты .acf во всех автоматически найденных библиотеках
    for folder in library_folders:
        try:
            for file in os.listdir(folder):
                if file.startswith("appmanifest_") and file.endswith(".acf"):
                    try:
                        with open(os.path.join(folder, file), "r", encoding="utf-8", errors="ignore") as f:
                            content = f.read()
                            appid = re.search(r'"appid"\s+"([^"]+)"', content)
                            name = re.search(r'"name"\s+"([^"]+)"', content)
                            if appid and name:
                                game_name = name.group(1).strip()
                                game_data = {"id": appid.group(1), "name": game_name}
                                if game_data not in games:
                                    games.append(game_data)
                    except:
                        continue
        except:
            continue

    return sorted(games, key=lambda x: x["name"])


def run(args):
    # Цвета ULTIM ENGINE
    C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
        '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
    )

    slow_print(f" {C}●{E} Чтение манифестов игровой библиотеки Steam...")
    games = get_installed_games()

    if not games:
        print(f" {Y}●{E} Игры не найдены. Проверьте папки библиотек.")
        return

    # Вывод списка игр
    if not args:
        # Безопасный расчет максимальной длины с ограничением (не более 45 символов на имя для красоты)
        max_name_len = min(max((len(game['name']) for game in games), default=20), 45)
        extra_padding = 2

        print(f"\n {B}{Y} [ STEAM GAME LIBRARY ] ━━━{E}")
        for idx, game in enumerate(games, 1):
            # Если имя слишком длинное, аккуратно обрезаем его многоточием
            display_name = game['name']
            if len(display_name) > max_name_len:
                display_name = display_name[:max_name_len-3] + "..."

            print(f"  {C}{idx:<2}{E} {GR}»{E} {B}{display_name:<{max_name_len + extra_padding}}{E} {G}(ID: {game['id']}){E}")
        print(f" {B}{Y}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        slow_print(f" {C}●{E} Для запуска введите: {B}steam <номер или название>{E}\n")
        return

    # Обработка аргументов
    if isinstance(args, list):
        query = " ".join(args).lower().strip()
    else:
        query = str(args).lower().strip()

    target_game = None

    # 1. Поиск по номеру в списке
    if query.isdigit():
        idx = int(query) - 1
        if 0 <= idx < len(games):
            target_game = games[idx]

    # 2. Поиск по ТОЧНОМУ совпадению названия (чтобы избежать ложных срабатываний нечеткого поиска)
    if not target_game:
        for game in games:
            if game["name"].lower() == query:
                target_game = game
                break

    # 3. Нечеткий поиск (если точное совпадение не найдено)
    if not target_game:
        for game in games:
            if query in game["name"].lower():
                target_game = game
                break

    # Запуск игры
    if target_game:
        slow_print(f" {G}●{E} Запуск {B}{target_game['name']}{E} через системный протокол Steam...")
        webbrowser.open(f"steam://run/{target_game['id']}")
    else:
        print(f" {R}●{E} Объект '{query}' отсутствует в текущей библиотеке.")


if __name__ == '__main__':
    # Эмуляция запуска из вашей консоли с аргументами или без
    # Например: run([]) или run(['Counter-Strike'])
    run(sys.argv[1:])
