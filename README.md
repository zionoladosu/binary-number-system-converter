# Binary & Number System Converter

A Python tool that converts numbers between Binary (base-2), Decimal (base-10), Octal (base-8), and Hexadecimal (base-16) — the four number systems used in digital electronics and computing.

## About This Project

This project demonstrates my understanding of:
- **Number systems** — the foundation of ALL digital electronics and computing
- **How computers represent data** — everything is binary at the hardware level
- **Python programming** — functions, loops, string manipulation, input validation
- **Logical thinking** — implementing conversion algorithms from scratch

I built every conversion function manually (without using Python's built-in `bin()`, `oct()`, `hex()` functions) to prove I understand the actual math behind the conversions.

## Features

| Feature | Description |
|---------|-------------|
| Decimal ↔ Binary | Convert between base-10 and base-2 |
| Decimal ↔ Octal | Convert between base-10 and base-8 |
| Decimal ↔ Hexadecimal | Convert between base-10 and base-16 |
| Binary ↔ Octal/Hex | Cross-base conversions |
| Step-by-Step Mode | Shows the division process for educational purposes |
| Binary Addition | Demonstrates adding binary numbers |
| Bit Table | Displays all possible values for N bits |
| Input Validation | Checks that inputs are valid for each number system |

## How to Run

### Prerequisites
- Python 3.7 or higher
- No external libraries needed

### Installation

```bash
# Clone this repository
git clone https://github.com/zionoladosu/binary-number-system-converter.git
cd binary-number-system-converter
```

### Running the Interactive Converter

```bash
python converter.py
```

### Running Educational Examples

```bash
python examples/number_systems_explained.py
```

### Running Tests

```bash
python tests/test_converter.py
```

## How It Works

### The Key Idea

Computers only understand **binary** (0 and 1) because they are built from transistors — tiny switches that are either OFF (0) or ON (1). Every number, letter, color, and sound in a computer is ultimately stored as binary.

### Conversion Method: Decimal to Binary

Repeatedly divide by 2 and collect the remainders:

```
Example: Convert 13 to binary

13 ÷ 2 = 6 remainder 1
6 ÷ 2 = 3 remainder 0
3 ÷ 2 = 1 remainder 1
1 ÷ 2 = 0 remainder 1

Read remainders bottom-to-top: 1101
So 13 (decimal) = 1101 (binary)
```

### Why Different Bases?

| Base | Name | Used For |
|------|------|----------|
| Base-2 | Binary | How hardware stores data (transistors) |
| Base-8 | Octal | Compact way to represent binary (used in Unix permissions) |
| Base-10 | Decimal | Human-friendly (how we naturally count) |
| Base-16 | Hexadecimal | Very compact binary (colors, memory addresses, MAC addresses) |

### Code Structure

```
binary-number-system-converter/
converter.py # Main program with all functions + interactive menu
examples/
number_systems_explained.py # Real-world applications and examples
tests/
test_converter.py # Unit tests (11 tests)
requirements.txt # No dependencies needed
README.md
```

## Sample Output

```
======================================================
BINARY & NUMBER SYSTEM CONVERTER
Digital Electronics Foundation Tool
======================================================

Enter choice (1-11): 8

Step-by-step: 42 (decimal) → binary
----------------------------------------
Step 1: 42 ÷ 2 = 21 remainder 0
Step 2: 21 ÷ 2 = 10 remainder 1
Step 3: 10 ÷ 2 = 5 remainder 0
Step 4: 5 ÷ 2 = 2 remainder 1
Step 5: 2 ÷ 2 = 1 remainder 0
Step 6: 1 ÷ 2 = 0 remainder 1
----------------------------------------
Read remainders bottom-to-top: 101010
42 (decimal) = 101010 (binary)
```

## What I Learned

- How and why computers use binary to represent all data
- The mathematical process of converting between number bases
- Why hexadecimal is preferred by engineers (compact representation of binary)
- How text, colors, and memory addresses are encoded using these systems
- Input validation to make programs robust against user errors