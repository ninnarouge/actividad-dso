import subprocess
import unittest

class TestHola(unittest.TestCase):
    def test_salida(self):
        salida = subprocess.check_output(["python3", "hola.py"], text=True).strip()
        self.assertEqual(salida, "Hola Mundo DSO")

if __name__ == "__main__":
    unittest.main()
