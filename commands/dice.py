"""Бросок кубика. Использование: dice [граней] (например: dice, dice 20)"""
import random
import time
C, G, Y, E, B, R, W = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m', '\033[37m')


def run(args):
    clean_arg = str(args).replace("[", "").replace("]", "").replace("'", "").strip()
    faces = 6
    if clean_arg and clean_arg.isdigit():
        faces = int(clean_arg)
    if faces < 2:
        print(f" {R}●{E} Ошибка: у кубика должно быть хотя бы 2 грани.")
        return
    print(f" {Y}●{E} Бросаю кубик d{faces}... ")
    for _ in range(5):
        print(f"   🎲 {W}Кубик прыгает: {random.randint(1, faces)}{E}", end="\r")
        time.sleep(0.15)
    result = random.randint(1, faces)
    print(f"   🎲 {B}Выпало число:{E} {G}{B}{result}{E} (из {faces})      \n")
