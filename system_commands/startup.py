"""Список программ в автозагрузке реестра."""
import winreg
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


def run(args):
    print(f"\n {P}{B}=== АВТОЗАГРУЗКА WINDOWS ==={E}")
    paths = [
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        r"Software\Microsoft\Windows\CurrentVersion\RunOnce"
    ]

    for path in paths:
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, path)
            for i in range(winreg.QueryInfoKey(key)[1]):
                name, val, _ = winreg.EnumValue(key, i)
                print(f"   {Y}●{E} {W}{name:<15}{E} {GR}»{E} {C}Active{E}")
            winreg.CloseKey(key)
        except:
            pass
    print(f" {P}{'━' * 30}{E}\n")
