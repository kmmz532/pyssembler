import unittest

from instr.call import CallInstruction
from instr.jmp import JmpInstruction
from instr.mov import MovInstruction
from instr.ret import RetInstruction
from lib.assembler import Assembler


class CallReturnTests(unittest.TestCase):
    def test_call_returns_to_instruction_after_call(self):
        assembler = Assembler()
        assembler.add_instruction("CALL", CallInstruction)
        assembler.add_instruction("JMP", JmpInstruction)
        assembler.add_instruction("MOV", MovInstruction)
        assembler.add_instruction("RET", RetInstruction)

        instructions = assembler.parse([
            "CALL subroutine",
            "MOV R1, 7",
            "JMP done",
            "subroutine:",
            "MOV R1, 3",
            "RET",
            "done:",
        ])

        assembler.execute(instructions)

        self.assertEqual(assembler.get_register("R1"), 7)
        self.assertEqual(assembler.get_register("RSP"), 0)


if __name__ == "__main__":
    unittest.main()
