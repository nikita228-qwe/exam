import subprocess
import sys
import unittest
from pathlib import Path


def check(case, args, expected):
    program = Path(__file__).with_name("main.py")
    run = subprocess.run([sys.executable, str(program), *args.split()],
                         input="", capture_output=True, text=True, timeout=5)
    case.assertEqual(run.returncode, 0, args + "\n" + run.stderr)
    lines = run.stdout.splitlines()
    case.assertEqual(len(lines), len(expected.splitlines()), args + "\n" + run.stdout)
    for row, (actual, target) in enumerate(zip(lines, expected.splitlines()), 1):
        message = f"{args}, строка {row}: {actual!r}, ожидается {target!r}"
        case.assertEqual(len(actual.split()), len(target.split()), message)
        for token, value in zip(actual.split(), target.split()):
            if value == "EMPTY":
                case.assertEqual(token, value, message)
            elif "." in value:
                case.assertAlmostEqual(float(token), float(value), delta=0.000001, msg=message)
            else:
                case.assertRegex(token, r"^[+-]?[0-9]+$", message)
                case.assertEqual(int(token), int(value), message)


class Task1(unittest.TestCase):

    def test_case_1(self):
        check(self, '--values 0 4 5 --coef 1 --c 4', '0 1 2')

    def test_case_2(self):
        check(self, '--values 1 -1 --coef 1 --c 0', '2 2')


class Task2(unittest.TestCase):

    def test_case_1(self):
        check(self, '--values 0 4 5 --coef 1 --c 4 --roots', '0 1 2\n-4 -2 -1')

    def test_case_2(self):
        check(self, '--values 1 -1 --coef 1 --c 0 --roots', '2 2\n-1 0 0 1')


if __name__ == "__main__":
    unittest.main()
