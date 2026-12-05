import unittest

from db import ProductModel


class ProductModelTests(unittest.TestCase):
    def test_product_model_has_expected_fields(self):
        self.assertIn("name", ProductModel._meta.fields)
        self.assertIn("price", ProductModel._meta.fields)


if __name__ == "__main__":
    unittest.main()
