"""Утилита мгновенного вызова панели Брандмауэра Windows для ОС ULTIM BETA."""

import sys
import os
import subprocess

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    print(f"\n {P}{B}=== СИСТЕМНЫЙ БРАНДМАУЭР ULTIM BETA ==={E}")
    print(f" {C}●{E} {W}Статус:{E} {G}Перехват управления...{E}")
    print(f" {GR}Вызываю официальную графическую панель безопасности Windows...{E}")

    try:
        # Настройка скрытия консольного окна для фонового процесса netsh/control
        startupinfo = None
        if sys.platform == "win32":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        # Передаем выполнение во Вторую Часть для мгновенного запуска cpl-апплета
        _launch_firewall_gui(startupinfo)

    except Exception as e:
        print(f" {R}●{E} {Y}Ошибка запуска панели:{E} {e}\n")


def _launch_firewall_gui(startupinfo):
    """Мгновенно открывает стандартное окно настроек Брандмауэра Windows"""
    import subprocess

    # control firewall.cpl — это системный апплет Windows для открытия настроек сети
    cmd = ["control", "firewall.cpl"]

    # Запускаем фоновый процесс без блокировки основного ядра Беты
    subprocess.Popen(cmd, startupinfo=startupinfo)
    print(f" {G}●{E} {G}Интерфейс брандмауэра успешно выведен на экран!{E}\n")


if __name__ == "__main__":
    run([])
