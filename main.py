from core.bitmanipulation import BitManipulation


def main():
    decimal = int(input("Enter the Input:"))

    bit_manipulation = BitManipulation(decimal)

    print("=" * 50)
    bit_manipulation.get(1)
    print("=" * 50)
    bit_manipulation.set(4, 1)
    print("=" * 50)
    bit_manipulation.toggle(0)
    print("=" * 50)
    bit_manipulation.shift_left(1)
    print("=" * 50)
    bit_manipulation.shift_right(1)
    print("=" * 50)
    bit_manipulation.from_int(5)
    print("=" * 50)
    bit_manipulation.to_int()
    print("=" * 50)
    bit_manipulation.bit_length()
    print("=" * 50)


if __name__ == "__main__":
    main()
