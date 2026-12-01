import json

# --- Заглушки для функций, которые должны быть в вашем проекте ---
# (Предполагается, что они импортируются из другого модуля, например models.py)

def student_to_dict(student):
    """Преобразует объект студента в словарь."""
    # В реальном коде здесь может быть: return student.__dict__
    return student 

def student_from_dict(data):
    """
    Валидирует словарь и возвращает объект студента (или провалидированный dict).
    Здесь должна быть ваша логика проверки полей.
    """
    # Пример простейшей валидации:
    if not isinstance(data, dict):
        raise ValueError("Запись не является словарем")
    if "fio" not in data:
        raise ValueError("Отсутствует обязательное поле 'name'")
    # return Student(**data) # Если используете классы
    return data
# ----------------------------------------------------------------

def students_to_json(students, path):
    """
    Сохраняет список записей в JSON: массив объектов.
    Использует ensure_ascii=False и indent=2.
    """
    # Преобразуем объекты студентов в словари
    data = [student_to_dict(s) for s in students]
    
    # Открываем файл и сохраняем данные
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path, policy="strict") -> list[dict]:
    """
    Читает JSON-массив.
    Каждую запись прогоняет через student_from_dict.
    
    :param policy: 'strict' или 'skip'. 
                   'strict' - при первой ошибке вызывает ValueError.
                   'skip' - пропускает битые записи и выводит отчет в консоль.
    """
    with open(path, 'r', encoding='utf-8') as file:
        data = json.load(file)
        
    valid_students = []
    skipped_count = 0
    skip_reasons = []

    for index, record in enumerate(data):
        try:
            # Прогоняем через валидацию
            student = student_from_dict(record)
            valid_students.append(student)
        except Exception as e:
            # Обработка ошибок в зависимости от выбранной политики
            if policy == "strict":
                # Прерываем выполнение при первой же ошибке
                raise ValueError(f"Ошибка в записи №{index + 1}: {e}")
                
            elif policy == "skip":
                # Пропускаем запись и собираем статистику
                skipped_count += 1
                skip_reasons.append(f"Запись №{index + 1}: {e}")
            else:
                raise ValueError(f"Неизвестная политика: {policy}")

    # Вывод информации о пропущенных записях в консоль (если политика skip)
    if policy == "skip" and skipped_count > 0:
        print(f"Внимание: пропущено {skipped_count} битых записей.")
        for reason in skip_reasons:
            print(f"  - {reason}")

    return valid_students



if __name__ == "__main__":
    from lab08.models import format_student
    from pathlib import Path
    
    # Находим корень проекта автоматически
    base_dir = Path(__file__).resolve().parent.parent.parent
    input_path = base_dir / "data" / "lab08" / "students_input.json"
    output_path = base_dir / "data" / "lab08" / "students_output.json"
    bad_path = base_dir / "data" / "lab08" / "students_bad.json"

    print("=== 1. Чтение JSON ===")
    students = students_from_json(input_path)
    for s in students:
        print(format_student(s))

    print("\n=== 2. Запись JSON ===")
    students_to_json(students, output_path)
    print(f"Записано в {output_path}")

    print("\n=== 3. Битые записи (skip) ===")
    good = students_from_json(bad_path, policy="skip")
    print(f"Осталось записей: {len(good)}")