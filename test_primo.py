import unittest
from primo import es_primo


class TestEsPrimo(unittest.TestCase):
    def test_numeros_primos_y_no_primos(self):
        self.assertTrue(es_primo(2))
        self.assertTrue(es_primo(7))
        self.assertFalse(es_primo(1))
        self.assertFalse(es_primo(4))
        self.assertFalse(es_primo(9))


if __name__ == "__main__":
    unittest.main()
