"""Консольное приложение ассемблера УВМ."""
import argparse
import sys
from pathlib import Path

from assembler import format_instruction, parse_program

def parse_arguments(argv=None):
    """Получить аргументы командной строки. 1"""
    parser = argparse.ArgumentParser(
        description='Ассемблер учебной виртуальной машины'
    )
    parser.add_argument(
        'source',
        help='Путь к исходной программе'
    )
    parser.add_argument(
        'output',
        help='Путь к выходному бинарному файлу'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='Показать поля команд'
    )
    return parser.parse_args(argv)


def main(argv=None):
    """Разобрать программу и вывести её команды. 1"""
    args = parse_arguments(argv)

    try:
        text = Path(args.source).read_text(encoding='utf-8')
        program = parse_program(text)

    except (OSError, ValueError) as error:
        print(f'Ошибка: {error}', file=sys.stderr)
        return 1

    print(f'Разобрано команд: {len(program)}')

    if args.test:
        print('Промежуточное представление:')

        for instruction in program:
            print(format_instruction(instruction))

    print('Этап 1: разбор программы завершён')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
