import unittest

from lib.assembler import Assembler


class ParseStartLabelTests(unittest.TestCase):
    def test_start_label_uses_filtered_instruction_index(self):
        assembler = Assembler()
        instructions = assembler.parse([
            "; leading comment\n",
            "\n",
            "MOV R1 R2\n",
            "\n",
            "; comment before entry point\n",
            "  _start:\n",
            "PRINT R1\n",
        ])

        self.assertEqual(assembler.pc, 1)
        self.assertEqual(instructions[assembler.pc], ["_start:"])
        self.assertEqual(instructions[assembler.pc + 1], ["PRINT", "R1"])

    def test_start_label_detection_does_not_match_other_tokens(self):
        assembler = Assembler()
        assembler.parse([
            "PRINT R1 ; _start: appears in a comment\n",
        ])

        self.assertEqual(assembler.pc, -1)


if __name__ == "__main__":
    unittest.main()
