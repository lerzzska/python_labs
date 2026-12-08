# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI
---
### A. Реализовать функции хранилища и CRUD (group.py)
Модуль работает с CSV-файлом как с простейшей базой данных. Все изменяющие операции работают по единой схеме: **Загрузить в память → Изменить → Сохранить обратно в файл**.
### Импортируем из 8-й лабы
- from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS

`**HEADER - это кортеж с названиями колонок. Мы используем его как при чтении, так и при записи, чтобы гарантировать, что структура файла не нарушится.**`
---
## Служебные функции
### `ensure_storage`
```python
def ensure_storage(path: str | Path) -> None:
    '''Создаем CSV с заголовком, если файла нет'''
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('w', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=HEADER)
            writer.writeheader()
```
- Проверяет, существует ли файл по указанному пути.
- Если файла нет — создает все недостающие директории (parents=True) и записывает в файл только одну строку — заголовок (fio,birthdate,group,gpa).
---
### `load_students`
``` python
def load_students(path: str | Path) -> list[dict]:
    '''Читаем и проверяем всех студентов из файла'''
    ensure_storage(path)
    students = []
    with Path(path).open('r', encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(HEADER):
            raise ValueError('CSV: нужен заголовок fio, birthdate, group, gpa')
        for number, item in enumerate(reader, start=1):
            try:
                student = student_from_dict(item)
            except ValueError as error:
                raise ValueError(f'Запись {number}: {error}') from error
            students.append(student)
    return students
```
- Читает файл с помощью csv.DictReader, превращая каждую строку в словарь.
- Строгая проверка заголовка: если кто-то переименовал колонки в CSV, функция выбросит ValueError.
- Валидация строк: каждая строка прогоняется через student_from_dict из ЛР8. Если строка битая (например, неверная дата), программа выбросит ValueError с указанием номера строки, где произошла ошибка.
---
### `save_students`
```python
def save_students(path: str | Path, students: list[dict]) -> None:
    '''Перезаписываем CSV с проверенными записями'''
    for student in students:
        validate_student(student)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)
```
- Сначала проверяет каждую запись через validate_student, чтобы в файл случайно не попало что-то плохое.
- Открывает файл в режиме 'w' (полная перезапись).
- Записывает заголовок и все строки заново с помощью writerows.
---
## CRUD-операции
### `add_student (Create)`
```python
def add_student(path: str | Path, student: dict) -> None:
    '''Добавляем студента без дубликатов по ФИО'''
    validate_student(student)
    students = load_students(path)
    for existing in students:
        if existing['fio'] == student['fio']:
            raise ValueError('Студент с таким ФИО уже существует')
    students.append(student)
    save_students(path, students)
```
- Проверяет корректность новой записи.
- Загружает текущую базу.
- Проверка на дубликаты: перебирает всех существующих студентов. Если ФИО совпадает, выбрасывает ValueError.
- Если всё хорошо — добавляет в конец списка и перезаписывает файл.
---
### `list_students (Read)`
```python
def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    '''Вернуть список студентов с необязательной сортировкой'''
    if sort_by not in (None, 'fio', 'gpa'):
        raise ValueError('sort_by: допустимы fio, gpa, None')
    students = load_students(path)
    if sort_by is not None:
        # По GPA сортируем по убыванию (от лучших к худшим)
        reverse_flag = True if sort_by == 'gpa' else False
        students = sorted(students, key=lambda student: student[sort_by], reverse=reverse_flag)
    return students
```
- Загружает список.
- Проверяет, что переданное поле для сортировки допустимо (fio или gpa).
- Если нужно, сортирует через sorted(). Для gpa включен флаг reverse=True, чтобы отличники были вверху списка.
---
### `find_students (Read)`
```python
def find_students(path: str | Path, substr: str) -> list[dict]:
    '''Найти по подстроке ФИО без учета регистра'''
    students = load_students(path)
    nizh = substr.casefold()
    return [student for student in students if nizh in student['fio'].casefold()]
```
- Переводит искомую строку и ФИО студентов в нижний регистр (casefold() — более безопасный аналог lower()).
- Возвращает список только тех записей, где искомая подстрока встречается в ФИО.
---
### `remove_student (Delete)`
```python 
def remove_student(path: str | Path, fio: str) -> int:
    '''Удалить все записи с указанным ФИО, вернуть количество удалений'''
    students = load_students(path)
    remaining = [student for student in students if student['fio'] != fio]
    removed = len(students) - len(remaining)
    if removed:
        save_students(path, remaining)
    return removed
```
- Создает новый список remaining, куда попадают все, кроме тех, чье ФИО совпадает с удаляемым.
- Считает разницу (сколько было удалено).
- Если что-то удалили — перезаписывает файл. Возвращает число удаленных записей.
---
### `update_student (Update)`
```python
def update_student(path: str | Path, fio: str, **fields) -> bool:
    '''Обновить первую запись с указанным ФИО'''
    for field in fields:
        if field not in HEADER:
            raise KeyError(field)
    students = load_students(path)
    for i, student in enumerate(students):
        if student['fio'] == fio:
            updated = dict(student)
            updated.update(fields)
            validate_student(updated)
            students[i] = updated
            save_students(path, students)
            return True
    return False
```
- Сначала проверяет, не передали ли мы случайно неизвестное поле (например, email). Если да — выбрасывает KeyError.
- Ищет первую запись с указанным ФИО.
- Сливает старые данные с новыми (updated.update(fields)) и валидирует результат (чтобы не сохранить, например, gpa=10).
- Возвращает True, если обновление прошло успешно, и False, если студент с таким ФИО не найден.
---
## B. Реализовать CLI (cli_students.py)
Утилита позволяет управлять базой данных студентов прямо из терминала. Она использует модуль `argparse` для разбора команд и вызывает функции из `group.py`.

