"""Уведомление Windows. Использование: notify Привет!"""
import subprocess
import sys

C, G, Y, E, B, R = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m')


def run(args):
    if not args:
        print(f" {R}●{E} Ошибка: введите текст уведомления.")
        return

    text = " ".join(args)
    print(f" {Y}●{E} Отправка уведомления на рабочий стол...")

    # Вызываем PowerShell для отправки чистого нативного уведомления Windows
    powershell_cmd = f'[void] [System.Reflection.Assembly]::LoadWithPartialName("System.Windows.Forms"); $objNotifyIcon = New-Object System.Windows.Forms.NotifyIcon; $objNotifyIcon.Icon = [System.Drawing.SystemIcons]::Information; $objNotifyIcon.BalloonTipIcon = "Info"; $objNotifyIcon.BalloonTipTitle = "ULTIM BETA"; $objNotifyIcon.BalloonTipText = "{text}"; $objNotifyIcon.Visible = $True; $objNotifyIcon.ShowBalloonTip(10000)'

    try:
        subprocess.Popen(["powershell", "-Command", powershell_cmd], stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
        print(f" {G}● Уведомление успешно отправлено!{E}\n")
    except Exception as e:
        print(f" {R}● Ошибка отправки: {e}{E}")
