# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация
---

## A. Модель Student (models.py)
- STUDENT_FIELDS — фиксированный перечень ключей, который гарантирует, что в словаре студента не будет лишних или недостающих полей.
### Вспомогательные функции валидации
``` python 
def _validate_fio_or_group(value, field_name):
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string")
    if not value.strip():
        raise ValueError(f"{field_name} must not be empty")


def _validate_birthdate(value):
    if not isinstance(value, str):
        raise ValueError("birthdate must be a string")
    try:
        parsed_date = date.fromisoformat(value)
    except ValueError:
        raise ValueError("birthdate must be in YYYY-MM-DD format")
    
    if parsed_date > date.today():
        raise ValueError("birthdate cannot be in the future")


def _validate_gpa(value):
    # bool является подклассом int, поэтому проверяем его отдельно
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("gpa must be an int or float")
    if not (0 <= value <= 5):
        raise ValueError("gpa must be between 0 and 5")
```

- Вынесены отдельно для переиспользования. Проверяют, что строки не пустые, дата существует и не в будущем, а средний балл находится в диапазоне от 0 до 5 (с защитой от bool).
---
### make_student
```python 
def make_student(fio, birthdate, group, gpa):
    _validate_fio_or_group(fio, "fio")
    _validate_birthdate(birthdate)
    _validate_fio_or_group(group, "group")
    _validate_gpa(gpa)

    return {
        "fio": fio,
        "birthdate": birthdate,
        "group": group,
        "gpa": float(gpa),  # int приводится к float
    }
```
- Функция-конструктор. Принимает четыре поля, прогоняет их через валидаторы и возвращает готовый словарь. При необходимости приводит gpa к типу float.
---
### validate_student
``` python 
def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("Student record must be a dict")
    
    # Проверка точного набора ключей
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError(f"Student record must contain exactly these keys: {STUDENT_FIELDS}")

    _validate_fio_or_group(rec["fio"], "fio")
    _validate_birthdate(rec["birthdate"])
    _validate_fio_or_group(rec["group"], "group")
    _validate_gpa(rec["gpa"])
```
- Проверяет готовый словарь. Строго следит за тем, чтобы набор ключей совпадал с STUDENT_FIELDS, и прогоняет каждое значение через валидаторы.
---
### student_age
```python 
def student_age(rec, today=None):
    if today is None:
        today = date.today()
    
    b = date.fromisoformat(rec["birthdate"])
    age = today.year - b.year
    
    # Если день рождения в текущем году ещё не наступил, вычитаем 1 год
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
        
    return age
```
- Вычисляет полных лет на указанную дату (по умолчанию на сегодня). Корректно учитывает, был ли уже день рождения в текущем году.
---
### format_student
```python 
def format_student(rec):
    # Форматирование ФИО в вид "Иванов И.И."
    parts = rec["fio"].split()
    if len(parts) >= 3:
        short_fio = f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
    elif len(parts) == 2:
        short_fio = f"{parts[0]} {parts[1][0]}."
    else:
        short_fio = rec["fio"]

    age = student_age(rec)

    # Склонение слова "год" в зависимости от возраста
    if age % 10 == 1 and age % 100 != 11:
        age_word = "год"
    elif 2 <= age % 10 <= 4 and not (12 <= age % 100 <= 14):
        age_word = "года"
    else:
        age_word = "лет"

    return f"{short_fio} ({rec['group']}), {age} {age_word}, GPA {rec['gpa']:.2f}"
```
- Формирует красивую строку для вывода. Сокращает ФИО до инициалов (поддерживает 2 или 3 слова) и правильно склоняет слово «год».
---
### student_to_dict и student_from_dict
``` python
def student_to_dict(rec):
    validate_student(rec)
    # Возвращаем копию словаря, чтобы не изменять оригинал
    return {key: rec[key] for key in STUDENT_FIELDS}


def student_from_dict(d):
    if not isinstance(d, dict):
        raise ValueError("Input data must be a dict")
        
    try:
        # Извлекаем ровно нужные ключи
        rec = {key: d[key] for key in STUDENT_FIELDS}
    except KeyError as e:
        raise ValueError(f"Missing required field: {e.args[0]}")
    
    # Приводим gpa к float (если это валидное число)
    if isinstance(rec["gpa"], (int, float)) and not isinstance(rec["gpa"], bool):
        rec["gpa"] = float(rec["gpa"])
        
    validate_student(rec)
    return rec
```
- student_to_dict возвращает безопасную копию записи (чтобы изменения не затронули оригинал).

- student_from_dict берет нужные ключи из сырого словаря (например, из JSON), отбрасывает лишние и безопасно приводит gpa к float.
---
![фото](/images/lab08/1.png) 
![фото](/images/lab08/2.png) 
## B. Сериализация (serialize.py)
### students_to_json
```python
import json
from pathlib import Path

def students_to_json(students: list[dict], path) -> None:
    """Сохраняет список записей в JSON."""
    data = [student_to_dict(s) for s in students]
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```
- Сохраняет список студентов в файл в формате JSON. Использует ensure_ascii=False (чтобы русские буквы читались) и indent=2 (для красивого форматирования).
---
### students_from_json
```python 
def students_from_json(path, policy: str = "strict") -> list[dict]:
    """Читает JSON-массив, обрабатывая битые записи."""
    with Path(path).open("r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, list):
        raise ValueError("JSON must be an array")

    result = []
    skipped = []

    for i, item in enumerate(raw, start=1):
        try:
            result.append(student_from_dict(item))
        except Exception as e:
            if policy == "strict":
                raise ValueError(f"Ошибка в записи #{i}: {e}")
            skipped.append((i, str(e)))

    if policy == "skip" and skipped:
        print(f"Пропущено битых записей: {len(skipped)}")
        for i, reason in skipped:
            print(f"  #{i}: {reason}")

    return result
```
- Читает JSON. Поддерживает политику strict (падает на первой ошибке) и skip (пропускает битые записи и выводит отчет в консоль).
---
### students_from_csv
```python 
import csv

def students_from_csv(path, policy: str = "strict") -> list[dict]:
    """Читает записи из CSV."""
    result = []
    skipped = []
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or set(reader.fieldnames) != set(STUDENT_FIELDS):
            raise ValueError(f"CSV должен содержать заголовки: {STUDENT_FIELDS}")

        for line_no, row in enumerate(reader, start=2):
            try:
                result.append(student_from_dict(row))
            except Exception as e:
                if policy == "strict":
                    raise ValueError(f"Строка CSV #{line_no}: {e}")
                skipped.append((line_no, str(e)))
    return result
```
- Читает CSV-файл через csv.DictReader. Обратите внимание: так как CSV возвращает все данные строками, приведение gpa к числу выполняет student_from_dict.
---
## Примеры JSON ввода и вывода 
![фото](/images/lab08/3.png) 
![фото](/images/lab08/4.png) 
![фото](/images/lab08/5.png) 


