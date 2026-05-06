from core.addressingbit import resovle_bit_position


def get_bit(buffer, index):
    byte_index, bit_index = resovle_bit_position(index, len(buffer))
    byte_value = buffer[byte_index]

    mask = 1 << bit_index

    result = byte_value & mask

    return 1 if result else 0


def set_bit(buffer, index, value):
    if not isinstance(index, int):
        raise ValueError("Index is not integer!")

    if value not in (0, 1):
        raise ValueError("Bit value must be 0 or 1")

    if not buffer:
        raise ValueError("Buffer is not there")

    byte_index, bit_index = resovle_bit_position(index, len(buffer))

    byte_value = buffer[byte_index]

    mask = 1 << bit_index

    if value == 1:
        buffer[byte_index] = byte_value | mask
    else:
        buffer[byte_index] = byte_value & ~mask

    return (byte_value, buffer[byte_index])


def toggle(buffer, index):
    if not isinstance(index, int):
        raise ValueError("Index is not integer!")

    if not buffer:
        raise ValueError("Buffer is not there")

    byte_index, bit_index = resovle_bit_position(index, len(buffer))

    byte_value = buffer[byte_index]

    mask = 1 << bit_index

    buffer[byte_index] = byte_value ^ mask

    return (byte_value, buffer[byte_index])
