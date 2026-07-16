import random
import string

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special = string.punctuation

    def generate(self, length=12, use_lowercase=True, use_uppercase=True, use_digits=True, use_special=True):
        if length < 1:
            raise ValueError("Password length must be at least 1")
        
        if not any([use_lowercase, use_uppercase, use_digits, use_special]):
            raise ValueError("At least one character type must be selected")
        
        char_pool = ""
        if use_lowercase:
            char_pool += self.lowercase
        if use_uppercase:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_special:
            char_pool += self.special
        
        password = ''.join(random.choice(char_pool) for _ in range(length))
        return password
