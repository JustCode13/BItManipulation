def resovle_bit_position(index, buffer_length):
    if not isinstance(index, int):
        raise TypeError("Index must be an integer")

    if index < 0:
        raise ValueError("Index cannot be negative")

    total_bits = buffer_length * 8

    if index >= total_bits:
        raise IndexError("Bit index out of range")

    byte_index = index // 8
    bit_index = index % 8

    return byte_index, bit_index
