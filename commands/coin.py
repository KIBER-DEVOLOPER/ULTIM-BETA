"""Подбрасывание монетки. Использование: coin"""
import random
import time

C, G, Y, E, B, P, W = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[94m', '\033[37m')


def run(args):
    print(f" {Y}●{E} Подбрасываю монетку... ")
    animation = ["|", "/", "-", "\\"]
    for i in range(12):
        print(f"   {P}[{animation[i % 4]}]{E} {W}Монетка крутится...{E}", end="\r")
        time.sleep(0.1)

    result = random.choice(["ОРЁЛ", "РЕШКА"])
    color = G if result == "ОРЁЛ" else C

    print(f"   {G}●{E} {B}Результат:{E} {color}{B}{result}{E}      \n")
