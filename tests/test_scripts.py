import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_script(day, part):
    path = ROOT / f'day_{day}' / f'part_{part}' / 'script.py'
    spec = importlib.util.spec_from_file_location(f'day_{day}_part_{part}', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.part_1 = load_script(1, 1)
        cls.part_2 = load_script(1, 2)

    def test_total_distance(self):
        lines = ['3   4\n', '4   3\n', '2   5\n', '1   3\n', '3   9\n', '3   3\n']
        self.assertEqual(self.part_1.calculate_total_distance(lines), 11)

    def test_empty_locations_have_zero_distance(self):
        self.assertEqual(self.part_1.calculate_total_distance([]), 0)

    def test_total_similarity(self):
        lines = ['3   4\n', '4   3\n', '2   5\n', '1   3\n', '3   9\n', '3   3\n']
        self.assertEqual(self.part_2.calculate_total_similarity(lines), 31)


class Day2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.part_1 = load_script(2, 1)
        cls.part_2 = load_script(2, 2)

    def test_safe_report_increasing(self):
        self.assertTrue(self.part_1.are_reports_safe([1, 3, 4, 6]))

    def test_safe_report_decreasing(self):
        self.assertTrue(self.part_1.are_reports_safe([7, 6, 4, 2, 1]))

    def test_unsafe_report_for_repeated_or_large_diff(self):
        self.assertFalse(self.part_1.are_reports_safe([1, 1, 2]))
        self.assertFalse(self.part_1.are_reports_safe([1, 5, 6]))

    def test_count_safe_reports(self):
        lines = ['1 2 3 4\n', '1 3 2\n', '7 6 4 2 1\n']
        self.assertEqual(self.part_1.count_safe_reports(lines), 2)

    def test_dampener_allows_one_bad_level(self):
        lines = ['1 3 2\n', '1 2 3 4 5\n', '8 6 4 4 1\n']
        self.assertEqual(self.part_2.count_safer_reports(lines), 3)


class Day3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.part_1 = load_script(3, 1)
        cls.part_2 = load_script(3, 2)

    def test_calculate_mul_total(self):
        memory = 'xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(11,8)-mul(8,5)'
        self.assertEqual(self.part_1.calculate_mul_total(memory), 161)

    def test_calculate_enabled_mul_total(self):
        memory = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64)(mul(11,8)undo()?mul(8,5)"
        self.assertEqual(self.part_2.calculate_enabled_mul_total(memory), 48)

    def test_enabled_state_across_memory(self):
        memory = "mul(1,2)don't()mul(3,4)do()mul(5,6)"
        self.assertEqual(self.part_2.calculate_enabled_mul_total(memory), 32)


if __name__ == '__main__':
    unittest.main()
