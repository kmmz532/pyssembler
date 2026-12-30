import unittest

from instr.load import LoadInstruction
from instr.store import StoreInstruction


class MemoryAddressParsingTests(unittest.TestCase):
    def test_load_accepts_decimal_address(self):
        instruction = LoadInstruction.from_parts(["LOAD", "R1", "16"])
        self.assertEqual(instruction.address, 16)

    def test_load_accepts_hexadecimal_address(self):
        instruction = LoadInstruction.from_parts(["LOAD", "R1", "0x10"])
        self.assertEqual(instruction.address, 16)

    def test_store_accepts_decimal_address(self):
        instruction = StoreInstruction.from_parts(["STORE", "R1", "16"])
        self.assertEqual(instruction.address, 16)

    def test_store_accepts_hexadecimal_address(self):
        instruction = StoreInstruction.from_parts(["STORE", "R1", "0x10"])
        self.assertEqual(instruction.address, 16)


if __name__ == "__main__":
    unittest.main()
