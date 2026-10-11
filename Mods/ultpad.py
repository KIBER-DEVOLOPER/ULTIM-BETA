"""Текстовый редактор ULTIM PAD PRO v3.0. Использование: ultpad <имя_файла>"""
import os
import sys
import time
import msvcrt
import json

# Фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def highlight_line(line):
    """Мини-подсветка синтаксиса для красивого вывода кода/текста"""
    if line.strip().startswith('#') or line.strip().startswith('//'):
        return f"{GR}{line}{E}"

    words = line.split()
    new_words = []
    for word in words:
        if word.isdigit():
            new_words.append(f"{Y}{word}{E}")
        elif '"' in word or "'" in word:
            new_words.append(f"{G}{word}{E}")
        elif word in ['def', 'import', 'from', 'return', 'if', 'else', 'while', 'for', 'True', 'False']:
            new_words.append(f"{P}{word}{E}")
        else:
            new_words.append(word)
    return " ".join(new_words) if new_words else line


def run(args):
    if isinstance(args, list) and args: filename = args[0]
    elif isinstance(args, str) and args.strip(): filename = args.strip()
    else: filename = "ultim_text.txt"

    # === УМНЫЙ ФИКС ПУТЕЙ И ИЗОЛЯЦИИ КОНФИГУРАЦИЙ ===
    # Вычисляем корень проекта ULTIMBETA относительно папки commands
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Сверяем расширение и имя. Если это системный текстовик или конфигурация,
    # изолируем его внутри папки Config
    if filename.endswith(".txt") or filename in ["todo_list", "ultim_text"]:
        # Добавляем расширение, если его забыли ввести в консоли
        if not filename.endswith(".txt"):
            filename += ".txt"
        file_path = os.path.join(base_dir, "Configs", filename)
    else:
        # Для остальных файлов (например .py скриптов) оставляем корень
        file_path = os.path.join(base_dir, filename)

    lines = []
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                lines = [line.rstrip('\n') for line in f.readlines()]
        except: pass

    if not lines:
        lines = ["# Текстовый редактор ULTIM PAD v3.0.", "# Пишите текст, стрелочки Вверх/Вниз активны!"]

    current_line_idx = len(lines) - 1 if lines else 0

    # Полностью глушим курсор
    sys.stdout.write("\033[?1000l\033[?25l")
    sys.stdout.flush()
    os.system('cls')

    needs_redraw = True

    while True:
        # --- 1. СВЕРХБЫСТРЫЙ РЕНДЕР КАДРА ---
        if needs_redraw:
            output = "\033[2J\033[H\n"
            output += f"  {P}{B}┏━━━━━ [ ULTIM PAD PRO v3.0 — REBORN CONSOLE IDE ] ━━━━━┓{E}\n"
            output += f"  {W}  Файл:{E} {C}{filename:<15}{E} {GR}┃{E} {W}Команды:{E} {G}:w{E} (Сохранить)  {G}:q{E} (Выход)\n"
            output += f"  {GR}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}\n\n"

            for idx, line in enumerate(lines):
                if idx == current_line_idx:
                    marker = f"{C}►{E}"
                    formatted_line = highlight_line(line)
                    output += f"  {marker} {C}{idx+1:02d} │{E} {B}{formatted_line}{E}\n"
                else:
                    marker = " "
                    formatted_line = highlight_line(line)
                    output += f"    {idx+1:02d} │{E} {formatted_line}\n"

            output += f"\n  {B}{P}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n"
            output += f"  {Y} ИНСТРУКЦИЯ:{E} {W}Просто вводите текст. {G}Enter{E} {W}- Новая строка. {G}Backspace{E} {W}- Стереть.{E}\n"
            output += f"  {W} Для перехода используйте стрелочки клавиатуры {C}↑{E} и {C}↓{E}\n"

            sys.stdout.write(output)
            sys.stdout.flush()
            needs_redraw = False

        # --- 2. НАДЁЖНЫЙ ОПРОС КЛАВИАТУРЫ В ЮНИКОДЕ С МГНОВЕННОЙ ОЧИСТКОЙ ОШМЁТКОВ ---
        if msvcrt.kbhit():
            char_w = msvcrt.getwch()
            char_ord = ord(char_w)

            if char_w == '\x1b':
                time.sleep(0.01)
                if msvcrt.kbhit() and msvcrt.getwch() == '[':
                    if msvcrt.kbhit():
                        action = msvcrt.getwch()
                        if (action == 'A' or action == 'H') and current_line_idx > 0:
                            current_line_idx -= 1
                            needs_redraw = True
                        elif (action == 'B' or action == 'P') and current_line_idx < len(lines) - 1:
                            current_line_idx += 1
                            needs_redraw = True

                        while msvcrt.kbhit():
                            msvcrt.getwch()
                continue

            elif char_ord == 0 or char_ord == 224:
                if msvcrt.kbhit():
                    arrow = msvcrt.getwch()
                    if arrow in ['H', 'A'] and current_line_idx > 0:
                        current_line_idx -= 1
                        needs_redraw = True
                    elif arrow in ['P', 'B'] and current_line_idx < len(lines) - 1:
                        current_line_idx += 1
                        needs_redraw = True

                    while msvcrt.kbhit():
                        msvcrt.getwch()
                continue

            elif char_w in ['H', 'h', 'A', 'a']:
                if current_line_idx > 0:
                    current_line_idx -= 1
                    needs_redraw = True
                while msvcrt.kbhit():
                    msvcrt.getwch()
                continue

            elif char_w in ['P', 'p', 'B', 'b']:
                if current_line_idx < len(lines) - 1:
                    current_line_idx += 1
                    needs_redraw = True
                while msvcrt.kbhit():
                    msvcrt.getwch()
                continue

            elif char_w in ['K', 'k', 'M', 'm', 'C', 'c', 'D', 'd']:
                needs_redraw = True
                while msvcrt.kbhit():
                    msvcrt.getwch()
                continue

            elif char_ord == 13:
                cmd_text = lines[current_line_idx].strip()
                if cmd_text == ":q":
                    print("\033[?25h", end="")
                    os.system('cls')
                    print(f"\n {Y}●{E} Закрытие ULTIM PAD. Возврат в BETA...\n")
                    return
                elif cmd_text == ":w":
                    lines[current_line_idx] = ""
                    try:
                        # Если папки Config ещё нет, создаём её автоматически
                        config_dir = os.path.dirname(file_path)
                        if not os.path.exists(config_dir):
                            os.makedirs(config_dir)

                        clean_lines = [l for l in lines if l.rstrip() != ""]
                        if not clean_lines: clean_lines = [""]
                        with open(file_path, "w", encoding="utf-8") as f:
                            f.write("\n".join(clean_lines) + "\n")
                        sys.stdout.write(f"\033[s\033[H\033[2A\033[5C{G}[+] ФАЙЛ УСПЕШНО СОХРАНЕН!{E}\033[u")
                        sys.stdout.flush()
                        time.sleep(0.8)
                        lines = [l for l in lines if l.rstrip() != ""]
                        if not lines: lines = [""]
                        current_line_idx = len(lines) - 1
                    except: pass
                else:
                    lines.insert(current_line_idx + 1, "")
                    current_line_idx += 1
                needs_redraw = True

            elif char_ord == 8:
                if lines[current_line_idx]:
                    lines[current_line_idx] = lines[current_line_idx][:-1]
                elif len(lines) > 1:
                    del lines[current_line_idx]
                    current_line_idx -= 1
                needs_redraw = True

            elif char_ord >= 32:
                lines[current_line_idx] += char_w
                needs_redraw = True

        time.sleep(0.01)


if __name__ == "__main__":
    run(sys.argv[1:])
