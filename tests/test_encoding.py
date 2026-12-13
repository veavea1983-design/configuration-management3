"""Тесты машинного кодирования команд УВМ."""
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / 'src')
)

from assembler import parse_program
from encoding import encode_instruction, encode_program

class EncodingTests(unittest.TestCase):
    """Проверить машинный код команд. 2"""

    def check_instruction(self, source, expected):
        """Сравнить байты с эталоном. 2"""
        instruction = parse_program(source)[0]
        self.assertEqual(
            encode_instruction(instruction),
            bytes(expected)
        )

    def test_load_constant(self):
        """Проверить загрузку константы. 2"""
        self.check_instruction(
            'mem[340] = 201',
            [0x4F, 0x06, 0xAA, 0x00, 0x00]
        )

    def test_read_memory(self):
        """Проверить чтение из памяти. 2"""
        self.check_instruction(
            'mem[27] = mem[mem[707]]',
            [0xDD, 0x00, 0x00, 0x0C, 0x0B, 0x00, 0x00]
        )

    def test_write_memory(self):
        """Проверить запись в память. 2"""
        self.check_instruction(
            'mem[mem[411]] = mem[60]',
            [0xDC, 0x0C, 0x00, 0xF0, 0x00, 0x00, 0x00]
        )

    def test_negation(self):
        """Проверить унарный минус. 2"""
        self.check_instruction(
            'mem[182] = -mem[130]',
            [0xB2, 0x05, 0x00, 0x08, 0x02, 0x00, 0x00]
        )

    def test_full_program(self):
        """Проверить размер всей программы. 2"""
        source = (
            'mem[340] = 201\n'
            'mem[27] = mem[mem[707]]\n'
            'mem[mem[411]] = mem[60]\n'
            'mem[182] = -mem[130]'
        )
        program = parse_program(source)
        binary = encode_program(program)

        self.assertEqual(len(program), 4)
        self.assertEqual(len(binary), 26)

    def test_invalid_opcode(self):
        """Проверить неизвестный код операции. 2"""
        instruction = {
            'command': 'UNKNOWN',
            'A': 0,
            'B': 1,
            'C': 2
        }
        with self.assertRaises(ValueError):
            encode_instruction(instruction)

if __name__ == '__main__':
    unittest.main()
