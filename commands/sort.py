"""Сортировка файлов в папке "Загрузки" по категориям."""
import os
import shutil
import time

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
    # Путь к системной папке Загрузки пользователя
    target_dir = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.exists(target_dir):
        print(f" {R}●{E} {Y}Папка 'downloads' не найдена!{E}")
        return

    # Карта расширений
    extensions = {
        'Фото': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Видео': ['.mp4', '.avi', '.mkv', '.mov'],
        'Музыка': ['.mp3', '.wav', '.flac', '.ogg'],
        'Текстовики': ['.pdf', '.txt', '.docx', '.xlsx', '.pptx'],
        'Архивы': ['.zip', '.rar', '.7z', '.tar'],
        '.jar': ['.jar'],
        'Установщики': ['.exe', '.msi'],
        'Иконки': ['.ico'],
        'Торенты': ['.torrent'],
        'Скрипты и код': ['.py', '.js', '.html', '.css', '.json', '.xml', '.sh', '.bat'],
        'Шрифты': ['.ttf', '.otf', '.woff', '.woff2'],
        '3D-модели и чертежи': ['.obj', '.fbx', '.stl', '.dwg', '.dxf'],
        'Базы данных': ['.sql', '.sqlite', '.db'],
        'Дизайн или вектор': ['.cdr', '.eps', '.fig'],
    }

    print(f"\n {C}●{E} {W}Начинаю сортировку в {B}downloads{E}...")
    count = 0

    for file in os.listdir(target_dir):
        file_path = os.path.join(target_dir, file)

        # Проверяем, что это файл, а не только что созданная папка категории
        if os.path.isfile(file_path):
            name, ext = os.path.splitext(file)
            ext = ext.lower()

            for category, exts in extensions.items():
                if ext in exts:
                    dest_dir = os.path.join(target_dir, category)
                    if not os.path.exists(dest_dir):
                        os.makedirs(dest_dir)

                    # Формируем базовый целевой путь
                    dest_file_path = os.path.join(dest_dir, file)

                    # РЕШЕНИЕ КОНФЛИКТА: Если файл уже есть, добавляем к имени число (индекс)
                    counter = 1
                    while os.path.exists(dest_file_path):
                        new_name = f"{name}_{counter}{ext}"
                        dest_file_path = os.path.join(dest_dir, new_name)
                        counter += 1

                    try:
                        shutil.move(file_path, dest_file_path)
                        # Выводим в консоль актуальное имя (оно могло измениться из-за дубликата)
                        final_name = os.path.basename(dest_file_path)
                        print(f"   {G}●{E} {Y}{final_name:<20}{E} » {G}{category}{E}")
                        count += 1
                    except Exception as e:
                        print(f"   {R}![Ошибка]{E} Не удалось переместить {file}: {e}")

                    break

    print(f"\n {G}●{E} {B}Готово!{E} {W}Рассортировано файлов:{E} {C}{count}{E}\n")
    time.sleep(3)


if __name__ == '__main__':
    import sys
    run(sys.argv[1:])
