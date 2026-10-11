"""Проверяет наличие всех 40 библиотек из режима Разработчика"""

def run(args=None):
    import __main__
    __main__.check_libraries()
