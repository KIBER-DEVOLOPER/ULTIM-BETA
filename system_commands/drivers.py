"""Детальный список оборудования, USB и питания."""
import psutil
import subprocess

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


def get_wmic(command):
    try:
        res = subprocess.check_output(f"wmic {command}", shell=True).decode('utf-8', errors='ignore')
        lines = [line.strip() for line in res.split('\n') if line.strip()]
        return lines[1:] if len(lines) > 1 else ["Не найдено"]
    except: return ["Ошибка доступа"]


def run(args):
    print(f"\n {P}{B}=== КАРТА ОБОРУДОВАНИЯ ULTIM ==={E}")

    # 1.txt. Видео и Мониторы
    print(f"\n {C}━ ГРАФИКА ━{E}")
    gpus = get_wmic("path win32_VideoController get name")
    for gpu in gpus: print(f"   {G}●{E} {W}{gpu}{E}")

    # 2. Звук
    print(f"\n {C}━ АУДИО ━{E}")
    audio = get_wmic("path win32_SoundDevice get name")
    for dev in audio: print(f"   {G}●{E} {W}{dev}{E}")

    # 3. USB-Устройства (НОВОЕ)
    print(f"\n {C}━ USB КОНТРОЛЛЕРЫ ━{E}")
    usb = get_wmic("path Win32_USBController get name")
    for u in usb[:3]: # Берем первые 3, чтобы не спамить
        print(f"   {Y}●{E} {W}{u}{E}")

    # 4. Питание и Батарея (НОВОЕ)
    print(f"\n {C}━ ПИТАНИЕ ━{E}")
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        status = "Заряжается" if battery.power_plugged else "От батареи"
        b_color = G if percent > 50 else (Y if percent > 20 else R)
        print(f"   {b_color}●{E} {B}Заряд:{E} {percent}% {GR}({status}){E}")
    else:
        print(f"   {G}●{E} {W}Стационарный ПК (Сеть){E}")

    # 5. Система и BIOS
    print(f"\n {C}━ СИСТЕМА ━{E}")
    board = get_wmic("baseboard get product")
    bios = get_wmic("bios get smbiosbiosversion")
    print(f"   {K}●{E} {B}Плата:{E} {Y}{board[0]}{E}")
    print(f"   {K}●{E} {B}BIOS: {E} {Y}{bios[0]}{E}")

    print(f"\n {P}{'━' * 35}{E}\n")
