"""Считает общее количество строк, вес кода и выводит глубокую аналитику."""

import os
import sys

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
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    total_size, files_count = 0, 0
    code_lines, comment_lines, empty_lines = 0, 0, 0
    in_multiline_comment = False

    print(f"\n {K}●{E} {C}Запуск глубокого анализа архитектуры...{E}")

    for root, _, files in os.walk(base_dir):
        if any(x in root for x in ['venv', '.idea', '__pycache__', 'ULTBACK']):
            continue

        for file in files:
            if file.endswith(".py"):
                files_count += 1
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)

                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        stripped = line.strip()

                        # Проверка пустых строк
                        if not stripped:
                            empty_lines += 1
                            continue

                        # Логика подсчета комментариев и документации
                        if stripped.startswith('"""') or stripped.endswith('"""') or stripped.startswith("'''"):
                            comment_lines += 1
                            if stripped.count('"""') == 1 or stripped.count("'''") == 1:
                                in_multiline_comment = not in_multiline_comment
                            continue

                        if in_multiline_comment or stripped.startswith('#'):
                            comment_lines += 1
                        else:
                            code_lines += 1

    total_lines = code_lines + comment_lines + empty_lines
    # Передаем собранные данные во вторую часть для отрисовки графиков
    _print_analytics(files_count, total_lines, total_size, code_lines, comment_lines, empty_lines)


def _print_analytics(files_count, total_lines, total_size, code_lines, comment_lines, empty_lines):
    """Выводит детальную статистику и красивую ASCII-диаграмму"""
    if total_lines == 0:
        print(f"  {R}[!] Код не найден.{E}")
        return

    # Расчет процентного соотношения
    p_code = (code_lines / total_lines) * 100
    p_comm = (comment_lines / total_lines) * 100
    p_empt = (empty_lines / total_lines) * 100

    # Длина диаграммы в символах кубиков
    bar_length = 20
    b_code = int((p_code / 100) * bar_length)
    b_comm = int((p_comm / 100) * bar_length)
    b_empt = bar_length - b_code - b_comm

    # Отрисовка графической полосы
    progress_bar = f"{G}█{E}" * b_code + f"{Y}█{E}" * b_comm + f"{GR}█{E}" * b_empt

    # Главный вывод на экран
    print(f"\n {Y}{B}━━━ АНАЛИТИКА ULTIM BETA ━━━{E}")
    print(f" {C}●{E} {W}Файлов кода:{E}  {C}{files_count}{E}")
    print(f" {C}●{E} {W}Вес проекта:{E}  {Y}{total_size / 1024:.2f} KB{E}")
    print(f" {C}●{E} {W}Всего строк:{E}  {B}{L}{total_lines}{E}\n")

    print(f" {B}СТРУКТУРА КОДА:{E}")
    print(f"   {G}■{E} {W}Рабочий код:{E}  {G}{code_lines:<5}{E} {GR}({p_code:.1f}%){E}")
    print(f"   {Y}■{E} {W}Комментарии:{E}  {Y}{comment_lines:<5}{E} {GR}({p_comm:.1f}%){E}")
    print(f"   {GR}■{E} {W}Разделители:{E}  {GR}{empty_lines:<5}{E} ({p_empt:.1f}%){E}\n")

    print(f" {B}ДИАГРАММА:{E}  [{progress_bar}]")
    print(f" {Y}{'━' * 30}{E}\n")


if __name__ == "__main__":
    run([])
