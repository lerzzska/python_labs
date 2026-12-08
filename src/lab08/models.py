from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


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


def student_age(rec, today=None):
    if today is None:
        today = date.today()
    
    b = date.fromisoformat(rec["birthdate"])
    age = today.year - b.year
    
    # Если день рождения в текущем году ещё не наступил, вычитаем 1 год
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
        
    return age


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


def student_to_dict(rec):
    validate_student(rec)
    # Возвращаем копию словаря, чтобы не изменять оригинал
    return {key: rec[key] for key in STUDENT_FIELDS}


def student_from_dict(d):
    if not isinstance(d, dict):
        raise ValueError("Input data must be a dict")
        
    try:
        rec = {key: d[key] for key in STUDENT_FIELDS}
    except KeyError as e:
        raise ValueError(f"Missing required field: {e.args[0]}")
    
    # Принудительно приводим gpa к float (даже если это строка из CSV)
    if not isinstance(rec["gpa"], bool):
        try:
            rec["gpa"] = float(rec["gpa"])
        except (ValueError, TypeError):
            pass 
            
    validate_student(rec)
    return rec


if __name__ == "__main__":

    student = make_student("Иванов Иван Иванович", "2008-04-30", "БИВТ-26-6-1", 4.3)
    print("Создан студент:", student)

    print("Форматирование:", format_student(student))

    print("Возраст:", student_age(student))

    print("Попытка создать студента с GPA = 9:")
    try:
        make_student("Петров Петр", "2008-04-01", "БИВТ-26-6-1", 9.0)
    except ValueError as e:
        print(f"Перехвачена ошибка: {e}")

          
        