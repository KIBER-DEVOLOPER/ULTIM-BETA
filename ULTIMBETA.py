import importlib
import importlib.util  # <-- НАМЕРТВО ИСПРАВИЛИ ОШИБКУ ЯДРА ТУТ!
import sys
import os
import traceback
import shlex
import re
import time
import subprocess
import json
from pathlib import Path
sys.dont_write_bytecode = True

# ------------ 🌈 ТВОИ ФИРМЕННЫЕ ЦВЕТА -------------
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

WHITE, RED, YELLOW, GREEN, CIAN, NULL = W, R, Y, G, C, E

# КЛАСС УПРАВЛЕНИЯ ЯДРОМ ДЛЯ МОДОВ (ULTIM BETA API)


class UltimAPI:
    def __init__(self):
        self.ROOT = {"Commands": {}, "Paths": {"ROOT": ""}}
        self.colors = {"WHITE": W, "RED": R, "YELLOW": Y, "GREEN": G, "CIAN": C, "NULL": E}

CORE_API = UltimAPI()
# Железобетонная сквозная регистрация API для любых модов!
sys.modules["ultim_core_api"] = CORE_API


def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def set_title(title):
    if sys.platform == "win32":
        os.system(f"title {title}")
    else:
        sys.stdout.write(f"\x1b]2;{title}\x07")


def get_doc(folder, cmd_name, full=False):
    """Встроенный метод получения документации из файлов"""
    module_path = f"{folder}.{cmd_name}"
    try:
        if module_path in sys.modules:
            mod = importlib.reload(sys.modules[module_path])
        else:
            mod = importlib.import_module(module_path)
        doc = mod.__doc__
        if not doc: return "Нет описания"
        return doc.strip() if full else doc.strip().split('\n')[0]
    except:
        return "Ошибка чтения"


