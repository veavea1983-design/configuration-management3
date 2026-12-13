"""Консольное приложение ассемблера УВМ."""
import argparse
import sys
from pathlib import Path

from assembler import format_instruction, parse_program
from encoding import (
    encode_instruction,
    encode_program,
    format_bytes,
)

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
        help='Путь к бинарному файлу'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='Показать поля команд и машинные байты'
    )
    return parser.parse_args(argv)

def show_test_output(program):
    """Показать разбор и байты каждой команды. 1-2"""
    print('Промежуточное представление:')

    for instruction in program:
        print(format_instruction(instruction))

    print('Машинный код:')

    for instruction in program:
        data = encode_instruction(instruction)
        print(format_bytes(data))

def main(argv=None):
    """Ассемблировать программу и сохранить файл. 1-2"""
    args = parse_arguments(argv)

    try:
        text = Path(args.source).read_text(encoding='utf-8')
        program = parse_program(text)
        binary = encode_program(program)

        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(binary)

    except (OSError, ValueError, OverflowError) as error:
        print(f'Ошибка: {error}', file=sys.stderr)
        return 1

    print(f'Разобрано команд: {len(program)}')
    print(f'Размер бинарного файла: {len(binary)} байт')

    if args.test:
        show_test_output(program)

    print(f'Файл сохранён: {output}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
