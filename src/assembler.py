"""Разбор команд учебной виртуальной машины."""
import re


COMMANDS = (
    (
        'LOAD_CONST',
        7,
        r'mem\[(\d+)\]\s*=\s*(\d+)',
    ),
    (
        'READ_MEM',
        5,
        r'mem\[(\d+)\]\s*=\s*mem\[mem\[(\d+)\]\]',
    ),
    (
        'WRITE_MEM',
        4,
        r'mem\[mem\[(\d+)\]\]\s*=\s*mem\[(\d+)\]',
    ),
    (
        'NEG',
        2,
        r'mem\[(\d+)\]\s*=\s*-mem\[(\d+)\]',
    ),
)

def parse_line(line):
    """Разобрать одну строку программы. 1"""
    line = line.split('#', 1)[0].strip()

    if not line:
        return None

    for name, opcode, pattern in COMMANDS:
        match = re.fullmatch(pattern, line)

        if match:
            first, second = map(int, match.groups())

            if name == 'LOAD_CONST':
                fields = {'A': opcode, 'B': second, 'C': first}
            else:
                fields = {'A': opcode, 'B': first, 'C': second}

            validate_fields(fields, name)
            return {'command': name, **fields}

    raise ValueError(f'Неизвестная команда: {line}')

def validate_fields(fields, name):
    """Проверить допустимые значения полей. 1"""
    if name == 'LOAD_CONST':
        maximum_b = (1 << 12) - 1
    else:
        maximum_b = (1 << 23) - 1

    maximum_c = (1 << 23) - 1

    if not 0 <= fields['B'] <= maximum_b:
        raise ValueError('Поле B выходит за допустимые границы')

    if not 0 <= fields['C'] <= maximum_c:
        raise ValueError('Поле C выходит за допустимые границы')

def parse_program(text):
    """Преобразовать текст программы в список команд. 1"""
    program = []

    for number, line in enumerate(text.splitlines(), start=1):
        try:
            instruction = parse_line(line)
        except ValueError as error:
            raise ValueError(
                f'Строка {number}: {error}'
            ) from error

        if instruction is not None:
            program.append(instruction)

    return program

def format_instruction(instruction):
    """Подготовить поля команды для вывода. 1"""
    return (
        f"{instruction['command']}: "
        f"A={instruction['A']}, "
        f"B={instruction['B']}, "
        f"C={instruction['C']}"
    )
