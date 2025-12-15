import unittest

def kod(jelszo: str) -> int:
    erosseg = 1
    if len(jelszo) >= 5:
        erosseg += 1
    if len(jelszo) >= 8:
        erosseg += 2
    for c in jelszo:
        if c == '_' or c == '-' or c == '.':
            erosseg += 2
        
    if jelszo.__contains__("jelszo"):
        erosseg = 0
    if jelszo.__contains__("123"):
        erosseg = 0

    return erosseg

    
class Tesztek(unittest.TestCase):
    def test_nem_biztonsagos(self):
        self.assertEqual(kod("abc123"), 0)

    def test_biztonsagos(self):
        self.assertGreater(kod("ASDfhas df23r3a.-sd,a"), 0)

unittest.main()