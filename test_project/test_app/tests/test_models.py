from django.test import TestCase
from test_app.models import Book
from django.core.exceptions import ValidationError
# Create your tests.here.
# print("test")

class Test_Book_Model(TestCase):
    def setUp(self):
        self.book = Book(name="Jago", price=100, stock=10)

    def test_checking_stock(self):
        # print(self.book)
        self.assertTrue(self.book.stock)
        self.book.stock = 0
        self.assertFalse(self.book.stock)

    def test_checking_book_fields(self):
        self.assertEqual(self.book.name, "Jago")
        self.assertEqual(self.book.price, 100)
        self.assertEqual(self.book.stock, 10)

    def test_discount(self):
        self.assertEqual(self.book.get_discount(10), 90.0)
        self.assertEqual(self.book.get_discount(50), 50.0)
        self.assertEqual(self.book.get_discount(0), 100.0)

    def test_negative_price_validation(self):
        self.book.price = -1
        with self.assertRaises(ValidationError):
            self.book.clean()
    
    