"""Утилита текстового анализа файлов для ОС ULTIM BETA."""

import os
import sys

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    if not args:
        print(f"\n {R}●{E} {B}Ошибка:{E} Укажите путь к файлу. Пример: {Y}wordcount notes.txt{E}\n")
        return

    # Собираем путь к файлу, если в имени есть пробелы
    file_path = " ".join(args)

    # Проверяем, существует ли файл физически на диске
    if not os.path.exists(file_path):
        print(f"\n {R}●{E} {B}Ошибка:{E} Файл {Y}'{file_path}'{E} не найден в системе.\n")
        return

    # Проверяем, что это именно файл, а не папка
    if os.path.isdir(file_path):
        print(f"\n {R}●{E} {B}Ошибка:{E} {Y}'{file_path}'{E} является папкой, а не текстовым файлом.\n")
        return

    try:
        # Открываем файл в безопасном режиме чтения с поддержкой UTF-8
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        # Считаем базовые метрики текста
        char_count_with_spaces = len(content)
        char_count_no_spaces = len(content.replace(" ", "").replace("\n", "").replace("\r", ""))
        words = content.split()
        word_count = len(words)

        # Считаем количество строк (минимум 1.txt, если файл не пустой)
        line_count = content.count("\n") + (1 if content and not content.endswith("\n") else 0)

        # Вычисляем примерный вес файла в килобайтах
        file_size_kb = os.path.getsize(file_path) / 1024

        # Передаем собранные данные во Вторую Часть для красивого вывода на экран
        _print_wordcount_report(file_path, char_count_with_spaces, char_count_no_spaces, word_count, line_count,
                                file_size_kb)

    except Exception as e:
        print(f"\n {R}●{E} {B}Критический сбой чтения файла:{E} {e}\n")


def _print_wordcount_report(file_path, chars_all, chars_pure, words, lines, size_kb):
    """Выводит развернутую цветную статистику текстового файла в консоль Беты"""
    file_name = os.path.basename(file_path)

    print(f"\n {P}{B}=== АНАЛИЗАТОР ТЕКСТА ULTIM BETA ==={E}")
    print(f" {C}●{E} {W}Целевой файл:{E}     {L}{file_name}{E}")
    print(f" {C}●{E} {W}Всего символов:{E}    {B}{chars_all}{E} {GR}(с пробелами){E}")
    print(f" {C}●{E} {W}Чистых символов:{E}   {G}{chars_pure}{E} {GR}(без пробелов/переносов){E}")
    print(f" {C}●{E} {W}Количество слов:{E}   {Y}{words}{E}")
    print(f" {C}●{E} {W}Всего строк:{E}       {C}{lines}{E}")
    print(f" {C}●{E} {W}Вес на диске:{E}      {B}{size_kb:.2f} KB{E}\n")


if __name__ == "__main__":
    # Точка входа для автономного тестирования скрипта
    run(sys.argv[1:])