**Импорты**

```python
import argparse
import sys

from lab09.group import (
    add_student, list_students, find_students, 
    remove_student, update_student
)
from lab08.models import make_student, format_student
```
- argparse — для создания интерфейса командной строки.

- sys — чтобы корректно завершать программу с кодом ошибки (sys.exit(1)) и писать в поток ошибок (sys.stderr).

- Импортируем CRUD-функции из group.py и функции форматирования из ЛР8.
---
### `Настройка главного парсера и общего аргумента --db`
```python 
def main():
    parser = argparse.ArgumentParser(description="База данных студентов (CSV).")
    parser.add_argument(
        "--db", type=str, default="data/lab09/students.csv",
        help="Путь к файлу базы данных"
    )

    subparsers = parser.add_subparsers(dest="command", required=True, help="Команды")
```
- Создаем главный парсер.
- Добавляем глобальный параметр --db. По умолчанию он указывает на data/lab09/students.csv.
- Создаем subparsers — это механизм, который позволяет делать подкоманды (как git commit или pip install).
---
### `Подкоманда add (Создание)`
```python 
    # ADD
    p_add = subparsers.add_parser("add", help="Добавить студента")
    p_add.add_argument("--fio", required=True)
    p_add.add_argument("--birthdate", required=True)
    p_add.add_argument("--group", required=True)
    p_add.add_argument("--gpa", required=True, type=float)
```
- Добавляет команду add.
- Все четыре флага обязательны (required=True).
- --gpa имеет type=float, чтобы argparse сам привел строку из консоли к числу с плавающей точкой.
---
### `Подкоманда list (Чтение)`
```python
    # LIST
    p_list = subparsers.add_parser("list", help="Показать всех студентов")
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None)
```
- Добавляет команду list.
- Флаг --sort ограничен списком choices. Если пользователь введет --sort email, программа выдаст ошибку.
---
### `Подкоманда find (Поиск)`
```python 
    # FIND
    p_find = subparsers.add_parser("find", help="Найти студента по ФИО")
    p_find.add_argument("--q", required=True)
```
- Добавляет команду find с обязательным аргументом --q (подстрока для поиска).
---
### `Подкоманда remove (Удаление)`
```python 
    # REMOVE
    p_remove = subparsers.add_parser("remove", help="Удалить студента")
    p_remove.add_argument("--fio", required=True)
```
- Добавляет команду remove с обязательным ФИО для удаления.
---
### `Подкоманда update (Обновление)`
``` python 
    # UPDATE
    p_update = subparsers.add_parser("update", help="Обновить данные студента")
    p_update.add_argument("--fio", required=True)
    p_update.add_argument("--gpa", type=float, default=None)
    p_update.add_argument("--group", type=str, default=None)
    p_update.add_argument("--birthdate", type=str, default=None)
```
- Флаг --fio обязателен (чтобы знать, кого обновлять).
- Остальные флаги (--gpa, --group, --birthdate) по умолчанию None. Пользователь передает только то, что хочет изменить.
---
### Выполнение команд и обработка ошибок
```python 
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Студент '{args.fio}' успешно добавлен.")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("База данных пуста.")
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print(f"Студенты по запросу '{args.q}' не найдены.")
            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None: fields["gpa"] = args.gpa
            if args.group is not None: fields["group"] = args.group
            if args.birthdate is not None: fields["birthdate"] = args.birthdate

            if not fields:
                print("Ошибка: Не передано ни одного поля для обновления.", file=sys.stderr)
                sys.exit(1)

            updated = update_student(args.db, args.fio, **fields)
            if updated:
                print(f"Данные студента '{args.fio}' успешно обновлены.")
            else:
                print(f"Студент '{args.fio}' не найден.", file=sys.stderr)

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Критическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)
```
- try...except: весь блок выполнения обернут в перехват ошибок.
- except (ValueError, KeyError): ловит ошибки валидации (например, неверный gpa) или неверные ключи (если при обновлении передали плохое поле).
- file=sys.stderr: сообщения об ошибках выводятся в поток stderr, как и требуется в задании.
- sys.exit(1): завершает программу с кодом 1 (признак ошибки для операционной системы и автотестов).
- Обновление (update): мы собираем словарь fields только из тех аргументов, которые пользователь реально передал (не None).
![фото](/images/lab09/1.png)
---
## Примеры запуска
### Добавление (Create)
- python -m src.lab09.cli_students add --fio "Иванов Иван" --birthdate "2007-10-10" --group "БИВТ-26-6-1" --gpa 4.3
![фото](/images/lab09/2.png)
---
![фото](/images/lab09/3.png)
---
### Список с сортировкой (Read)
- python -m src.lab09.cli_students list --sort gpa
---
### Поиск (Read)
- python -m src.lab09.cli_students find --q "Иван"
---
### Обновление (Update)
- python -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 5.0
---
###  Удаление (Delete)
- python -m src.lab09.cli_students remove --fio "Иванов Иван"
---
### Проверка ошибки (Валидация)
- python -m src.lab09.cli_students add --fio "Петров" --birthdate "2007-10-10" --group "A" --gpa 10
![фото](/images/lab09/ошибка.png)