# СИСТЕМА И ЗАГРУЗКА МОДОВ (МАЙНКРАФТ-СТИЛЬ ДЛЯ ULTIM BETA)
def _load_and_init_mods(base_dir):
    """ Автоматически ищет и включает моды при запуске ULTIM BETA """
    mods_dir = Path(base_dir) / "Mods"
    if not mods_dir.exists():
        mods_dir.mkdir(parents=True, exist_ok=True)

    for file in mods_dir.glob("*.py"):
        if file.name.startswith("__"): continue

        # ⚡ ИСПРАВЛЕНИЕ: Безопасное имя команды без опасных точек!
        # Переводим 'Clicker_game.MOD' в 'clicker_game_mod'
        cmd_name = file.stem.lower().replace(".", "_")

        # Регистрируем мод в глобальной базе команд ядра
        CORE_API.ROOT["Commands"][cmd_name] = {"file": file.name, "folder": "Mods"}

        try:
            # Импортируем модуль, используя его реальное имя файла на диске
            spec = importlib.util.spec_from_file_location(cmd_name, file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if hasattr(module, "init"):
                module.init(CORE_API)
        except Exception as e:
            print(f" {R}[КОНФЛИКТ]: Не удалось загрузить мод {file.name}: {e}{E}")


def show_help(args, folders, base_dir):
    """Встроенный справочник ULTIM BETA с поддержкой папки Mods"""
    folder_labels = {
        "system_commands": "СИСТЕМНЫЕ",
        "commands": "ПОЛЬЗОВАТЕЛЬСКИЕ",
        "Mods": "КАСТОМНЫЕ МОДЫ"
    }

    # 1.txt. Если запросили помощь по конкретной команде (например: help ai)
    if args:
        target = args[0] if isinstance(args, list) and args else args
        # Ищем файл в Системных, Пользовательских и в Mods
        for fld in folders + ["Mods"]:
            path = os.path.join(base_dir, fld, f"{target}.py")
            if os.path.exists(path):
                desc = get_doc(fld, target, full=True)
                print(f"\n {B}{Y}ИНФОРМАЦИЯ: {str(target).upper()}{E}")
                print(f" {C}{'━' * 40}{E}\n {W}{desc}{E}\n {C}{'━' * 40}{E}\n")
                return
        print(f"{R}[!] Команда '{target}' не найдена.{E}")
        return

    # 2. Если вызвали просто help — выводим весь общий список
    print(f"\n {B}{Y}СПРАВОЧНИК КОМАНД{E}")

    # folders — это ["system_commands", "commands"], добавляем туда "Mods"
    for fld in folders + ["Mods"]:
        path = os.path.join(base_dir, fld)
        if not os.path.exists(path): continue

        # Сканируем файлы скриптов
        files = [f for f in os.listdir(path) if f.endswith(".py") and f != "__init__.py"]
        if not files: continue

        label = folder_labels.get(fld, fld.upper())
        print(f"\n {C}{B}{label}{E} {C}{'━' * 30}{E}")

        for file in sorted(files):
            cmd = file[:-3]
            desc = get_doc(fld, cmd, full=False)

            if fld == "system_commands":
                icon = "●"
            elif fld == "commands":
                icon = "+"
            else:
                icon = "▫ "

            print(f"   {G}{icon}{E} {B}{cmd:<14}{E} {GR}»{E} {desc}")

        print(f" {C}{'━' * (len(label) + 31)}{E}")
    print()


def check_libraries(args=[]):
    """Интеллектуальный анализатор: check (моды) или check global (все либы в Python)"""
    import importlib.util

    # Переводим аргументы в нижний регистр для проверки
    mode = args[0].lower().strip() if args else ""

    # =========================================================================
    # РЕЖИМ 2: ГЛОБАЛЬНЫЙ СКАНЕР ВСЕХ БИБЛИОТЕК В PYTHON (check global)
    # =========================================================================
    if mode in ["global", "все", "all", "глобал"]:
        print(f"\n {P}{B}Запуск глобального сканера окружения Python...{E}")
        print(f" {GR}Сканирую директорию: {sys.executable}{E}\n")

        try:
            # Делаем быстрый, нативный и скрытый вызов pip list через json-вывод
            cmd = [sys.executable, "-m", "pip", "list", "--format=json"]
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
            stdout, _ = process.communicate()

            # Парсим полученный список установленных пакетов
            installed_packages = json.loads(stdout)

            total = len(installed_packages)
            print(f" {B}{Y}ГЛОБАЛЬНЫЙ СТЕК БИБЛИОТЕК PYTHON ({total} шт.){E}")
            print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")

            for i, pkg in enumerate(installed_packages, 1):
                name = pkg["name"]
                version = pkg["version"]

                # Рисуем красивый, ровный пиксельный список с версиями
                line_start = f"  {G}[{i}/{total}]{E} {W}Пакет:{E} {C}{name:<25}{E}"
                print(f"{line_start} {GR}»{E} {Y}v{version}{E}")

                # Крошечная микро-пауза, если список огромный, чтобы консоль не зависала
                if i % 30 == 0: time.sleep(0.05)

            print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
            print(f" {G}● СУПЕР!{E} Глобальный анализ завершён успешно.\n")

        except Exception as e:
            print(f" {R}[!] Ошибка глобального сканирования: {e}{E}\n")
        return

    # =========================================================================
    # РЕЖИМ 1: ТВОЙ СТАНДАРТНЫЙ ЛОКАЛЬНЫЙ СКАНЕР МОДОВ (По умолчанию)
    # =========================================================================
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"\n {P}{B}Запуск динамического анализа кода ULTIM BETA...{E}")

    # Расширенный список встроенных модулей и под-модулей, которые нужно скрыть
    stdlib = {
        "os", "sys", "time", "json", "subprocess", "shutil", "datetime", "calendar",
        "math", "random", "shlex", "io", "urllib", "platform", "re", "select",
        "socket", "hashlib", "traceback", "threading", "winreg", "ctypes", "importlib",
        "__main__", "base64", "builtins", "difflib", "msvcrt", "pathlib", "string",
        "tkinter", "webbrowser", "winsound", "zipfile", "abc", "functools", "itertools",
        "timeit", "collections", "pydoc", "pickle", "copy", "glob", "fnmatch",
        # ФИКС ПОД-МОДУЛЕЙ МИШИ: Вырезаем внутренности pycaw, comtypes и tkinter
        "AudioUtilities", "CLSCTX_ALL", "cast", "colorchooser", "GoogleTranslator"
    }

    target_folders = ["commands", "system_commands", "Mods"]
    found_imports = set()

    import_re = re.compile(r"(?:^|\s+)import\s+([a-zA-Z0-9_]+)")
    from_re = re.compile(r"(?:^|\s+)from\s+([a-zA-Z0-9_]+)\s+import")

    for folder in target_folders:
        folder_path = os.path.join(base_dir, folder)
        if os.path.exists(folder_path):
            for root, _, files in os.walk(folder_path):
                for file in files:
                    if file.endswith(".py") and file != "__init__.py":
                        try:
                            with open(os.path.join(root, file), "r", encoding="utf-8", errors="ignore") as f:
                                for line in f:
                                    if "#" in line: line = line.split("#")
                                    for match in import_re.finditer(line): found_imports.add(match.group(1).strip())
                                    for match in from_re.finditer(line): found_imports.add(match.group(1).strip())
                        except:
                            pass

    all_project_libs = sorted(list(found_imports - stdlib - set(target_folders)))

    if not all_project_libs:
        print(f" {G}●{E} {G}Система полностью укомплектована! Внешних зависимостей не обнаружено.{E}\n")
        return

    total = len(all_project_libs)
    installed_count = 0

    print(f"\n {B}{Y}АНАЛИЗ ЗАПЧАСТЕЙ ULTIM BETA (Динамический стек модов){E}")
    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")

    for i, pkg in enumerate(all_project_libs, 1):
        display_name = pkg
        if pkg == "bs4":
            display_name = "beautifulsoup4"
        elif pkg == "PIL":
            display_name = "pillow"
        elif pkg == "Crypto":
            display_name = "pycryptodome"
        elif pkg == "speech_recognition":
            display_name = "speechrecognition"
        elif pkg == "typing_extensions":
            display_name = "typing-extensions"

        print(f" {Y}●{E} {GR}[{i}/{total}]{E} {W}Проверка:{E} {C}{display_name:<20}{E}", end="\r")

        mapping = {
            "beautifulsoup4": "bs4", "pillow": "PIL", "pycryptodome": "Crypto",
            "speechrecognition": "speech_recognition", "typing-extensions": "typing_extensions"
        }
        pkg_to_check = mapping.get(pkg.lower(), pkg.replace("-", "_"))

        try:
            found = importlib.util.find_spec(pkg_to_check) is not None
            if found:
                print(f" {G}●{E} {GR}[{i}/{total}]{E} {W}Пакет:{E} {C}{display_name:<20}{E} {G}УСТАНОВЛЕН{E}  ")
                installed_count += 1
            else:
                print(f" {R}●{E} {GR}[{i}/{total}]{E} {W}Пакет:{E} {Y}{display_name:<20}{E} {R}ОТСУТСТВУЕТ{E}")
        except:
            print(f" {R}●{E} {GR}[{i}/{total}]{E} {W}Пакет:{E} {Y}{display_name:<20}{E} {R}ОТСУТСТВУЕТ{E}")

    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
    status_color = G if installed_count == total else Y
    print(f" {G}●{E} {K}Готовность используемого стека:{E} {status_color}{installed_count}/{total}{E}")

    if installed_count < total:
        print(f" {R}●{E} {Y}Не все используемые модули найдены. Напиши 'pipinstall', выбери режим 4.{E}\n")
    else:
        print(f" {G}●{E} {G}Все активные моды полностью укомплектованы библиотеками!{E}\n")


