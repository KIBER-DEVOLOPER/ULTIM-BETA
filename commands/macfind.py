"""Поиск физического MAC-адреса устройства по его IP в сети."""

import os
import re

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
    if not args:
        print(f"  {R}[!] Ошибка: Укажите IP-адрес цели. Пример: macfind 192.168.1.5{E}")
        return

    ip_target = args[0]
    # Пингуем узел 1.txt раз, чтобы Windows обновила свою ARP-таблицу
    os.system(f"ping -n 1 -w 500 {ip_target} > nul")

    with os.popen(f"arp -a {ip_target}") as arp_output:
        data = arp_output.read()

    mac_match = re.search(r"([0-9a-fA-F]{2}[:-]){5}([0-9a-fA-F]{2})", data)

    if mac_match:
        mac_address = mac_match.group(0).upper()
        print(f"   {G}●{E} {B}Физический адрес (MAC){E} {GR}»{E} {mac_address}")
    else:
        print(f"  {R}[-] MAC-адрес для {ip_target} не найден в текущем сетевом сегменте.{E}")
