import unittest

from lib.assembler import Assembler


class ParserTests(unittest.TestCase):
    def test_print_keeps_commas_and_spaces_inside_quotes(self):
        assembler = Assembler()
        parsed = assembler.parse(['PRINT "Hello, World!!"'])
        self.assertEqual(parsed, [['PRINT', '"Hello, World!!"']])

    def test_quoted_string_can_contain_multiple_commas(self):
        assembler = Assembler()
        parsed = assembler.parse(['PRINT "a,b,c"'])
        self.assertEqual(parsed, [['PRINT', '"a,b,c"']])

    def test_unquoted_arguments_still_split_on_commas_and_whitespace(self):
        assembler = Assembler()
        parsed = assembler.parse(['ADD R1, R2'])
        self.assertEqual(parsed, [['ADD', 'R1', 'R2']])


if __name__ == "__main__":
    unittest.main()