def run_command(cmd_name, args, folders, base_dir):
    if cmd_name in ["help", "?", "хелп", "помощь"]:
        show_help(args, folders, base_dir)
        return True

    # ==== 🔐 РАБОЧАЯ БЛОКИРОВКА ОТКЛЮЧЕННЫХ МОДОВ ====
    disabled_mods = getattr(sys, "autom_disabled_mods", [])
    if cmd_name in disabled_mods:
        print(f" {R}[!] Мод '{cmd_name}' отключен в настройках системы.{E}")
        return True
    # ===================================================
    # Сканируем системные, пользовательские папки + папку Mods!
    for folder in folders + ["Mods"]:
        module_path = f"{folder}.{cmd_name.replace('/', '.')}"
        try:
            if module_path in sys.modules:
                module = importlib.reload(sys.modules[module_path])
            else:
                module = importlib.import_module(module_path)
            if hasattr(module, 'run'):
                set_title(f"Работает: {cmd_name}")
                module.run(args)
                set_title("ULTIM BETA v1.8")
                return True
        except ImportError:
            continue
        except Exception:
            print(f"\n{R}{B}[!] Ошибка в '{cmd_name}':{E}")
            traceback.print_exc()
            return True
    return False


def main():
    # Намертво чиним проблему путей из System32!
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)

    folders = ["system_commands", "commands"]

    try:
        # Зашиваем базовый корень в API беты
        if "Paths" in CORE_API.ROOT and "ROOT" in CORE_API.ROOT["Paths"]:
            CORE_API.ROOT["Paths"]["ROOT"] = base_dir

        # Безопасно разворачиваем структуру папок проекта и __init__.py файлы
        for f in folders + ["Mods"]:
            path = os.path.join(base_dir, f)
            if not os.path.exists(path):
                os.makedirs(path, exist_ok=True)

            init = os.path.join(path, "__init__.py")
            if not os.path.exists(init):
                with open(init, "w", encoding="utf-8") as fi:
                    pass

        sys_cmd_path = os.path.join(base_dir, "system_commands")
        if os.path.exists(sys_cmd_path):
            for cmd in os.listdir(sys_cmd_path):
                if cmd.endswith(".py"):
                    CORE_API.ROOT["Commands"][cmd[:-3]] = {"file": cmd, "folder": "system_commands"}

        user_cmd_path = os.path.join(base_dir, "commands")
        if os.path.exists(user_cmd_path):
            for cmd in os.listdir(user_cmd_path):
                if cmd.endswith(".py"):
                    CORE_API.ROOT["Commands"][cmd[:-3]] = {"file": cmd, "folder": "commands"}

    except Exception as e:
        print(e)
        os.system('pause')

    os.system('cls' if os.name == 'nt' else 'clear')
    set_title("ULTIM BETA v1.8")

    _load_and_init_mods(base_dir)
    print(f"""{C}{B}
                      _   _ _ _____ ___ __  __     ____  _____ _____  _    
                     | | | | |_   _|_ _|  \/  |   | __ )| ____|_   _|/ \   
                     | | | | | | |  | || |\/| |   |  _ \|  _|   | | / _ \  
                     | |_| | | | |  | || |  | |   | |_) | |___  | |/ ___ \ 
                      \___/|_| |_| |___|_|  |_|   |____/|_____| |_/_/   \_\ 
                        {E}{P}{B}━━━━━━━━━━━━━ {Y}EDITION: ULTIM BETA{P} ━━━━━━━━━━━━━{E}""")

    # Инфо-строка
    print(
        f"              {K}STATUS: {G}● ENABLED{E} {K}|{E} {L}VERSION: {C}1.8{E} {K}|{E} {L}<Create code a in good time>{E}\n")

    # === 🛡️ БРОНЕБОЙНЫЙ ПЕРЕХВАТ МОДА АЛИАСОВ: ЕСЛИ ЕГО НЕТ, ОН ИГНОРИТСЯ И НЕ КРАШИТ СИСТЕМУ ===
    try:
        from Mods.alias import replace_alias
    except (ImportError, AttributeError):
        # Если файл Mods/alias.py удален, переименован или в нем баг — создаем заглушку в ОЗУ
        def replace_alias(user_input):
            return user_input

    while True:
        try:
            prompt = f"{G}{B}developer{E}:{C}~{E}{B}{E} "
            u_input = input(prompt).strip()
            if not u_input: continue
            # ==== 🚀 СУПЕР-ПАРСЕР КОНВЕЙЕРА (РАЗБИВАЕМ СТРОКУ ПО '|') ====
            sub_inputs = u_input.split("|")

            for single_input in sub_inputs:
                single_input = single_input.strip()
                if not single_input: continue

                # 💥 ТОЧНЫЙ ПЕРЕХВАТ ИЗ ОЗУ ДЛЯ КАЖДОЙ КОМАНДЫ (Сработает даже заглушка!)
                single_input = replace_alias(single_input)

                # # Оригинальный разбор команды через shlex
                try:
                    parts = shlex.split(single_input)
                except:
                    parts = single_input.split()

                if not parts: continue

                cmd_name = parts[0].lower()
                args = parts[1:]

                if cmd_name == "exit":
                    # Выходим из внешнего цикла полностью
                    return

                elif cmd_name == "pipinstall":
                    run_installer()
                    continue

                elif cmd_name == "check":
                    check_libraries(args)
                    continue


                # Пасхалки :)
                elif cmd_name == "hello_world":
                    print("\n 👀 Ого, классика! Ты помнишь, с чего всё начиналось?")
                    time.sleep(1)
                    continue

                # ==== 🛠️ ВСТРОЕННАЯ ОЧИСТКА ЭКРАНА С ПОДДЕРЖКОЙ ЛОГОТИПОВ ИЗ МОДОВ ====
                elif cmd_name in ["cls", "clear", "очистить"]:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    custom_logo = getattr(sys, "custom_logo_buffer", None)
                    if custom_logo:
                        print(custom_logo)
                    else:
                        print(f"""{C}{B}
                      _   _ _ _____ ___ __  __     ____  _____ _____  _    
                     | | | | |_   _|_ _|  \/  |   | __ )| ____|_   _|/ \   
                     | | | | | | |  | || |\/| |   |  _ \|  _|   | | / _ \  
                     | |_| | | | |  | || |  | |   | |_) | |___  | |/ ___ \ 
                      \___/|_| |_| |___|_|  |_|   |____/|_____| |_/_/   \_\ 
                        {E}{P}{B}━━━━━━━━━━━━━ {Y}EDITION: ULTIM BETA{P} ━━━━━━━━━━━━━{E}""")

                    # ОРИГИНАЛЬНАЯ ИНФО-СТРОКА С РОДНЫМИ ОТСТУПАМИ
                    print(
                        f"              {K}STATUS: {G}● ENABLED{E} {K}|{E} {L}VERSION: {C}1.8{E} {K}|{E} {L}<Create code a in good time>{E}\n")
                    continue

                # Запуск команды через родную функцию ядра run_command
                if not run_command(cmd_name, args, folders, base_dir):
                    print(f"{R}Команда '{cmd_name}' не найдена.{E}")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\n{R}[Критическая ошибка]: {e}{E}")


