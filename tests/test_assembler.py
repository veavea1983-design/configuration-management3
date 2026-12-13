"""Тесты разбора команд виртуальной машины."""
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / 'src')
)

from assembler import parse_line, parse_program


class AssemblerTests(unittest.TestCase):
    """Проверить команды ассемблера. 1"""

    def test_load_constant(self):
        """Проверить загрузку константы. 1"""
        result = parse_line('mem[340] = 201')

        self.assertEqual(
            result,
            {'command': 'LOAD_CONST', 'A': 7, 'B': 201, 'C': 340}
        )

    def test_read_memory(self):
        """Проверить чтение из памяти. 1"""
        result = parse_line('mem[27] = mem[mem[707]]')

        self.assertEqual(
            result,
            {'command': 'READ_MEM', 'A': 5, 'B': 27, 'C': 707}
        )

    def test_write_memory(self):
        """Проверить запись в память. 1"""
        result = parse_line('mem[mem[411]] = mem[60]')

        self.assertEqual(
            result,
            {'command': 'WRITE_MEM', 'A': 4, 'B': 411, 'C': 60}
        )

    def test_negation(self):
        """Проверить унарный минус. 1"""
        result = parse_line('mem[182] = -mem[130]')

        self.assertEqual(
            result,
            {'command': 'NEG', 'A': 2, 'B': 182, 'C': 130}
        )

    def test_program(self):
        """Проверить разбор нескольких команд. 1"""
        text = 'mem[340] = 201\nmem[182] = -mem[130]'
        result = parse_program(text)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['A'], 7)
        self.assertEqual(result[1]['A'], 2)

    def test_comment(self):
        """Проверить пропуск комментария. 1"""
        self.assertIsNone(parse_line('# Комментарий'))

    def test_invalid_command(self):
        """Проверить неизвестную команду. 1"""
        with self.assertRaises(ValueError):
            parse_line('invalid command')

    def test_invalid_constant(self):
        """Проверить слишком большую константу. 1"""
        with self.assertRaises(ValueError):
            parse_line('mem[10] = 99999')

if __name__ == '__main__':
    unittest.main()
