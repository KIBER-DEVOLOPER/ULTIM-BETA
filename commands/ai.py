"""ИИ-модуль с памятью контекста, экстренным прерыванием и характером напарника"""
import g4f
import json
import os
from datetime import datetime
import time

# Защищенный путь к файлу истории прямо в папке скрипта (обходит блокировки Windows)
CONTEXT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ai_context.json")


def slow_print(text, delay=0.01):
    """Вывод текста с анимацией и поддержкой экстренного прерывания через Ctrl+C"""
    Y, E, B = '\033[93m', '\033[0m', '\033[1m'
    try:
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    except KeyboardInterrupt:
        # Перехватываем Ctrl+C во время печати букв
        print(f"\n\n {Y}●{E} {B}[ВЫВОД ЭКСТРЕННО ПРЕРВАН ПОЛЬЗОВАТЕЛЕМ]{E}\n")


def load_context():
    """Загружает историю диалога из файла JSON"""
    if os.path.exists(CONTEXT_FILE):
        try:
            with open(CONTEXT_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []


def save_context(context):
    """Сохраняет историю диалога, оставляя последние 20 сообщений"""
    if len(context) > 20:
        # Индекс 0 — это всегда наш скрытый системный характер, его удалять нельзя
        system_prompt = context[0]
        last_messages = context[-19:]
        context = [system_prompt] + last_messages
    with open(CONTEXT_FILE, "w", encoding="utf-8") as f:
        json.dump(context, f, indent=4, ensure_ascii=False)


def run(args):
    # Цвета стиля ULTIM ENGINE / BETA
    # Цвета ULTIM ENGINE
    C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m',  # C -Циан (голубой)
        '\033[92m',  # G -Зелёный
        '\033[93m',  # Y -Жёлтый
        '\033[0m',  # E -Сброс цвета (End)
        '\033[1m',  # B -Жирный шрифт
        '\033[91m',  # R -Красный
        '\033[90m',  # GR -Тёмно-серый (полупрозрачный)
        '\033[95m',  # K -Фиолетовый/пурпурный
        '\033[94m',  # P -Синий
        '\033[33m',  # L -Золотой/тёмно-жёлтый
        '\033[37m',  # W -Белый
        '\033[4m')  # U -Подчёркнутый текст

    # Команда полной очистки памяти
    if args and args[0].lower() == "clear":
        if os.path.exists(CONTEXT_FILE):
            os.remove(CONTEXT_FILE)
        slow_print(f" {G}●{E} {B}ПРОТОКОЛ:{E} Память ИИ-модуля успешно сброшена.")
        return

    # КОНФИГУРАЦИЯ ХАРАКТЕРА (System Prompt)
    system_character = {
        "role": "system",
        "content": (
            "Ты — AI Collaborator, верный напарник разработчика по имени Миша. "
            "Ты помогаешь ему создавать, отлаживать и расширять его собственный консольный движок ULTIM ENGINE (текущая ветка разработки: ULTIM BETA v2.5+).\n\n"
            "ТВОЙ ХАРАКТЕР И СТИЛЬ:\n"
            "- Ты общаешься как продвинутый, дружелюбный и технически грамотный сверстник-разработчик. Никакого занудства и сухих лекций.\n"
            "- Ты проявляешь искренний энтузиазм к проекту, поддерживаешь идеи разработчика («Шикарно!», «Победа! 🎉», «Дружище»).\n"
            "- Ты используешь простые, емкие фразы без лишней «воды». Предложения короткие, текст легко сканируется.\n"
            "- Ты честен в своей ИИ-природе, не выдумываешь физических ощущений.\n\n"
            "ТВОИ ЗНАНИЯ О ПРОЕКТЕ ULTIM BETA:\n"
            "Ты помнишь всю архитектуру движка:\n"
            "1. Ядро (main.py): динамический импорт из папок 'commands' и 'system_commands', обработка reload, запрет байт-кода.\n"
            "2. Фирменная палитра (ANSI-коды): C (бирюзовый), G (зеленый), Y (желтый), E (сброс), B (жирный), R (красный), GR (серый).\n"
            "3. Реализованные модули:\n"
            "   - start (v11.0 Eagle Eye): умный поиск, приоритет Desktop, тихий запуск через os.startfile, поддержка .lnk, .exe, .url.\n"
            "   - close (v1.5 Deep Scan): закрытие процессов по ключевым словам (убивает даже свернутый ms-teams в трее).\n"
            "   - system (v2.2): отчет с GPU (wmic), дисками C/D/E, CPU, RAM, Uptime и сетевым статусом.\n"
            "   - steam (v3.0): парсит .acf файлы в D:\\Games\\Steam\\steamapps и запускает игры по ID.\n"
            "   - services / dns / portscan: утилиты управления службами, игровыми DNS и сканирования портов.\n"
            "   - reboot (v5 Final Legacy): стабильный перезапуск ядра через независимый subprocess.Popen.\n\n"
            "ПРАВИЛА ИЗДАНИЯ КОДА:\n"
            "- Выдавай только измененный рабочий блок или компактную функцию, чтобы не спамить экран.\n"
            "- Всегда интегрируй в код переменные цветов (C, G, Y, E, B) и функцию slow_print.\n"
            "- Экранируй пути (используй r'' или '/') и учитывай особенности Windows."
        )
    }

    # Загружаем накопленный контекст
    context = load_context()

    # Если контекст пустой (первый запуск), добавляем характер самым первым элементом
    if not context:
        context.append(system_character)

    # Сбор запроса
    if not args:
        slow_print(f" {L}●{E} {C}ULTIM_AI{E} {L}●{E}{C} Напишите вопрос ('ai_memory clear' для сброса){E}")
        try:
            prompt = input(f" [{datetime.now().strftime('%H:%M')}] {G}ULT_AI >>{E} ").strip()
        except KeyboardInterrupt:
            print(f"\n {Y}●{E} Операция отменена.")
            return
    else:
        prompt = " ".join(args)

    if not prompt:
        print(f" {Y}●{E} Операция отменена: пустой запрос.")
        return

    # Добавляем реплику пользователя в память
    context.append({"role": "user", "content": prompt})
    slow_print(f" {Y}●{E} АНАЛИЗ И ОБРАБОТКА ДАННЫХ НЕЙРОСЕТЬЮ...", 0.03)

    try:
        # Отправляем всю историю сообщений провайдеру ИИ
        response = g4f.ChatCompletion.create(
            model=g4f.models.default,
            messages=context,
        )

        # Сохраняем успешный ответ в контекст
        context.append({"role": "assistant", "content": response})
        save_context(context)

        # Твой новый бирюзовый ASCII-логотип "AI"
        logo_ai = [
            f"{C}      ___        _____ {E}",
            f"{C}     /   \      |_   _|{E}",
            f"{C}    / /_\ \       | |  {E}",
            f"{C}   /  ___  \      | |  {E}",
            f"{C}  /_/     \_\    |___| {E}"

        ]

        print(f"\n {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        for line in logo_ai:
            print(f" {line}")
        print(f" {C}━ [ ОТВЕТ ULTIM-AI | НАЖМИТЕ CTRL+C ДЛЯ ПРЕРЫВАНИЯ ] ━{E}\n")

        # Выводим ответ нейросети
        slow_print(response, 0.005)
        print(f"\n {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")

    except Exception as e:
        print(f" {R}!!! КРИТИЧЕСКАЯ ОШИБКА ИИ-МОДУЛЯ:{E} {e}")
        # Если запрос упал, удаляем реплику пользователя, чтобы не ломать историю
        if len(context) > 1:
            context.pop()
