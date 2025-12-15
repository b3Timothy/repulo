import unittest

def ideges(szoveg: str) -> bool:
    id = 0
    for c in szoveg:
        if c == '!':
            id += 1
        if 'A' < c < 'Z':
            id += 1
    if id/len(szoveg):
        return True
    else:
        return False
    
class Tesztek(unittest.TestCase):
    def test_merges(self):
        self.assertEqual(ideges("AHHHHHHHHHHH!"), True)

    def test_boldog(self):
        self.assertEqual(ideges("Szia, nagyon boldog vagyok!"), True)

unittest.main()