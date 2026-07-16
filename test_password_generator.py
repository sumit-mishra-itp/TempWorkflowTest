import unittest
from password_generator import PasswordGenerator
import string

class TestPasswordGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = PasswordGenerator()
    
    def test_default_length(self):
        password = self.generator.generate()
        self.assertEqual(len(password), 12)
    
    def test_custom_length(self):
        for length in [8, 16, 20, 32]:
            password = self.generator.generate(length=length)
            self.assertEqual(len(password), length)
    
    def test_only_lowercase(self):
        password = self.generator.generate(
            length=50,
            use_lowercase=True,
            use_uppercase=False,
            use_digits=False,
            use_special=False
        )
        self.assertTrue(all(c in string.ascii_lowercase for c in password))
    
    def test_only_uppercase(self):
        password = self.generator.generate(
            length=50,
            use_lowercase=False,
            use_uppercase=True,
            use_digits=False,
            use_special=False
        )
        self.assertTrue(all(c in string.ascii_uppercase for c in password))
    
    def test_only_digits(self):
        password = self.generator.generate(
            length=50,
            use_lowercase=False,
            use_uppercase=False,
            use_digits=True,
            use_special=False
        )
        self.assertTrue(all(c in string.digits for c in password))
    
    def test_only_special(self):
        password = self.generator.generate(
            length=50,
            use_lowercase=False,
            use_uppercase=False,
            use_digits=False,
            use_special=True
        )
        self.assertTrue(all(c in string.punctuation for c in password))
    
    def test_mixed_character_types(self):
        password = self.generator.generate(
            length=100,
            use_lowercase=True,
            use_uppercase=True,
            use_digits=True,
            use_special=True
        )
        allowed_chars = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
        self.assertTrue(all(c in allowed_chars for c in password))
    
    def test_no_character_types_raises_error(self):
        with self.assertRaises(ValueError):
            self.generator.generate(
                use_lowercase=False,
                use_uppercase=False,
                use_digits=False,
                use_special=False
            )
    
    def test_invalid_length_raises_error(self):
        with self.assertRaises(ValueError):
            self.generator.generate(length=0)
        
        with self.assertRaises(ValueError):
            self.generator.generate(length=-5)

if __name__ == '__main__':
    unittest.main()
