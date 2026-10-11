"""Сортирует файлы в downloads. Использование: downsort"""
import os
import shutil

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
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_dir = os.path.join(base_path, "Downloads")
    categories = {
        'Фото': ['.jpg', '.jpeg', '.png', '.gif'],
        'Видео': ['.mp4', '.mkv', '.avi'],
        'Музыка': ['.mp3', '.wav', '.flac'],
        'Текстовики': ['.pdf', '.txt', '.docx']
    }
    print(f" {K}●{E} {C}Начинаю sorting...{E}")
    count = 0
    for file in os.listdir(src_dir):
        path = os.path.join(src_dir, file)
        if os.path.isfile(path):
            ext = os.path.splitext(file)[1].lower()
            for cat, exts in categories.items():
                if ext in exts:
                    target = os.path.join(src_dir, cat)
                    os.makedirs(target, exist_ok=True)
                    shutil.move(path, os.path.join(target, file))
                    print(f"   {GR}»{E} {W}{file}{E} {P}->{E} {G}{cat}{E}")
                    count += 1
    print(f" {G}●{E} {W}Готово! Разобрано файлов:{E} {L}{count}{E}")
