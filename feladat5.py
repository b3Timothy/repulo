import unittest

def armstrong(szam: int) -> bool:
    darab = len(str(szam))
    eredmeny = 0
    for s in str(szam):
        eredmeny += int(s)**darab
    if eredmeny == int(szam):
        return True
    else:
        return False
    
class Tesztek(unittest.TestCase):
    def test_armstrongszam(self):
        self.assertEqual(armstrong(370), True)

    def test_nem_armstrong(self):
        self.assertEqual(armstrong(45), False)

unittest.main()