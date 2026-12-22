import unittest

from lab import *


class LabTests(unittest.TestCase):
    def test_cases(self):
        def case(name, check):
            with self.subTest(name=name):
                self.assertTrue(check())

        def error(kind, operation):
            with self.subTest(operation=operation.__code__.co_firstlineno):
                with self.assertRaises(kind):
                    operation()

        case('perfect', lambda: reliability([(0,0),(1,1)])['ece'] == 0)
        case('boundary', lambda: [row['count'] for row in reliability([(.5,1),(1,0)], 2)['bins']] == [0,2])
        case('ece', lambda: reliability([(.25,1),(.75,0)],2)['ece'] == .75)
        case('brier', lambda: reliability([(.25,1),(.75,0)],2)['brier'] == .5625)
        error(ValueError, lambda: reliability([(float('nan'),0)]))