def install_logic(package_list, force_upgrade=False):
    if not package_list:
        print(f" {G}●{E} {W}Все необходимые библиотеки уже присутствуют в системе!{E}")
        return

    # Переводим аргументы в список строк, если пришла чистая строка
    if isinstance(package_list, str):
        package_list = package_list.split()

    # Очищаем от возможных старых флагов
    upgrade_flags = ["--upgrade", "-U", "--update"]
    clean_package_list = [p for p in package_list if p.lower() not in upgrade_flags]

    if not clean_package_list:
        print(f" {R}●{E} {R}Ошибка: Не введено имя пакета для обработки.{E}\n")
        return

    total = len(clean_package_list)
    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
    for i, pkg in enumerate(clean_package_list, 1):
        # Если включен force_upgrade, пишем "Обновление", иначе "Установка"
        action_text = "Обновление:" if force_upgrade else "Установка:"
        print(f" {Y}●{E} {GR}[{i}/{total}]{E} {W}{action_text}{E} {C}{pkg:<20}{E}", end="\r")
        try:
            cmd = [sys.executable, "-m", "pip", "install"]
            if force_upgrade:
                cmd.append("--upgrade")
            cmd.append(pkg)

            # Вызываем скрытый процесс установки/обновления [INDEX]
            subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f" {G}●{E} {GR}[{i}/{total}]{E} {W}{action_text}{E} {C}{pkg:<20}{E} {G}OK{E}      ")
        except Exception:
            print(f" {R}●{E} {GR}[{i}/{total}]{E} {W}{action_text}{E} {R}{pkg:<20}{E} {R}FAIL{E}    ")
    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")


