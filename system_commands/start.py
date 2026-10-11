"""Запускает сайты, файлы или папки (ULTIMATE EDITION v13.1)"""
import os
import sys
import subprocess
import webbrowser
import time
import difflib      # Добавили библиотеку для сравнения строк


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


# Цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m',  # C -Циан (голубой)
        '\033[92m',  # G -Зелёный
        '\033[93m',  # Y -Жёлтый
        '\033[0m',   # E -Сброс цвета (End)
        '\033[1m',   # B -Жирный шрифт
        '\033[91m',  # R -Красный
        '\033[90m',  # GR -Тёмно-серый (полупрозрачный)
        '\033[95m',  # K -Фиолетовый/пурпурный
        '\033[94m',  # P -Синий
        '\033[33m',  # L -Золотой/тёмно-жёлтый
        '\033[37m',  # W -Белый
        '\033[4m')   # U -Подчёркнутый текст


def find_best_match(target, search_paths):
    """Каскадный поиск: сначала тотальный Desktop, затем ограниченный поиск по остальным путям"""
    import difflib
    import os
    target_clean = target.lower().replace(" ", "").replace("_", "").replace("-", "").replace(".", "")
    desktop_paths = [
        os.path.normpath(os.path.join(os.path.expanduser("~"), "Desktop")),
        os.path.normpath("C:\\Users\\Public\\Desktop")
    ]
    other_paths = [p for p in search_paths if os.path.normpath(p) not in desktop_paths]
    # --- ЭТАП 1.txt: ИЩЕМ СТРОГО НА РАБОЧИХ СТОЛАХ (Глубина не ограничена) ---
    desktop_candidates = []
    for base_path in desktop_paths:
        if not os.path.exists(base_path): continue
        for root, dirs, files in os.walk(base_path):
            if any(x in root for x in ['AppData', '$RECYCLE.BIN', 'System32']): continue
            for name in files + dirs:
                name_lower = name.lower()
                full_path = os.path.join(root, name)
                name_clean = name_lower.replace(".lnk", "").replace(".exe", "").replace(".url", "")
                name_clean = name_clean.replace(" ", "").replace("_", "").replace("-", "").replace(".", "")
                if not name_clean: continue
                if target_clean == name_clean:
                    similarity = 1.0
                elif target_clean in name_clean or name_clean in target_clean:
                    similarity = 0.9
                else:
                    similarity = difflib.SequenceMatcher(None, target_clean, name_clean[:len(target_clean)]).ratio()
                if similarity >= 0.85:
                    score = 10
                    if name_lower.endswith(('.lnk', '.url')):
                        score = 1
                    elif name_lower.endswith('.exe'):
                        score = 2
                    elif os.path.isdir(full_path):
                        score = 3
                    if target_clean == name_clean: score = 0.1
                    desktop_candidates.append((score, 1 - similarity, len(name), full_path))
    # Если на Рабочем столе нашли хоть что-то — мгновенно отдаем и НЕ ИДЕМ в Документы!
    if desktop_candidates:
        desktop_candidates.sort()
        return desktop_candidates[0][3]
    # --- ЭТАП 2: ИЩЕМ В ОСТАЛЬНЫХ ПАПКАХ (С жесткой глубиной 1.txt уровень) ---
    other_candidates = []
    for base_path in other_paths:
        if not os.path.exists(base_path): continue
        for root, dirs, files in os.walk(base_path):
            # ТВОЯ ИДЕЯ: Уменьшаем глубину поиска до 1.txt уровня вложенности для остальных папок!
            if root.count(os.sep) - base_path.count(os.sep) > 1:
                del dirs[:]
                continue
            for name in files + dirs:
                name_lower = name.lower()
                full_path = os.path.join(root, name)
                name_clean = name_lower.replace(".lnk", "").replace(".exe", "").replace(".url", "").replace(" ", "")
                if target_clean in name_clean or name_clean in target_clean:
                    score = 5
                    if os.path.isdir(full_path): score = 6
                    other_candidates.append((score, len(name), full_path))
        if other_candidates:
            other_candidates.sort()
            return other_candidates[0][2]
    return None


def run(args):
    if not args:
        slow_print(f" {R}●{E} {B}Ошибка:{E} Укажите цель (сайт, файл или папку).")
        return
    target = " ".join(args)
    # --- СПИСОК БЫСТРЫХ СИСТЕМНЫХ КОМАНД ---
    sys_apps = ['cmd', 'calc', 'notepad', 'taskmgr', 'control', 'explorer']
    if target.lower() in sys_apps:
        slow_print(f" {G}●{E} Запуск {B}{target}{E} ...")
        os.system(f"start {target}")
        return
    # ---------------------------------------
    # ПРОВЕРКА НА ПРЯМУЮ ССЫЛКУ
    domains = ('.com', '.ru', '.net', '.org', '.io', '.gov', '.edu', '.online')
    if target.startswith(("http", "www")) or (target.endswith(domains) and "/" not in target):
        url = target if target.startswith("http") else "https://" + target
        slow_print(f" {C}●{E} Открываю веб-ресурс: {Y}{url}{E}")
        webbrowser.open(url)
        return
    search_paths = [
        os.path.join(os.path.expanduser("~"), "Desktop"),
        "C:\\Users\\Public\\Desktop",
        os.getcwd(),
        os.path.join(os.path.expanduser("~"), "Documents"),
        "C:\\Games", "D:\\Games"
    ]
    slow_print(f" {C}●{E} Поиск '{target}' (вероятностный анализ)...")
    final_path = find_best_match(target, search_paths)
    if final_path:
        if os.path.isdir(final_path):
            found_sub = False
            try:
                for f in os.listdir(final_path):
                    if f.lower().endswith((".exe", ".lnk", ".url")):
                        if "crash" in f.lower() or "handler" in f.lower():
                            continue
                        final_path = os.path.join(final_path, f)
                        found_sub = True
                        break
            except Exception:
                pass
            if not found_sub:
                slow_print(f" {Y}●{E} Найдена папка. Открываю в проводнике...")
        full_system_path = os.path.abspath(final_path)
        slow_print(f" {G}●{E} Найдено: {B}{os.path.basename(final_path)}{E}")
        slow_print(f" {GR} Путь на диске: {full_system_path}{E}")
        try:
            if final_path.lower().endswith(('.lnk', '.url')):
                os.system(f'start "" "{final_path}"')
            elif sys.platform == "win32":
                os.startfile(os.path.normpath(final_path))
            else:
                subprocess.Popen(["xdg-open", final_path], stdout=subprocess.DEVNULL, start_new_session=True)
            slow_print(f" {G}●{E} Процесс запущен успешно.")
        except Exception as e:
            os.system(f'start /B "" "{final_path}"')
    else:
        slow_print(f" {R}●{E} Объект '{target}' не найден.")


if __name__ == "__main__":
    run([])

