"""ИИ-Автокодер для ULTIM BETA. Генерирует и сохраняет новые моды на лету. Использование: loai_code"""
import os
import sys
import json
import subprocess
import time

# Фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def extract_code_from_file(file_path):
    """Считывает лог, вырезает чистый Python-код и перезаписывает файл"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text_str = f.read().strip()

        # Ищем блок кода маркдауна ```python ... ```
        start_tags = ["```python", "```py", "```"]
        for tag in start_tags:
            start_idx = text_str.find(tag)
            if start_idx != -1:
                after_tag = text_str[start_idx + len(tag):]
                end_idx = after_tag.find("```")
                if end_idx != -1:
                    text_str = after_tag[:end_idx].strip()
                    break
                else:
                    text_str = after_tag.strip()
                    break

        # Перезаписываем файл чистым кодом
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text_str)
        return True
    except:
        return False


def run(args):
    # --- ШАГ 1: ПРОВЕРКА ЛИЦЕНЗИИ ИЗ МАГАЗИНА ---
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    save_path = os.path.join(base_dir, "Configs", "clicker_save.json")

    has_license = False
    if os.path.exists(save_path):
        try:
            with open(save_path, "r", encoding="utf-8") as f:
                save_data = json.load(f)
                if save_data.get("dev_license", False) == True:
                    has_license = True
        except:
            pass

    if not has_license:
        print(f"\n {R}[●] ДОСТУП ЗАБЛОКИРОВАН!{E}")
        print(f" {W}Для использования ИИ-Автокодера необходима{E} {Y}Лицензия Разработчика{E}.")
        print(f" {W}Приобрести её можно в магазине команд: {C}clicker shop{E}\n")
        return

    # --- ШАГ 2: ИНИЦИАЛИЗАЦИЯ И ЗАПРОС ПРОМПТА ---
    print(f"\n {P}{B}=== ULTIM AI CODER ENGINE ==={E}")
    print(f" {GR}База: Локальное ядро Gemma-3-4B-IT (Прямой вывод логов){E}\n")

    filename = input(f" {W}Введите имя нового мода (например, calc.py):{E} {C}").strip()
    if not filename:
        filename = "ai_generated_mod.py"
    if not filename.endswith(".py"):
        filename += ".py"

    prompt = input(f" {W}Что должен делать этот скрипт? (Промпт):{E} {G}").strip()
    if not prompt:
        print(f" {R}[!] Ошибка: Промпт не может быть пустым.{E}")
        return

    # === ОТНОСИТЕЛЬНЫЙ БЛОК ПУТЕЙ ОТ МИШИ С УЧЁТОМ РЕАЛЬНОГО ИМЕНИ МОДЕЛИ ===
    # Находим путь к llama-cli.exe внутри Ai_Models/Server_llama/
    cli_path = os.path.join(base_dir, "Ai_Models", "Server_llama", "llama-cli.exe")

    # Находим модель прямо в папке Ai_Models с её точным именем Q4_K_M!
    model_path = os.path.join(base_dir, "Ai_Models", "gemma-3-4b-it-Q4_K_M.gguf")

    # Путь к итоговому файлу в папке commands
    target_file = os.path.join(base_dir, "Mods", filename)

    # Проверка физического наличия файлов на диске перед запуском
    if not os.path.exists(cli_path):
        print(f" {R}[!] Ошибка: llama-cli.exe не найден по пути:{E} {cli_path}")
        return
    if not os.path.exists(model_path):
        print(f" {R}[!] Ошибка: Модель {Y}AI{R} не найдена по пути:{E} {model_path}")
        return

    # Проверка физического наличия файлов на диске перед запуском (для безопасности)
    if not os.path.exists(cli_path):
        print(f" {R}[!] Ошибка: llama-cli.exe не найден по пути:{E} {cli_path}")
        return
    if not os.path.exists(model_path):
        print(f" {R}[!] Ошибка: gemma-3-4b-it.gguf не найдена по пути:{E} {model_path}")
        return

    # Жёсткий системный промпт кодера
    system_prompt = (
        "Ты — профессиональный ИИ-автокодер операционной системы ULTIM BETA. "
        "Напиши готовый, рабочий скрипт на Python 3 по запросу пользователя. "
        "ВАЖНО: В скрипте обязательно должна быть главная функция запуска 'def run(args):'. "
        "Выводи ТОЛЬКО чистый код внутри блока кода ```python ... ```. "
        "Не пиши никаких приветствий и лишнего текста до или после кода. Только код."
    )

    # Собираем твой рабочий массив на 100% с перенаправлением вывода в лог-файл
    cmd = [
        cli_path,
        "-m", model_path,
        "-p", f"{system_prompt}\nПользователь: Создай готовый Python скрипт, который {prompt}\nАссистент:",
        "-c", "4096",
        "-n", "-1",
        "--log-file", target_file  # ИИ нативно запишет ответ прямо в создаваемый файл
    ]

    print(f"\n {Y}● Выделение памяти под модель... Пожалуйста, подождите...{E}")

    try:
        # Запуск один в один как в твоем рабочем чате loai.py!
        process = subprocess.Popen(cmd, cwd=os.path.dirname(cli_path))

        # Ждём секунду прогрева
        time.sleep(1.0)

        # Мгновенно очищаем экран до ответа модели
        os.system('cls')

        print(f"\n {P}{B}=== ULTIM AI CODER ENGINE ==={E}")
        print(f" {G}● Модель успешно запущена! Начинаю генерацию кода на экран...{E}\n")

        # Полностью отдаем управление процессу
        process.wait()

        print(f"\n\n {G}[+] Генерация завершена!{E}")
        print(f" {W} Очистка маркдауна и авто-компиляция мода...{E}")

        # Вычищаем маркдаун из созданного лог-файла
        if extract_code_from_file(target_file):
            print(f"\n {G} СУПЕР!{E} Мод успешно интегрирован в систему!")
            print(f" {W}Путь к файлу:{E} {Y}{target_file}{E}")
            print(f" {W}Команда запуска в консоли:{E} {C}{filename[:-3]}{E}\n")
        else:
            print(f" {R}[!] Ошибка постобработки файла.{E}")

    except Exception as e:
        print(f" {R}● Системный сбой ИИ-Кодера:{E} {e}")


if __name__ == "__main__":
    run([])
