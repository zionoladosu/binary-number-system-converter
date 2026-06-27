"""
Binary & Number System Converter
==================================
Converts numbers between Binary, Decimal, Octal, and Hexadecimal
number systems — the foundation of all digital electronics and computing.

Author: [Student Name]
Purpose: Demonstrating understanding of number systems used in
         digital electronics and computer engineering.
"""


def decimal_to_binary(decimal_num):
    """
    Convert a decimal (base-10) number to binary (base-2).

    How it works:
        Repeatedly divide by 2 and collect remainders.
        The binary number is the remainders read in reverse.

    Example: 13 → 13/2=6 r1, 6/2=3 r0, 3/2=1 r1, 1/2=0 r1 → 1101

    Args:
        decimal_num (int): A non-negative integer in base 10.

    Returns:
        str: Binary representation as a string of 0s and 1s.
    """
    if decimal_num == 0:
        return "0"

    binary_digits = []
    num = decimal_num

    while num > 0:
        remainder = num % 2 # Get the last binary digit
        binary_digits.append(str(remainder))
        num = num // 2 # Integer division by 2

    # Reverse because we collected digits from least to most significant
    binary_digits.reverse()
    return "".join(binary_digits)


def binary_to_decimal(binary_str):
    """
    Convert a binary (base-2) string to decimal (base-10).

    How it works:
        Each position represents a power of 2.
        Rightmost digit = 2^0, next = 2^1, then 2^2, etc.

    Example: 1101 → 1×8 + 1×4 + 0×2 + 1×1 = 13

    Args:
        binary_str (str): A string of 0s and 1s.

    Returns:
        int: Decimal equivalent.
    """
    decimal_value = 0
    power = 0

    # Process from right to left
    for digit in reversed(binary_str):
        if digit == '1':
            decimal_value += 2 ** power
        power += 1

    return decimal_value


def decimal_to_octal(decimal_num):
    """
    Convert a decimal (base-10) number to octal (base-8).

    How it works:
        Same as binary conversion but divide by 8 instead of 2.

    Args:
        decimal_num (int): A non-negative integer.

    Returns:
        str: Octal representation.
    """
    if decimal_num == 0:
        return "0"

    octal_digits = []
    num = decimal_num

    while num > 0:
        remainder = num % 8
        octal_digits.append(str(remainder))
        num = num // 8

    octal_digits.reverse()
    return "".join(octal_digits)


def octal_to_decimal(octal_str):
    """
    Convert an octal (base-8) string to decimal (base-10).

    Args:
        octal_str (str): An octal number string (digits 0-7).

    Returns:
        int: Decimal equivalent.
    """
    decimal_value = 0
    power = 0

    for digit in reversed(octal_str):
        decimal_value += int(digit) * (8 ** power)
        power += 1

    return decimal_value


def decimal_to_hexadecimal(decimal_num):
    """
    Convert a decimal (base-10) number to hexadecimal (base-16).

    How it works:
        Divide by 16 and collect remainders.
        Remainders 10-15 are represented as A-F.

    Args:
        decimal_num (int): A non-negative integer.

    Returns:
        str: Hexadecimal representation (uppercase).
    """
    if decimal_num == 0:
        return "0"

    hex_chars = "0123456789ABCDEF"
    hex_digits = []
    num = decimal_num

    while num > 0:
        remainder = num % 16
        hex_digits.append(hex_chars[remainder])
        num = num // 16

    hex_digits.reverse()
    return "".join(hex_digits)


def hexadecimal_to_decimal(hex_str):
    """
    Convert a hexadecimal (base-16) string to decimal (base-10).

    Args:
        hex_str (str): A hexadecimal string (0-9, A-F).

    Returns:
        int: Decimal equivalent.
    """
    hex_chars = "0123456789ABCDEF"
    decimal_value = 0
    power = 0

    for digit in reversed(hex_str.upper()):
        decimal_value += hex_chars.index(digit) * (16 ** power)
        power += 1

    return decimal_value


def binary_to_octal(binary_str):
    """
    Convert binary to octal by first converting to decimal.

    Args:
        binary_str (str): Binary string.

    Returns:
        str: Octal representation.
    """
    decimal_value = binary_to_decimal(binary_str)
    return decimal_to_octal(decimal_value)