def scan_project_dependencies(base_dir):
    """Интеллектуальный сканер: находит все внешние импорты в папках модов"""
    target_folders = ["commands", "system_commands", "Mods"]
    found_imports = set()

    # Список встроенных библиотек Python, которые не нужно ставить через pip
    stdlib = {
        "os", "sys", "time", "json", "subprocess", "shutil", "datetime", "calendar",
        "math", "random", "shlex", "io", "urllib", "platform", "re", "select",
        "socket", "hashlib", "traceback", "threading", "winreg", "ctypes", "importlib",
        "__main__"  # ФИКС: Намертво вырезаем системный триггер запуска из депенденси-логов!
    }

    # Регулярные выражения для поиска импортов
    import_re = re.compile(r"^\s*import\s+([a-zA-Z0-9_]+)")
    from_re = re.compile(r"^\s*from\s+([a-zA-Z0-9_]+)\s+import")

    for folder in target_folders:
        folder_path = os.path.join(base_dir, folder)
        if not os.path.exists(folder_path):
            continue

        for root, _, files in os.walk(folder_path):
            for file in files:
                if file.endswith(".py") and file != "__init__.py":
                    try:
                        with open(os.path.join(root, file), "r", encoding="utf-8", errors="ignore") as f:
                            for line in f:
                                # Ищем чистые импорты
                                match_import = import_re.match(line)
                                if match_import:
                                    found_imports.add(match_import.group(1))

                                # Ищем импорты через 'from ... import'
                                match_from = from_re.match(line)
                                if match_from:
                                    found_imports.add(match_from.group(1))
                    except:
                        pass

    # Отсекаем встроенные модули и локальные папки самого проекта
    external_libs = found_imports - stdlib - set(target_folders)

    # Проверяем, какие из найденных либ реально отсутствуют в системе прямо сейчас
    missing_libs = []
    for lib in sorted(external_libs):
        try:
            # Пробуем импортировать либу в ОЗУ
            __import__(lib)
        except ImportError:
            # Исправляем имена известных библиотек (например, bs4 -> beautifulsoup4)
            if lib == "bs4":
                missing_libs.append("beautifulsoup4")
            elif lib == "PIL":
                missing_libs.append("pillow")
            else:
                missing_libs.append(lib)

    return missing_libs


