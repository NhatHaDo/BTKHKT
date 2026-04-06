import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime

# CÁC HÀM CẦN TEST 
def calculate_tax(income):
    if income < 5000: return 0
    elif income < 10000: return income * 0.1
    else: return income * 0.2

def is_prime(n):
    if n <= 1: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

class User:
    def __init__(self, username): self.username = username
    def is_admin(self): return self.username == "admin"

#UNIT TEST
class TestExercises(unittest.TestCase):
    def test_calculate_tax(self):
        self.assertEqual(calculate_tax(4000), 0)
        self.assertEqual(calculate_tax(7000), 700.0)
        self.assertEqual(calculate_tax(12000), 2400.0)

    def test_is_prime(self):
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(17))
        self.assertFalse(is_prime(18))

    def test_user_admin(self):
        self.assertTrue(User("admin").is_admin())
        self.assertFalse(User("guest").is_admin())

if __name__ == '__main__':
    unittest.main()