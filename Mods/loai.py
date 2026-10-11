"""Локальный запуск .gguf нейросетей через встроенный движок. Использование: ai"""
import os
import sys
import platform
import subprocess
import time

# Фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def slow_print(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def get_models():
    # Находим корень проекта (выходим на уровень выше папки с модами)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ai_dir = os.path.join(base_dir, "Ai_Models")

    if not os.path.exists(ai_dir):
        os.makedirs(ai_dir)

    models = []
    try:
        for file in os.listdir(ai_dir):
            # Собираем только файлы моделей, игнорируя сам движок exe
            if file.lower().endswith(".gguf"):
                models.append({"name": file, "path": os.path.join(ai_dir, file)})
    except Exception:
        pass

    return sorted(models, key=lambda x: x["name"]), ai_dir


def run(args):
    # Находим пути к моделям и папке ИИ
    models, ai_dir = get_models()

    # ИСПРАВЛЕННЫЙ ПУТЬ: Теперь скрипт ищет движок внутри подпапки Server_llama
    cli_path = os.path.join(ai_dir, "Server_llama", "llama-cli.exe")

    # Проверяем наличие бинарного движка в новой подпапке
    if not os.path.exists(cli_path):
        print(f"\n {R}●{E} {Y}Ошибка: Встроенный движок не найден!{E}")
        print(f" {GR}Ожидаемый путь:{E} {cli_path}")
        print(f" {W}Пожалуйста, распакуйте все файлы из архива в папку {B}Ai_Models\\Server_llama{E}\n")
        return

    # СЦЕНАРИЙ 1: Папка пуста от моделей
    if not models:
        print(f"\n {Y}●{E} {W}В папке {B}Ai_Models{E}{W} не найдено .gguf моделей!{E}")
        print(f" {C}ℹ{E} Положите файлы {G}.gguf{E} прямо в корень папки {B}Ai_Models{E}.\n")
        return

    # СЦЕНАРИЙ 2: Поисковик (пользователь написал просто "ai")
    if not args:
        max_name_len = max((len(m['name']) for m in models), default=20)
        print(f"\n {B}{P} [ ULTIM ENGINE INTERNAL AI ] ━━━{E}")
        for idx, m in enumerate(models, 1):
            print(f"  {C}{idx:<2}{E} {GR}»{E} {B}{m['name']:<{max_name_len + 2}}{E} {G}(GGUF){E}")
        print(f" {B}{P}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        slow_print(f" {C}●{E} Для запуска введите: {B}loai <номер или имя_модели>{E}\n")
        return

    # СЦЕНАРИЙ 3: Стартер (разбор поискового запроса для инициализации инференса)
    if isinstance(args, list):
        query = " ".join(args).lower().strip()
    else:
        query = str(args).lower().strip()

    target_model = None

    if query.isdigit():
        idx = int(query) - 1
        if 0 <= idx < len(models):
            target_model = models[idx]

    if not target_model:
        for m in models:
            if query in m["name"].lower():
                target_model = m
                break

    if not target_model:
        print(f" {R}●{E} Модель '{query}' отсутствует в папке Ai_Models.")
        return

    print(f"\n {G}●{E} {W}Загрузка {B}{target_model['name']}{E} через автономное ядро...{E}")
    print(f" {GR}Разворачиваю локальный консольный контекст диалога...{E}\n")

    system_prompt = "Ты — официальный ИИ-ассистент операционной системы ULTIM BETA. Отвечай кратко, чётко, вежливо и на русском языке. Твой создатель — Миша. Только не упоминай постоянно моё имя, пожалуйста :)"

    cmd = [
        cli_path,
        "-m", target_model["path"],
        "-p", f"{system_prompt}\nПользователь: Привет!\nАссистент:",
        "-c", "4096",  # Сначала ключ, затем значение отдельной строкой
        "-n", "-1"  # Ограничение на генерацию (Нету)
    ]

    try:
        # Запускаем процесс в фоне через Popen, чтобы мы могли перехватить момент старта
        process = subprocess.Popen(cmd, cwd=os.path.dirname(cli_path))

        # Ждём ровно 0.8–1.2 секунды (подбери под скорость своего SSD/ПК)
        # Этого времени хватит, чтобы движок загрузился и напечатал зелёный промпт в консоль...
        time.sleep(1.0)

        # ...и БАЦ! Мгновенно очищаем экран консоли Windows до того, как модель начнёт отвечать!
        os.system('cls')

        # Передаём полное управление запущенному процессу чата
        process.wait()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f" {R}● Ошибка вызова бинарного ядра ИИ:{E} {e}")

    print(f"\n {Y}●{E} Сессия закрыта. Выгрузка из ОЗУ. Возврат в ядро {B}ULTIM BETA{E}.\n")