def binary_to_hexadecimal(binary_str):
    """
    Convert binary to hexadecimal by first converting to decimal.

    Args:
        binary_str (str): Binary string.

    Returns:
        str: Hexadecimal representation.
    """
    decimal_value = binary_to_decimal(binary_str)
    return decimal_to_hexadecimal(decimal_value)


def show_all_representations(decimal_num):
    """
    Display a number in all four number systems at once.

    Args:
        decimal_num (int): The decimal number to convert.
    """
    print(f"\n Number Representations for: {decimal_num}")
    print(" " + "-" * 40)
    print(f" Decimal (base-10) : {decimal_num}")
    print(f" Binary (base-2) : {decimal_to_binary(decimal_num)}")
    print(f" Octal (base-8) : {decimal_to_octal(decimal_num)}")
    print(f" Hexadecimal (base-16) : {decimal_to_hexadecimal(decimal_num)}")
    print(" " + "-" * 40)


def show_binary_breakdown(decimal_num):
    """
    Show step-by-step how a decimal number converts to binary.

    This is educational — shows the division process.

    Args:
        decimal_num (int): Number to convert.
    """
    print(f"\n Step-by-step: {decimal_num} (decimal) → binary")
    print(" " + "-" * 40)

    if decimal_num == 0:
        print(" 0 in decimal is 0 in binary.")
        return

    num = decimal_num
    steps = []
    step_num = 1

    while num > 0:
        quotient = num // 2
        remainder = num % 2
        steps.append(remainder)
        print(f" Step {step_num}: {num} ÷ 2 = {quotient} remainder {remainder}")
        num = quotient
        step_num += 1

    steps.reverse()
    binary_result = "".join(str(d) for d in steps)
    print(" " + "-" * 40)
    print(f" Read remainders bottom-to-top: {binary_result}")
    print(f" {decimal_num} (decimal) = {binary_result} (binary)")


def show_binary_addition(bin_a, bin_b):
    """
    Demonstrate binary addition with carry.

    Args:
        bin_a (str): First binary number.
        bin_b (str): Second binary number.
    """
    dec_a = binary_to_decimal(bin_a)
    dec_b = binary_to_decimal(bin_b)
    dec_sum = dec_a + dec_b
    bin_sum = decimal_to_binary(dec_sum)

    # Pad for display
    max_len = max(len(bin_a), len(bin_b), len(bin_sum))
    pad_a = bin_a.rjust(max_len)
    pad_b = bin_b.rjust(max_len)
    pad_sum = bin_sum.rjust(max_len)

    print(f"\n Binary Addition:")
    print(" " + "-" * 30)
    print(f" {pad_a} ({dec_a} in decimal)")
    print(f" + {pad_b} ({dec_b} in decimal)")
    print(f" {' ' * (max_len + 2)}")
    print(f" {pad_sum} ({dec_sum} in decimal)")
    print(" " + "-" * 30)


def show_bit_table(num_bits=4):
    """
    Display a table showing all values for a given number of bits.

    This helps understand how many values can be represented with N bits.

    Args:
        num_bits (int): Number of bits (1-8).
    """
    max_value = (2 ** num_bits) - 1
    print(f"\n All values for {num_bits}-bit numbers (0 to {max_value}):")
    print(" " + "-" * 45)
    print(f" {'Decimal':<10} {'Binary':<15} {'Hex':<8} {'Octal':<8}")
    print(" " + "-" * 45)

    for i in range(2 ** num_bits):
        binary = decimal_to_binary(i).rjust(num_bits, '0')
        hex_val = decimal_to_hexadecimal(i)
        oct_val = decimal_to_octal(i)
        print(f" {i:<10} {binary:<15} {hex_val:<8} {oct_val:<8}")

    print(" " + "-" * 45)
    print(f" Total possible values with {num_bits} bits: {2 ** num_bits}")


def validate_binary(binary_str):
    """Check if a string is a valid binary number (only 0s and 1s)."""
    return all(c in '01' for c in binary_str) and len(binary_str) > 0


def validate_octal(octal_str):
    """Check if a string is a valid octal number (digits 0-7)."""
    return all(c in '01234567' for c in octal_str) and len(octal_str) > 0


