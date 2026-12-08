import argparse
import sys

from src.lab09.group import (
    add_student, list_students, find_students, 
    remove_student, update_student
)
from src.lab08.models import make_student, format_student


def main():
    parser = argparse.ArgumentParser(description="База данных студентов (CSV).")
    parser.add_argument(
        "--db", type=str, default="data/lab09/students.csv",
        help="Путь к файлу базы данных"
    )

    subparsers = parser.add_subparsers(dest="command", required=True, help="Команды")

    # ADD
    p_add = subparsers.add_parser("add", help="Добавить студента")
    p_add.add_argument("--fio", required=True)
    p_add.add_argument("--birthdate", required=True)
    p_add.add_argument("--group", required=True)
    p_add.add_argument("--gpa", required=True, type=float)

    # LIST
    p_list = subparsers.add_parser("list", help="Показать всех студентов")
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None)

    # FIND
    p_find = subparsers.add_parser("find", help="Найти студента по ФИО")
    p_find.add_argument("--q", required=True)

    # REMOVE
    p_remove = subparsers.add_parser("remove", help="Удалить студента")
    p_remove.add_argument("--fio", required=True)

    # UPDATE
    p_update = subparsers.add_parser("update", help="Обновить данные студента")
    p_update.add_argument("--fio", required=True)
    p_update.add_argument("--gpa", type=float, default=None)
    p_update.add_argument("--group", type=str, default=None)
    p_update.add_argument("--birthdate", type=str, default=None)

    args = parser.parse_args()

    try:
        if args.command == "add":
            # make_student создает словарь и валидирует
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


if __name__ == "__main__":
    main()