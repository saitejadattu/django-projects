import unittest
from app import SuperHero

class TestSuperHero(unittest.TestCase):
    def setUp(self):
        self.superhero = SuperHero(name="teja", age=12)
    def test_stringify(self):
        superhero = SuperHero(name="teja", age=12)
        # print(superhero)
        self.assertEqual(str(superhero), "teja")
    def test_is_age_is_greater_than_other(self):
        # superhero = SuperHero(name="teja", age=12)
        superman = SuperHero(name="sai", age=21)
        self.assertFalse(self.superhero.is_Elder(superman))
        self.assertTrue(superman.is_Elder(self.superhero))