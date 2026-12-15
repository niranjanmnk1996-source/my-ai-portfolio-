import unittest
from invoice_validation import validate

class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate('{"name":"Demo","date":"2026-12-01","amount":1500,"category":"Office"}')['amount'],1500)
    def test_missing(self):
        with self.assertRaises(ValueError): validate('{"name":"Demo"}')
    def test_wrong_type(self):
        with self.assertRaises(ValueError): validate('{"name":"Demo","date":"2026-12-01","amount":"1500","category":"Office"}')
    def test_invalid_json(self):
        with self.assertRaises(ValueError): validate('not json')

if __name__ == '__main__': unittest.main()
