"""Утилита мгновенной перезагрузки операционной системы Windows для ОС ULTIM BETA."""

import sys
import os
import subprocess

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    if args is None:
        args = []

    print(f"\n {P}{B}=== СИСТЕМНЫЙ ПЕРЕЗАПУСК ULTIM BETA ==={E}")

    # Сценарий 1.txt: Защита от случайного вызова (команда winreboot без аргументов)
    if not args:
        print(f" {R}●{E} {B}{R}ВНИМАНИЕ:{E} {W}Вы запрашиваете мгновенную перезагрузку Windows!{E}")
        print(f" {Y}●{E} {GR}Все несохраненные файлы в открытых программах будут потеряны.{E}")
        print(f" {GR}Чтобы подтвердить действие, введите команду:{E} {Y}winreboot confirm{E}\n")
        return

    # Собираем аргумент подтверждения
    action = " ".join(args).lower()

    # Передаем выполнение во Вторую Часть для подачи звукового сигнала и вызова shutdown
    _execute_system_reboot(action)


def _execute_system_reboot(action):
    """Подает звуковой сигнал и отправляет Windows на принудительную перезагрузку"""
    if action == "confirm":
        print(f" {R}●{E} {R}Инициирован экстренный перезапуск ОС Windows...{E}")
        print(f" {GR}До связи в ULTIM BETA, соавтор! {E}\n")

        try:
            # Импортируем winsound для подачи звукового сигнала через спикер ПК
            import winsound
            # Частота звука 1000 Гц, длительность 500 миллисекунд
            winsound.Beep(1000, 500)
        except Exception:
            pass

        try:
            # Настройка скрытия консольного окна для фонового вызова утилиты shutdown
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

            # /r — перезагрузка, /t 0 — задержка 0 секунд, /f — принудительное закрытие зависшего софта
            cmd = ["shutdown", "/r", "/t", "0", "/f"]
            subprocess.Popen(cmd, startupinfo=startupinfo)

        except Exception as e:
            print(f" {R}●{E} {Y}Критическая ошибка вызова shutdown:{E} {e}\n")
    else:
        print(f" {R}●{E} {B}Ошибка:{E} Неверный код подтверждения. Используйте: {Y}winreboot confirm{E}\n")


if __name__ == "__main__":
    run(sys.argv[1:])
