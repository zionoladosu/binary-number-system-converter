"""
Number Systems Explained - Educational Examples
=================================================
Run with: python examples/number_systems_explained.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from converter import (
decimal_to_binary, decimal_to_hexadecimal, decimal_to_octal,
binary_to_decimal, show_all_representations, show_binary_breakdown
)

def example_1_why_binary():
    """Explain why computers use binary."""
print("=" * 55)
print(" Example 1: WHY DO COMPUTERS USE BINARY?")
print("=" * 55)
print()
print(" Computers are built from tiny switches called transistors.")
print(" Each transistor can only be in two states:")
print()
print(" OFF = 0 (no voltage)")
print(" ON = 1 (voltage present)")
print()
print(" This is why computers use binary (base-2) to matches")
print(" the physical hardware! Everything in a computer numbers,")
print(" text, images to music is stored as patterns of 0s and 1s.")
print()
print(" Example: The number 42 in binary is:")
show_binary_breakdown(42)
print()

def example_2_ascii_text():
    """Show how text is stored as binary numbers."""
print("\n" + "=" * 55)
print(" Example 2: HOW COMPUTERS STORE TEXT (ASCII)")
print("=" * 55)
print()
print(" Each character has a number code (ASCII).")
print(" That number is stored in binary inside the computer.")
print()
print(" Your name in binary:")
print(" " + "-" * 45)

name = "ECE"
print(f" Text: '{name}'")
print()
print(f" {'Char':<6} {'ASCII':<8} {'Binary':<12} {'Hex':<6}")
print(f" {''*6} {''*8} {''*12} {''*6}")

for char in name:
    ascii_val = ord(char)
binary_val = decimal_to_binary(ascii_val).rjust(8, '0')
hex_val = decimal_to_hexadecimal(ascii_val)
print(f" {char:<6} {ascii_val:<8} {binary_val:<12} {hex_val:<6}")

print()
print(" This is how every text message, email, and web page")
print(" is stored and transmitted to as binary numbers!")
print()

def example_3_colors():
    """Show how colors are represented in hex."""
print("\n" + "=" * 55)
print(" Example 3: COLORS IN HEXADECIMAL")
print("=" * 55)
print()
print(" Computer screens use RGB (Red, Green, Blue) colors.")
print(" Each color channel ranges from 0-255 (one byte).")
print(" Colors are written in hex because it's compact:")
print()
print(f" {'Color':<12} {'R':<5} {'G':<5} {'B':<5} {'Hex Code':<12}")
print(f" {''*12} {''*5} {''*5} {''*5} {''*12}")

colors = [
("Red", 255, 0, 0),
("Green", 0, 255, 0),
("Blue", 0, 0, 255),
("White", 255, 255, 255),
("Yellow", 255, 255, 0),
("Purple", 128, 0, 128),
]

for name, r, g, b in colors:
    hex_code = (f"#{decimal_to_hexadecimal(r).rjust(2,'0')}"
f"{decimal_to_hexadecimal(g).rjust(2,'0')}"
f"{decimal_to_hexadecimal(b).rjust(2,'0')}")
print(f" {name:<12} {r:<5} {g:<5} {b:<5} {hex_code:<12}")

print()
print(" 255 in hex is FF to that's why white is #FFFFFF")
print(" (all channels at maximum brightness)")
print()

def example_4_memory_addresses():
    """Show how memory addresses use hexadecimal."""
print("\n" + "=" * 55)
print(" Example 4: MEMORY ADDRESSES IN COMPUTERS")
print("=" * 55)
print()
print(" Computer memory addresses are written in hexadecimal")
print(" because it's much shorter than binary:")
print()

addresses = [0, 255, 1024, 4096, 65535]

print(f" {'Decimal':<10} {'Binary':<20} {'Hex':<10}")
print(f" {''*10} {''*20} {''*10}")

for addr in addresses:
    binary = decimal_to_binary(addr)
hex_val = "0x" + decimal_to_hexadecimal(addr)
print(f" {addr:<10} {binary:<20} {hex_val:<10}")

print()
print(" Notice: 65535 in binary is 16 digits long!")
print(" In hex it's just FFFF to much easier to read.")
print(" That's why engineers prefer hexadecimal.")
print()

def example_5_byte_sizes():
    """Show the relationship between bits and storage capacity."""
print("\n" + "=" * 55)
print(" Example 5: BITS, BYTES, AND STORAGE")
print("=" * 55)
print()
print(" 1 bit = one binary digit (0 or 1)")
print(" 1 byte = 8 bits = can store values 0 to 255")
print()
print(f" {'Bits':<6} {'Possible Values':<20} {'Range':<20}")
print(f" {''*6} {''*20} {''*20}")

for bits in [1, 2, 4, 8, 16, 32]:
    possible = 2 ** bits
max_val = possible - 1
print(f" {bits:<6} {possible:<20} 0 to {max_val}")

print()
print(" A 32-bit number can store values up to 4,294,967,295!")
print(" This is why 32-bit vs 64-bit matters in computing.")
print()

if __name__ == "__main__":
    print()
example_1_why_binary()
example_2_ascii_text()
example_3_colors()
example_4_memory_addresses()
example_5_byte_sizes()
print("=" * 55)
print(" All examples completed!")
print("=" * 55)
print()