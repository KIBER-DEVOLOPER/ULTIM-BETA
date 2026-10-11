"""Цветной менеджер задач TODO для ULTIM BETA. Исп: todo add , todo done , todo"""

import os
import sys

# Твоя фирменная полная палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

# === ДИНАМИЧЕСКИЙ РАСЧЕТ ПУТИ В ПАПКУ CONFIG ===
# 1. Находим папку, где лежит сам этот скрипт (папка commands)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# 2. Поднимаемся на уровень выше в корень проекта ULTIMBETA
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
TODO_FILE = os.path.join(PROJECT_ROOT, "Configs", "todo_list.txt")


def load_tasks():
    """Загружает задачи из файла базы данных"""
    if not os.path.exists(TODO_FILE):
        return []
    tasks = []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and " | " in line:
                status, text = line.split(" | ", 1)
                tasks.append({"status": status, "text": text})
    return tasks


def save_tasks(tasks):
    """Сохраняет текущие задачи в файл базы данных"""
    # На случай, если папка Config еще физически не создана — создаем её на лету
    config_dir = os.path.dirname(TODO_FILE)
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)

    with open(TODO_FILE, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(f"{task['status']} | {task['text']}\n")


def run(args=None):
    if args is None:
        args = []

    tasks = load_tasks()

    # Сценарий 1.txt: Добавление новой задачи
    if len(args) > 1 and args[0].lower() == "add":
        task_text = " ".join(args[1:])
        tasks.append({"status": "open", "text": task_text})
        save_tasks(tasks)
        print(f"\n {G}●{E} {W}Задача успешно добавлена в ULTIM BETA!{E}\n")
        return

    # Передаем управление во Вторую Часть для отметки выполнения и вывода списка
    _process_todo_actions(args, tasks)


def _process_todo_actions(args, tasks):
    """Обрабатывает закрытие задач и выводит цветной список TODO"""
    # Сценарий 2: Отметка задачи как выполненной
    if len(args) > 1 and args[0].lower() == "done":
        try:
            idx = int(args[1]) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]["status"] = "done"
                save_tasks(tasks)
                print(f"\n {G}✔{E} {W}Задача '{L}{tasks[idx]['text']}{W}' отмечена как выполненная!{E}\n")
            else:
                print(f"\n {R}●{E} {Y}Ошибка:{E} Задачи с номером {args[1]} не существует.\n")
        except ValueError:
            print(f"\n {R}●{E} {Y}Ошибка:{E} Укажите корректный номер задачи.\n")
        return

    # Сценарий 3: Вывод всего списка задач (команда todo без аргументов)
    print(f"\n {P}{B}=== СПИСОК ЗАДАЧ ULTIM BETA ==={E}")
    if not tasks:
        print(f" {GR}Список пуст. Добавь задачу: todo add [текст]{E}\n")
        return

    for i, task in enumerate(tasks, 1):
        if task["status"] == "done":
            # Выполненная задача: зеленая галочка и зачеркнутый/серый текст
            marker = f"{G}[ ✔  ]{E}"
            text_color = GR
        else:
            # Открытая задача: пустой маркер и яркий белый текст
            marker = f"{Y}[   ]{E}"
            text_color = W

        print(f"  {C}{i:<2}{E} {marker} {text_color}{task['text']}{E}")
    print()


if __name__ == "__main__":
    run(sys.argv[1:])