def validate_hex(hex_str):
    """Check if a string is a valid hexadecimal number."""
    valid_chars = "0123456789ABCDEFabcdef"
    return all(c in valid_chars for c in hex_str) and len(hex_str) > 0


# ============================================================
# INTERACTIVE MENU
# ============================================================

def display_banner():
    """Display program banner."""
    print()
    print("=" * 55)
    print(" BINARY & NUMBER SYSTEM CONVERTER")
    print(" Digital Electronics Foundation Tool")
    print("=" * 55)


def display_menu():
    """Display the main menu."""
    print("\n Choose a conversion:")
    print(" " + "-" * 40)
    print(" 1. Decimal → Binary")
    print(" 2. Binary → Decimal")
    print(" 3. Decimal → Hexadecimal")
    print(" 4. Hexadecimal → Decimal")
    print(" 5. Decimal → Octal")
    print(" 6. Octal → Decimal")
    print(" 7. Show all representations of a number")
    print(" 8. Step-by-step binary conversion (educational)")
    print(" 9. Binary addition")
    print(" 10. Bit table (show all N-bit values)")
    print(" 11. Exit")
    print(" " + "-" * 40)


def main():
    """Main program loop."""
    display_banner()

    while True:
        display_menu()
        choice = input("\n Enter choice (1-11): ").strip()

        try:
            if choice == "1":
                num = int(input(" Enter a decimal number: "))
                if num < 0:
                    print(" Please enter a non-negative number.")
                    continue
                result = decimal_to_binary(num)
                print(f"\n {num} (decimal) = {result} (binary)")

            elif choice == "2":
                binary = input(" Enter a binary number: ").strip()
                if not validate_binary(binary):
                    print(" Invalid binary! Use only 0s and 1s.")
                    continue
                result = binary_to_decimal(binary)
                print(f"\n {binary} (binary) = {result} (decimal)")

            elif choice == "3":
                num = int(input(" Enter a decimal number: "))
                if num < 0:
                    print(" Please enter a non-negative number.")
                    continue
                result = decimal_to_hexadecimal(num)
                print(f"\n {num} (decimal) = {result} (hexadecimal)")

            elif choice == "4":
                hex_str = input(" Enter a hexadecimal number: ").strip()
                if not validate_hex(hex_str):
                    print(" Invalid hex! Use 0-9 and A-F.")
                    continue
                result = hexadecimal_to_decimal(hex_str)
                print(f"\n {hex_str.upper()} (hex) = {result} (decimal)")

            elif choice == "5":
                num = int(input(" Enter a decimal number: "))
                if num < 0:
                    print(" Please enter a non-negative number.")
                    continue
                result = decimal_to_octal(num)
                print(f"\n {num} (decimal) = {result} (octal)")

            elif choice == "6":
                oct_str = input(" Enter an octal number: ").strip()
                if not validate_octal(oct_str):
                    print(" Invalid octal! Use digits 0-7 only.")
                    continue
                result = octal_to_decimal(oct_str)
                print(f"\n {oct_str} (octal) = {result} (decimal)")

            elif choice == "7":
                num = int(input(" Enter a decimal number: "))
                if num < 0:
                    print(" Please enter a non-negative number.")
                    continue
                show_all_representations(num)

            elif choice == "8":
                num = int(input(" Enter a decimal number: "))
                if num < 0:
                    print(" Please enter a non-negative number.")
                    continue
                show_binary_breakdown(num)

            elif choice == "9":
                a = input(" Enter first binary number: ").strip()
                b = input(" Enter second binary number: ").strip()
                if not validate_binary(a) or not validate_binary(b):
                    print(" Invalid binary! Use only 0s and 1s.")
                    continue
                show_binary_addition(a, b)

            elif choice == "10":
                bits = int(input(" How many bits? (1-8): "))
                if bits < 1 or bits > 8:
                    print(" Please enter 1-8.")
                    continue
                show_bit_table(bits)

            elif choice == "11":
                print("\n Thank you for using the Number System Converter! Goodbye.\n")
                break

            else:
                print(" Invalid choice. Please enter 1-11.")

        except ValueError:
            print(" Invalid input. Please enter a valid number.")

        print()


if __name__ == "__main__":
    main()