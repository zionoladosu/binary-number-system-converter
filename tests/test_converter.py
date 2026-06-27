"""
Unit Tests for Binary & Number System Converter
=================================================
Verifies all conversion functions for correctness.
Run with: python tests/test_converter.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from converter import (
decimal_to_binary,
binary_to_decimal,
decimal_to_octal,
octal_to_decimal,
decimal_to_hexadecimal,
hexadecimal_to_decimal,
binary_to_octal,
binary_to_hexadecimal,
validate_binary,
validate_octal,
validate_hex
)

def test_decimal_to_binary():
    """Test decimal to binary conversion."""
assert decimal_to_binary(0) == "0"
assert decimal_to_binary(1) == "1"
assert decimal_to_binary(2) == "10"
assert decimal_to_binary(5) == "101"
assert decimal_to_binary(10) == "1010"
assert decimal_to_binary(13) == "1101"
assert decimal_to_binary(255) == "11111111"
assert decimal_to_binary(256) == "100000000"
print(" Decimal to Binary: PASSED")

def test_binary_to_decimal():
    """Test binary to decimal conversion."""
assert binary_to_decimal("0") == 0
assert binary_to_decimal("1") == 1
assert binary_to_decimal("10") == 2
assert binary_to_decimal("101") == 5
assert binary_to_decimal("1010") == 10
assert binary_to_decimal("1101") == 13
assert binary_to_decimal("11111111") == 255
print(" Binary to Decimal: PASSED")

def test_decimal_to_octal():
    """Test decimal to octal conversion."""
assert decimal_to_octal(0) == "0"
assert decimal_to_octal(8) == "10"
assert decimal_to_octal(10) == "12"
assert decimal_to_octal(64) == "100"
assert decimal_to_octal(255) == "377"
print(" Decimal to Octal: PASSED")

def test_octal_to_decimal():
    """Test octal to decimal conversion."""
assert octal_to_decimal("0") == 0
assert octal_to_decimal("10") == 8
assert octal_to_decimal("12") == 10
assert octal_to_decimal("100") == 64
assert octal_to_decimal("377") == 255
print(" Octal to Decimal: PASSED")

def test_decimal_to_hexadecimal():
    """Test decimal to hexadecimal conversion."""
assert decimal_to_hexadecimal(0) == "0"
assert decimal_to_hexadecimal(10) == "A"
assert decimal_to_hexadecimal(15) == "F"
assert decimal_to_hexadecimal(16) == "10"
assert decimal_to_hexadecimal(255) == "FF"
assert decimal_to_hexadecimal(256) == "100"
assert decimal_to_hexadecimal(1000) == "3E8"
print(" Decimal to Hexadecimal: PASSED")

def test_hexadecimal_to_decimal():
    """Test hexadecimal to decimal conversion."""
assert hexadecimal_to_decimal("0") == 0
assert hexadecimal_to_decimal("A") == 10
assert hexadecimal_to_decimal("F") == 15
assert hexadecimal_to_decimal("10") == 16
assert hexadecimal_to_decimal("FF") == 255
assert hexadecimal_to_decimal("3E8") == 1000
assert hexadecimal_to_decimal("ff") == 255 # lowercase
print(" Hexadecimal to Decimal: PASSED")

def test_binary_to_octal():
    """Test binary to octal conversion."""
assert binary_to_octal("1010") == "12"
assert binary_to_octal("11111111") == "377"
assert binary_to_octal("1000") == "10"
print(" Binary to Octal: PASSED")

def test_binary_to_hexadecimal():
    """Test binary to hexadecimal conversion."""
assert binary_to_hexadecimal("1010") == "A"
assert binary_to_hexadecimal("11111111") == "FF"
assert binary_to_hexadecimal("10000") == "10"
print(" Binary to Hexadecimal: PASSED")

def test_roundtrip_conversions():
    """Test that converting back and forth gives the original number."""
for num in [0, 1, 7, 8, 15, 16, 100, 127, 128, 255, 1000]:
# Decimal to Binary to Decimal
    assert binary_to_decimal(decimal_to_binary(num)) == num
# Decimal to Octal to Decimal
assert octal_to_decimal(decimal_to_octal(num)) == num
# Decimal to Hex to Decimal
assert hexadecimal_to_decimal(decimal_to_hexadecimal(num)) == num
print(" Roundtrip conversions (all bases): PASSED")

def test_validation_functions():
    """Test input validation helpers."""
# Binary validation
assert validate_binary("101010") == True
assert validate_binary("102") == False
assert validate_binary("") == False

# Octal validation
assert validate_octal("01234567") == True
assert validate_octal("89") == False

# Hex validation
assert validate_hex("1A2F") == True
assert validate_hex("GHI") == False
assert validate_hex("ff00") == True

print(" Input validation: PASSED")

def test_powers_of_two():
    """Test binary representations of powers of 2."""
# Powers of 2 should be 1 followed by zeros
assert decimal_to_binary(1) == "1"
assert decimal_to_binary(2) == "10"
assert decimal_to_binary(4) == "100"
assert decimal_to_binary(8) == "1000"
assert decimal_to_binary(16) == "10000"
assert decimal_to_binary(32) == "100000"
assert decimal_to_binary(64) == "1000000"
assert decimal_to_binary(128) == "10000000"
print(" Powers of 2 in binary: PASSED")

def run_all_tests():
    """Run all tests."""
print("\n" + "=" * 55)
print(" NUMBER SYSTEM CONVERTER - TEST SUITE")
print("=" * 55 + "\n")

test_decimal_to_binary()
test_binary_to_decimal()
test_decimal_to_octal()
test_octal_to_decimal()
test_decimal_to_hexadecimal()
test_hexadecimal_to_decimal()
test_binary_to_octal()
test_binary_to_hexadecimal()
test_roundtrip_conversions()
test_validation_functions()
test_powers_of_two()

print("\n" + "=" * 55)
print(" ALL 11 TESTS PASSED ")
print("=" * 55 + "\n")

if __name__ == "__main__":
    run_all_tests()