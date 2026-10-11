"""Генератор QR-кода в консоли. Использование: qr https://google.com"""
import qrcode
import sys

C, G, Y, E, B, R = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m')


def run(args):
    if not args:
        print(f" {R}●{E} Ошибка: введите текст или ссылку для QR-кода.")
        return

    text = " ".join(args)
    print(f" {Y}●{E} Генерация QR-кода для: {C}{text}{E}...\n")

    try:
        qr = qrcode.QRCode(version=1, box_size=1, border=1)
        qr.add_data(text)
        qr.make(fit=True)

        # Выводим QR-код прямо символами в консоль
        # Используем инверсию цветов, чтобы код считывался на темном фоне
        qr.print_ascii(invert=True)
        print(f"\n {G}● Готово! Можешь сканировать телефоном.{E}\n")
    except Exception as e:
        print(f" {R}● Не удалось создать QR-код: {e}{E}")
