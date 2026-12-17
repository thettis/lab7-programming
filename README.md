# Лабораторная работа № 7. Строки. Обработка текстовой информации

Код к лабораторной работе по основам программирования (Python и C++).

## Задания

| Файл | Задание |
|------|---------|
| `task1.py` | Подсчёт слов в строке |
| `task2.py` | Проверка палиндрома |
| `task3.py` | Шифр Цезаря |
| `task4.py` | Валидация email, телефона, URL |
| `task5.py` | Форматирование таблицы |
| `task6_3.py`, `task6_3.cpp` | Мини-группы, вариант 3: замена подстроки без учёта регистра |
| `task6_6.py`, `task6_6.cpp` | Мини-группы, вариант 6: разбиение текста на предложения |

## Самостоятельная работа

| Файл | Задание |
|------|---------|
| `samost/task1.py` | Парсер логов: извлечение записей ERROR с временными метками (re.findall) |
| `samost/task2.py` | Анализ текста: частота слов, вывод по убыванию (словарь + sorted) |
| `samost/task3.py` | Шифр Виженера (шифрование и расшифровка) |
| `samost/task4.py` | Упрощённая проверка корректности JSON-строки |
| `samost/task5.py` | Запись найденных ошибок лога в файл errors.txt |

## Запуск

```bash
python task1.py
python task2.py
python task3.py
python task4.py
python task5.py
python task6_3.py
python task6_6.py
python samost/task1.py
python samost/task2.py
python samost/task3.py
python samost/task4.py
python samost/task5.py
```

C++ (задания мини-групп):

```bash
g++ -std=c++17 -o task6_3 task6_3.cpp
g++ -std=c++17 -o task6_6 task6_6.cpp
```
