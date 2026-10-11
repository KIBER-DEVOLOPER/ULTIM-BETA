"""Утилита перевода системы в энергосберегающий режим для ОС ULTIM BETA."""

import sys
import os
import subprocess
import psutil

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def set_screen_brightness(percent):
    """Безопасно вызывает PowerShell с подавлением ошибок для стационарных ПК"""
    try:
        # Формируем команду PowerShell с флагом -ErrorAction SilentlyContinue
        # Это заставит Windows промолчать и не выводить красный текст, если WMI класс равен NULL
        ps_script = (
            f"$b = Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods -ErrorAction SilentlyContinue; "
            f"if ($b) {{ $b.WmiSetBrightness(0, {percent}) }} else {{ exit 404 }}"
        )

        # Запускаем процесс в скрытом системном режиме Windows
        cmd = ["powershell", "-NoProfile", "-Command", ps_script]

        process = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        )

        # Если PowerShell вернул код выхода 404 — значит это стационарный ПК (WMI класс пустой)
        if process.returncode == 404:
            return False
        return True
    except Exception:
        return False


def run(args=None):
    if args is None:
        args = []

    print(f"\n {P}{B}=== РЕЖИМ ЭНЕРГОСБЕРЕЖЕНИЯ ULTIM BETA ==={E}")

    if not args:
        battery = psutil.sensors_battery()
        status_text = f"{Y}Автономная работа{E}" if battery and not battery.power_plugged else f"{G}Питание от сети{E}"
        percent = f"{B}{battery.percent}%{E}" if battery else f"{GR}Не определено (Стационарный ПК){E}"

        print(f" {C}●{E} {W}Источник питания:{E} {status_text}")
        print(f" {C}●{E} {W}Текущий заряд:{E}    {percent}")
        print(f" {GR}Чтобы активировать режим экономии, напиши:{E} {Y}eco max{E}\n")
        return

    # Передаем выполнение во Вторую Часть для включения экономии электроэнергии
    _activate_eco_mode(args)


def _activate_eco_mode(args):
    """Включает схему экономии и выводит сбалансированный отчет для ноутбуков и ПК"""
    action = " ".join(args).lower()

    if action == "max":
        print(f" {C}●{E} {W}Активация профиля максимальной экономии...{E}")

        try:
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

            # Включаем встроенный энергоэффективный режим Windows через powercfg
            eco_guid = "a1841308-3541-4fab-bc81-f71556f20b4a"
            cmd_power = ["powercfg", "/setactive", eco_guid]

            subprocess.Popen(cmd_power, startupinfo=startupinfo)
            print(f" {G}●{E} Схема питания Windows успешно изменена на {G}[Энергосбережение]{E}")

        except Exception as e:
            print(f" {R}●{E} {GR}Предупреждение: Не удалось изменить схему питания ({e}){E}")

        # Запускаем бесшумный WMI-запрос яркости экрана
        if set_screen_brightness(10):
            print(f" {G}●{E} Яркость встроенной матрицы принудительно снижена до {B}10%{E}")
        else:
            # Умный вывод данных специально для твоего стационарного ПК!
            print(f" {Y}●{E} {Y}Внимание:{E} {GR}Аппаратная яркость монитора ПК регулируется кнопками экрана.{E}")

        print(f" {G}✔{E} {W}Энергосберегающий режим ULTIM BETA полностью активирован!{E}\n")
    else:
        print(f" {R}●{E} {B}Ошибка:{E} Неизвестный аргумент. Используйте: {Y}eco max{E}\n")


if __name__ == "__main__":
    run(sys.argv[1:])
