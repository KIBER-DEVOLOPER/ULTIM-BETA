"""Мониторинг и управление системными службами Windows"""
import psutil
import time


def slow_print(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def run(args):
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

    if not args:
        print(f"\n {B}{Y}━━━ [ СИСТЕМНЫЕ СЛУЖБЫ ] ━━━{E}")
        print(f" {B}{'ИМЯ СЛУЖБЫ':<25} | {'СТАТУС':<12} | {'ОПИСАНИЕ'}{E}")
        print(f" {C}{'━' * 60}{E}")

        count = 0
        for service in psutil.win_service_iter():
            try:
                info = service.as_dict()
                status_color = G if info['status'] == 'running' else GR
                status_text = "АКТИВНА" if info['status'] == 'running' else "СТОП"

                print(f"  {B}{info['name']:<24}{E} | {status_color}{status_text:<10}{E} | {info['display_name'][:30]}")
                count += 1
                if count >= 20:  # Показываем первые 20, чтобы не спамить экран
                    break
            except:
                continue
        print(f" {C}{'━' * 60}{E}")
        slow_print(f" {C}●{E} Доступен поиск: {B}services <ключевое слово>{E}\n")
        return

    # Поиск службы
    query = " ".join(args).lower()
    print(f" {C}●{E} Поиск служб по запросу '{B}{query}{E}'...")

    found = False
    for service in psutil.win_service_iter():
        try:
            info = service.as_dict()
            if query in info['name'].lower() or query in info['display_name'].lower():
                status_color = G if info['status'] == 'running' else R
                status_text = "RUNNING" if info['status'] == 'running' else "STOPPED"
                print(f"  {C}»{E} {B}{info['name']}{E} [{status_color}{status_text}{E}] — {info['display_name']}")
                found = True
        except:
            continue

    if not found:
        print(f" {R}●{E} Служб с таким именем не найдено.")
