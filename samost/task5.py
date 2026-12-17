def create_report(logs):
    """Пишет строки уровня ERROR в файл errors.txt."""
    pat = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) ERROR (.+)'
    errors = re.findall(pat, logs)
    with open("errors.txt", "w", encoding="utf-8") as file:
        for time, message in errors:
            file.write(f"{time} ERROR {message}\n")
    return errors


import re

logs = """2026-10-30 10:15:01 INFO Запуск системы
2026-10-30 10:16:45 ERROR Не удалось подключиться к базе данных
2026-10-30 10:17:12 WARNING Высокая нагрузка на процессор
2026-10-30 10:18:03 ERROR Файл конфигурации не найден"""

errors = create_report(logs)
print(f"Найдено ошибок: {len(errors)}")
print("Записаны в errors.txt")
