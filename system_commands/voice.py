"""Голосовое управление. Режим ожидания. Триггер: 'ULTIM'. Команда выхода: 'выключись'"""
import speech_recognition as sr
import os
import sys
import importlib
import difflib
from deep_translator import GoogleTranslator
import time

# Твои фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

# Список вариантов триггера
TRIGGER_VARIANTS = ["ultim", "юльтим", "ультим", "алтим", "юлтим", "ултим"]


def safe_online_translate(text_str):
    """Безопасный смысловой онлайн-перевод строго для строк с защитой от зависания"""
    text_clean = str(text_str).lower().strip()

    # =========================================================================
    # БИБЛИОТЕКА КОРНЕЙ ULTIM BETA (1 И 2 СКРИНШОТЫ)
    # =========================================================================

    # --- Встроенные ядерные утилиты ---
    if "помощ" in text_clean or "хелп" in text_clean or "справк" in text_clean: return "help"
    if "очист" in text_clean or "клс" in text_clean or "клас" in text_clean: return "cls"
    if "чек" in text_clean or "проверк" in text_clean: return "check"

    # --- Раздел: СИСТЕМНЫЕ ---
    if "бэкап" in text_clean or "резерв" in text_clean or "копир" in text_clean: return "backup"
    if "батаре" in text_clean or "заряд" in text_clean or "аккумул" in text_clean: return "battery"
    if "кальк" in text_clean or "счет" in text_clean or "математ" in text_clean: return "calc"
    if "док" in text_clean or "справочн" in text_clean or "инструкт" in text_clean: return "devdocs"
    if "днс" in text_clean or "dns" in text_clean: return "dns"
    if "драйвер" in text_clean or "дров" in text_clean or "оборудов" in text_clean: return "drivers"
    if "эко" in text_clean or "энерго" in text_clean or "сберег" in text_clean: return "eco"
    if "файнд" in text_clean or "поиск" in text_clean or "найти" in text_clean: return "find"
    if "фаервол" in text_clean or "брандмауэр" in text_clean or "защит" in text_clean: return "firewall"
    if "мод" in text_clean or "плагин" in text_clean or "модифик" in text_clean: return "mods"
    if "пип" in text_clean or "пакет" in text_clean or "инсталл" in text_clean: return "pipinstall"
    if "портскан" in text_clean or "сканируй порт" in text_clean: return "portscan"
    if "принт" in text_clean or "печать" in text_clean or "вывод" in text_clean: return "print"
    if "винребут" in text_clean: return "winreboot"
    if "ребут" in text_clean or "перезагруз" in text_clean: return "reboot"
    if "спек" in text_clean or "желез" in text_clean or "компонент" in text_clean: return "spec"
    if "скорост" in text_clean or "спидтест" in text_clean or "интернет" in text_clean: return "speedtest"
    if "старт" in text_clean or "запуск" in text_clean or "сайт" in text_clean: return "start"
    if "автозагруз" in text_clean or "автозапуск" in text_clean or "реестр" in text_clean: return "startup"
    if "стим" in text_clean or "игр" in text_clean or "steam" in text_clean: return "steam"
    if "систем" in text_clean or "характерист" in text_clean: return "system"
    if "войс" in text_clean or "голос" in text_clean or "ассист" in text_clean: return "voice"
    if "волюм" in text_clean or "громкост" in text_clean or "звук" in text_clean: return "volume"
    if "винкей" in text_clean or "горяч" in text_clean or "клавиш" in text_clean: return "winkey"

    # --- Раздел: ПОЛЬЗОВАТЕЛЬСКИЕ И МОДЫ ---
    if "лоаи" in text_clean or "нейросеть" in text_clean or "ии" in text_clean or "бот" in text_clean: return "loai"
    if "аи" in text_clean: return "ai"
    if "аски" in text_clean or "баннер" in text_clean or "рисунок" in text_clean: return "ascii"
    if "атом" in text_clean or "цитат" in text_clean or "атомик" in text_clean: return "atom"
    if "бдей" in text_clean or "салют" in text_clean or "создател" in text_clean: return "bday"
    if "др" in text_clean or "рождени" in text_clean or "счетчик" in text_clean: return "birthday"
    if "скуч" in text_clean or "иде" in text_clean or "бОРЕД" in text_clean: return "bored"
    if "календ" in text_clean or "дата" in text_clean or "число" in text_clean: return "calend"
    if "клик" in text_clean or "магазин" in text_clean or "укоин" in text_clean: return "clicker"
    if "коин" in text_clean or "монет" in text_clean or "подброс" in text_clean: return "coin"
    if "цвет" in text_clean or "коды" in text_clean or "палитр" in text_clean: return "color"
    if "фикс" in text_clean or "почин" in text_clean or "целостн" in text_clean: return "corefix"
    if "кубик" in text_clean or "рандом" in text_clean or "кост" in text_clean or "дайс" in text_clean: return "dice"
    if "днслукап" in text_clean or "dnslookup" in text_clean: return "dnslookup"
    if "фан" in text_clean or "шутк" in text_clean or "игра" in text_clean: return "fun"
    if "пинг" in text_clean or "задержк" in text_clean or "шлюз" in text_clean: return "gameping"
    if "ипдист" in text_clean or "расстоян" in text_clean: return "ipdist"
    if "ипи" in text_clean or "айпи" in text_clean or "слежк" in text_clean: return "iplocate"
    if "строк" in text_clean or "анализ кода" in text_clean or "вес кода" in text_clean: return "lines"
    if "мак" in text_clean or "mac" in text_clean or "физическ" in text_clean: return "macfind"
    if "матриц" in text_clean or "хакер" in text_clean or "эффект" in text_clean: return "matrix"
    if "новост" in text_clean or "рбк" in text_clean: return "news"
    if "нотиф" in text_clean or "уведомл" in text_clean: return "notify"
    if "парол" in text_clean or "пассген" in text_clean or "генератор пар" in text_clean: return "passgen"
    if "плей" in text_clean or "музык" in text_clean or "мелод" in text_clean or "динамик" in text_clean: return "playwave"
    if "портип" in text_clean or "сетев" in text_clean: return "portip"
    if "куар" in text_clean or "qr" in text_clean or "код" in text_clean: return "qr"
    if "секунд" in text_clean or "секундометр" in text_clean or "секме" in text_clean: return "secmetr"
    if "служба" in text_clean or "сервис" in text_clean: return "services"
    if "ссылк" in text_clean or "сократ" in text_clean: return "shortlink"
    if "сорт" in text_clean or "уборк" in text_clean or "загрузк" in text_clean: return "sort"
    if "таймер" in text_clean or "минут" in text_clean: return "timer"
    if "задач" in text_clean or "туду" in text_clean or "todo" in text_clean: return "todo"
    if "вирус" in text_clean or "тотал" in text_clean or "безопасн" in text_clean: return "virustot"
    if "веб" in text_clean or "доступн" in text_clean or "пинг сайт" in text_clean: return "webping"
    if "ворд" in text_clean or "текст" in text_clean or "анализ файл" in text_clean: return "wordcount"
    if "лого" in text_clean or "тема" in text_clean or "загрузчик тем" in text_clean: return "logo_edit"

    try:
        # Если это кастомная фраза (не команда), переводим её через онлайн-Google по смыслу
        translated = GoogleTranslator(source='ru', target='en').translate(text_clean)
        return str(translated).lower().strip()
    except Exception:
        return text_clean