def run_installer(args=[]):
    # Если аргументы переданы из консоли (на случай, если починишь проброс)
    if args:
        args_str = " ".join(args) if isinstance(args, list) else str(args)
        tokens = args_str.strip().split()
        upgrade_flags = ["--upgrade", "-U", "--update"]
        is_upgrade_call = any(flag in [t.lower() for t in tokens] for flag in upgrade_flags)
        clean_tokens = [t for t in tokens if t.lower() not in upgrade_flags]

        if is_upgrade_call and clean_tokens:
            install_logic(clean_tokens, force_upgrade=True)
            return
        elif clean_tokens:
            install_logic(clean_tokens, force_upgrade=False)
            return

    # =========================================================================
    # ГРАФИЧЕСКОЕ МЕНЮ (Вызов без аргументов)
    # =========================================================================
    os.system('cls' if os.name == 'nt' else 'clear')
    slow_print(f"{C}{B}┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    slow_print(f"┃ {Y}ULTIM INSTALLER v2.0{C} | {G}STATUS: READY{C}       ┃")
    slow_print(f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}\n")

    slow_print(f" {K}●{E} {W}ВЫБЕРИТЕ РЕЖИМ ПОДГОТОВКИ СИСТЕМЫ:{E}")

    # Выводим стандартные пресеты (1-3)
    for key, val in PACKAGES.items():
        print(f"   {G}{key}.{E} {B}{val['name']:<16}{E} {GR}» {val['desc']}{E}")

    # Пункт 4
    print(f"   {G}4.{E} {Y}{B}АВТО-СКАНИРОВАНИЕ{E} {C}(Умный поиск недостающих внешних либ в проекте){E} {L}● NEW ●{E}")

    # 💥 ТВОЙ НОВЫЙ 5 РЕЖИМ ОБНОВЛЕНИЯ!
    print(f"   {G}5.{E} {P}{B}ОБНОВЛЕНИЕ ПАКЕТА{E} {C}(Принудительный апгрейд установленной либы){E} {L}● НОВОЕ ●{E}")

    try:
        choice = input(f"\n {C}»{E} {W}Номер режима (1-5) или '0' для отмены:{E} ").strip()
        if choice == "0":
            os.system('cls' if os.name == 'nt' else 'clear')
            return

        base_dir = os.path.dirname(os.path.abspath(__file__))

        # =========================================================================
        # ОБРАБОТКА РЕЖИМА 5 (ОБНОВЛЕНИЕ)
        # =========================================================================
        if choice == "5":
            slow_print(f"\n {P}●{E} {B}ВХОД В РЕЖИМ АПГРЕЙДА ЗАВИСИМОСТЕЙ{E}")
            target_pkg = input(f" {C}»{E} {W}Введите точное имя библиотеки для обновления:{E} ").strip()

            if not target_pkg:
                print(f" {R}●{E} {Y}Имя не введено. Отмена...{E}")
                time.sleep(1.5)
                return

            slow_print(f" {Y}●{E} Подключение к серверам PyPI для апгрейда {C}{target_pkg}{E}...")
            # Вызываем install_logic со специальным флагом force_upgrade=True! [INDEX]
            install_logic(target_pkg, force_upgrade=True)

            slow_print(f"\n {G}●{E} {B}ПРОЦЕСС ОБНОВЛЕНИЯ УСПЕШНО ЗАВЕРШЁН!{E}")
            input(f"\n {GR}Нажмите Enter, чтобы вернуться в ULTIM...{E}")
            os.system('cls' if os.name == 'nt' else 'clear')

        elif choice == "4":
            slow_print(f"\n {Y}●{E} {W}Запуск глубокого анализа модов в {C}ULTIM BETA{W}...{E}")
            missing = scan_project_dependencies(base_dir)

            if missing:
                slow_print(f" {Y}●{E} {W}Обнаружено {R}{len(missing)}{W} недостающих библиотек для твоих модов:{E}")
                print(f"   {GR}{', '.join(missing)}{E}\n")
                confirm = input(f" {C}»{E} {W}Установить их автоматически? (y/n):{E} ").strip().lower()
                if confirm in ['y', 'yes', 'д', 'да', '']:
                    install_logic(missing, force_upgrade=False)
                    slow_print(f"\n {G}●{E} {B}ВСЕ ОТСУТСТВУЮЩИЕ МОДУЛИ ИНТЕГРИРОВАНЫ!{E}")
            else:
                print(f"\n {G}● СУПЕР!{E} Сканирование завершено. Ни одного пропущенного импорта не найдено!")

            input(f"\n {GR}Нажмите Enter, чтобы вернуться в ULTIM...{E}")
            os.system('cls' if os.name == 'nt' else 'clear')

        elif choice in PACKAGES:
            mode = PACKAGES[choice]
            slow_print(f"\n {Y}●{E} {W}Режим:{E} {B}{mode['name']}{E} {W}активирован.{E}")
            install_logic(mode['list'], force_upgrade=False)
            slow_print(f"\n {G}●{E} {B}ВСЕ БИБЛИОТЕКИ УСТАНОВЛЕНЫ УСПЕШНО!{E}")
            input(f"\n {GR}Нажмите Enter, чтобы вернуться в ULTIM...{E}")
            os.system('cls' if os.name == 'nt' else 'clear')
        else:
            print(f" {R}●{E} {Y}Такого режима нет. Возврат...{E}")
            time.sleep(2)

    except KeyboardInterrupt:
        print(f"\n {R}●{E} {W}Установка прервана пользователем.{E}")


PACKAGES = {
    "1": {
        "name": "СТАНДАРТ",
        "desc": f"{W}Стандарт{E}  {C}(System Commands){E}",
        "list": ["requests", "colorama", "psutil"]
    },
    "2": {
        "name": "ОПЫТНЫЙ",
        "desc": f"{W}Опытный{E}   {C}(Main Commands+System Commands){E}",
        "list": ["requests", "yt-dlp", "wikipedia", "beautifulsoup4", "pyttsx3",
                 "pyautogui", "pycaw", "comtypes", "lyricsgenius", "qrcode"]
    },
    "3": {
        "name": "ДЛЯ РАЗРАБОТЧИКА",
        "desc": f"{W}Для Разработчика{E} {C}(Полный набор (40 библиотек){E} {L}● Рекомендуемый набор ●{E}",
        "list": [
            "MouseInfo", "PyAudio", "PyGetWindow", "PyRect", "aiohappyeyeballs",
            "aiohttp", "aiosignal", "async-timeout", "attrs", "beautifulsoup4",
            "brotli", "certifi", "charset-normalizer", "comtypes", "deep-translator",
            "frozenlist", "g4f", "idna", "multidict", "nest-asyncio2", "pillow",
            "propcache", "psutil", "pyautogui", "pycaw", "pycryptodome", "pymsgbox",
            "pyperclip", "pyscreeze", "pytweening", "requests", "setuptools",
            "soupsieve", "speechrecognition", "typing-extensions", "urllib3",
            "wikipedia", "yarl", "yt-dlp", "pip", "qrcode",
        ]
    }
}


if __name__ == "__main__":
    main()