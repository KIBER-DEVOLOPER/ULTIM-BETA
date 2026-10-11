"""Быстрое переключение игровых и системных DNS-серверов"""
import os
import sys
import subprocess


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

    if os.name != 'nt':
        print(f" {R}●{E} Команда поддерживается только в Windows.")
        return
    print(f"\n {C}1.{E} {B}Google DNS{E}   (8.8.8.8 / 8.8.4.4)  — Стабильность")
    print(f" {C}2.{E} {B}Cloudflare{E}   (1.1.1.1 / 1.0.0.1)  — Минимальный пинг + шифрование данных")
    print(f" {C}3.{E} {B}Авто (DHCP){E}                       — Сброс настроек")
    choice = input(f"\n {B}Выберите режим (1-3):{E} ").strip()
    interface = "Ethernet"
    try:
        if choice == "1":
            print(f" {C}●{E} Установка Google DNS...")
            subprocess.check_call(f'netsh interface ip set dns name="{interface}" source=static address=8.8.8.8',
                                  shell=True)
            subprocess.check_call(f'netsh interface ip add dns name="{interface}" addr=8.8.4.4 index=2', shell=True)
            print(f" {G}●{E} {B}УСПЕХ:{E} Google DNS успешно активирован.")
        elif choice == "2":
            print(f" {C}●{E} Установка Cloudflare DNS...")
            subprocess.check_call(f'netsh interface ip set dns name="{interface}" source=static address=1.1.1.1',
                                  shell=True)
            subprocess.check_call(f'netsh interface ip add dns name="{interface}" addr=1.0.0.1 index=2', shell=True)
            print(f" {G}●{E} {B}УСПЕХ:{E} Cloudflare DNS успешно активирован.")
        elif choice == "3":
            print(f" {C}●{E} Сброс параметров DNS...")
            subprocess.check_call(f'netsh interface ip set dns name="{interface}" source=dhcp', shell=True)
            print(f" {G}●{E} {B}УСПЕХ:{E} DNS сброшен на автоматическое получение.")
        else:
            print(f" {R}●{E} Отмена операции.")
    except subprocess.CalledProcessError:
        print(f" {R}●{E} {B}Ошибка:{E} Запустите консоль от имени Администратора!")