def run(args):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folders = ["system_commands", "commands"]

    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 70  # Шумоподавление

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)

    print(f"\n{P}{B}=== ULTIM AI ASSISTANT ==={E}")
    print(f"{C}● Система активна. Жду триггер...{E}")

    while True:
        with sr.Microphone() as source:
            print(f"\r{Y}[ Ожидание ] Скажи 'ULTIM'...      {E}", end="")

            try:
                audio = recognizer.listen(source, timeout=None, phrase_time_limit=2)
                text = recognizer.recognize_google(audio, language="ru-RU").lower()

                if any(variant in text for variant in TRIGGER_VARIANTS):
                    print(f"\n{G}●{E} {B}{C}Слушаю тебя, Миша!{E}")

                    # Слушаем команду после триггера
                    audio_cmd = recognizer.listen(source, timeout=5, phrase_time_limit=8)
                    full_text = recognizer.recognize_google(audio_cmd, language="ru-RU").lower().strip()

                    if not full_text:
                        continue

                    print(f" {K}●{E} {W}Ввод:{E} {L}{full_text}{E}")

                    # --- ПРОВЕРКА НА ВЫКЛЮЧЕНИЕ ---
                    if any(word in full_text for word in ["выключись", "выход", "стоп", "заверши", "спокойной ночи"]):
                        print(f" {R}●{E} {Y}Понял, завершаю работу голосового мода. Пока!{E}")
                        break

                    words = full_text.split()
                    # ИСПРАВЛЕНИЕ: Извлекаем именно СТРОКУ (первый элемент списка), а не сам список!
                    first_word = words[0] if words else ""
                    cmd_args = words[1:] if len(words) > 1 else []

                    if not first_word:
                        continue

                    # НАСТОЯЩИЙ СМЫСЛОВОЙ ПЕРЕВОД
                    cmd_to_search = safe_online_translate(first_word)

                    # --- ВЫПОЛНЕНИЕ ВСТРОЕННЫХ И ЯДЕРНЫХ КОМАНД ---
                    import __main__

                    if cmd_to_search in ["help", "check", "cls"]:
                        if cmd_to_search == "cls":
                            os.system('cls')
                            print(f"\n{P}{B}=== ULTIM AI ASSISTANT ==={E}")
                        else:
                            print(f" {G}» Выполняю встроенную команду:{E} {B}{cmd_to_search}{E}")
                            if hasattr(__main__, 'run_command'):
                                try:
                                    __main__.run_command(cmd_to_search, cmd_args, folders, base_dir)
                                except Exception as e:
                                    print(f" {R}[!] Ошибка выполнения ядра: {e}{E}")
                                print(f" {GR}{'─' * 45}{E}")
                            else:
                                print(f" {R}[!] Ошибка: run_command не найден в главном файле.{E}")
                        time.sleep(0.5)

                    # Динамический поиск по папкам системы и модов
                    else:
                        all_cmds = {}
                        for folder in folders:
                            path = os.path.join(base_dir, folder)
                            if os.path.exists(path):
                                for f in os.listdir(path):
                                    if f.endswith(".py") and f != "__init__.py":
                                        all_cmds[f[:-3]] = folder

                        # Поиск совпадения (cutoff=0.3 для максимальной гибкости)
                        matches = difflib.get_close_matches(cmd_to_search, list(all_cmds.keys()), n=1, cutoff=0.3)

                        if matches:
                            found_cmd = matches[0]
                            folder = all_cmds[found_cmd]

                            if folder == "system_commands":
                                print(f" {G}» Выполняю системную команду:{E} {B}{found_cmd}{E}")

                            elif folder == "commands":
                                print(f" {G}» Выполняю команду:{E} {B}{found_cmd}{E}")

                            else:
                                print(f" {G}» Выполняю пользовательский мод:{E} {B}{found_cmd}{E}")

                            try:
                                module = importlib.import_module(f"{folder}.{found_cmd}")
                                importlib.reload(module)
                                module.run(cmd_args)
                            except Exception as e:
                                print(f" {R}● Ошибка внутри скрипта {found_cmd}:{E} {e}")
                        else:
                            print(f" {R}»{E} {Y}Не нашли совпадений для перевода '{cmd_to_search}'{E}")
                            print(f" {GR}Доступные утилиты на диске: {list(all_cmds.keys())}{E}")

                    print(f"{P}● Возврат в режим ожидания...{E}")

            except sr.UnknownValueError:
                continue
            except sr.RequestError:
                print(f"\n{R}● Ошибка: Нет связи с серверами распознавания Google.{E}")
                time.sleep(3)
            except SystemExit:
                break
            except Exception as e:
                # Если упадет что-то неизвестное, мы увидим ошибку, а не просто промолчим
                print(f" {R}[ Системный сбой цикла ]:{E} {e}")
                time.sleep(2)
                continue


if __name__ == "__main__":
    run([])
