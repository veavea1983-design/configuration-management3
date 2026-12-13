"""Преобразование команд УВМ в машинный код."""

COMMAND_FORMATS = {
    'LOAD_CONST': (7, 12, 5),
    'READ_MEM': (5, 23, 7),
    'WRITE_MEM': (4, 23, 7),
    'NEG': (2, 23, 7),
}

def encode_instruction(instruction):
    """Преобразовать одну команду в байты. 2"""
    name = instruction['command']

    if name not in COMMAND_FORMATS:
        raise ValueError(f'Неизвестная команда: {name}')

    opcode, width_b, size = COMMAND_FORMATS[name]
    field_a = instruction['A']
    field_b = instruction['B']
    field_c = instruction['C']

    if field_a != opcode:
        raise ValueError('Неверный код операции')

    if not 0 <= field_b < (1 << width_b):
        raise ValueError('Недопустимое значение поля B')

    if not 0 <= field_c < (1 << 23):
        raise ValueError('Недопустимое значение поля C')

    value = (
        field_a
        | (field_b << 3)
        | (field_c << (3 + width_b))
    )

    return value.to_bytes(size, byteorder='little')

def encode_program(program):
    """Преобразовать программу в бинарные данные. 2"""
    return b''.join(
        encode_instruction(instruction)
        for instruction in program
    )

def format_bytes(data):
    """Подготовить байты для вывода в консоль. 2"""
    return ' '.join(f'0x{byte:02X}' for byte in data)
