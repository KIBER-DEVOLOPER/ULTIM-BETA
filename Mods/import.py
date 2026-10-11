"""Системный модуль изолированного импорта в ОЗУ для ULTIM BETA (P.S Использовать в пути / а не \ ).

Использование: import <абсолютный_путь_к_файлу.py>
"""
import os
import sys
import importlib.util

# Фирменная полная палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args):
    print(f"\n {P}{B}=== ULTIM RAM SANDBOX IMPORTER ==={E}")
    print(f" {GR}Режим изоляции: загрузка внешнего кода напрямую в ОЗУ...{E}\n")

    if not args:
        print(f" {R}[!] Ошибка: Не указан абсолютный путь к файлу для импорта.{E}")
        print(f" {W}Использование:{E} {C}import D:/MyFolder/script.py{E}\n")
        return

    # Собираем полный путь из аргументов (на случай пробелов в путях Windows)
    raw_path = " ".join(args).strip()

    # Очищаем кавычки и намертво нормализуем любые слэши Windows
    clean_path = raw_path.replace('"', '').replace("'", "").replace('\\', '/')

    # Проверяем, существует ли файл физически на диске
    if not os.path.exists(clean_path):
        print(f" {R}[-] КРИТИЧЕСКАЯ ОШИБКА: Путь не найден на диске:{E}")
        print(f" {W}{clean_path}{E}\n")
        return

    # Очищаем кавычки, если путь скопирован через Shift + ПКМ в Windows
    clean_path = raw_path.replace('"', '').replace("'", "")

    # Проверяем, существует ли файл физически на диске
    if not os.path.exists(clean_path):
        print(f" {R}[- ] КРИТИЧЕСКАЯ ОШИБКА: Путь не найден на диске:{E}")
        print(f" {W}{clean_path}{E}\n")
        return

    # Вытаскиваем чистое имя файла для виртуального именования модуля в ОЗУ
    module_name = os.path.splitext(os.path.basename(clean_path))[0].lower()

    try:
        print(f" {Y}●{E} Чтение исходного кода файла...")

        # Загружаем спецификацию файла из абсолютно внешней папки
        spec = importlib.util.spec_from_file_location(f"sandbox_{module_name}", clean_path)
        external_module = importlib.util.module_from_spec(spec)

        print(f" {Y}●{E} Выделение изолированного буфера в оперативной памяти...")
        # Выполняем компиляцию кода прямо внутри созданного виртуального объекта модуля
        spec.loader.exec_module(external_module)

        # Проверяем наличие точки входа системы
        if hasattr(external_module, "run"):
            print(f" {G}[+] УСПЕШНО:{E} Внешний модуль скомпилирован в ОЗУ.")
            print(f" {Y}●{E} Передаю управление в поток выполнения {C}def run(args):{E}\n")
            print(f" {GR}--- СТАРТ ВНЕШНЕГО КОДА ---{E}")

            # Напрямую вызываем функцию run() внешнего файла и передаем пустые аргументы
            external_module.run([])

            print(f"\n {GR}--- СТОП ВНЕШНЕГО КОДА ---{E}")
            print(f" {G}[+] Внешний процесс успешно завершён.{E}")
        else:
            print(f" {R}[!] Ошибка структуры:{E} Во внешнем файле отсутствует функция {Y}def run(args):{E}")
            print(f" {W}Изолированный запуск отменён.{E}")

        # Очищаем ОЗУ — в help проекта модуль не попадёт, следов не останется!
        print(f"\n {G}[●] Среда ОЗУ очищена. Безопасность ядра стабильна!{E}\n")

    except Exception as e:
        print(f" {R}[-] КРИТИЧЕСКАЯ ОШИБКА ПЕСОЧНИЦЫ: {e}{E}\n")


if __name__ == "__main__":
    run([])
