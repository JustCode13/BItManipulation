from core.bit_ops import get_bit, set_bit


def shift_left(buffer, shift_by):
    if shift_by < 0:
        raise ValueError("Shift must be non-negative")

    total_bits = len(buffer) * 8

    if shift_by >= total_bits:
        return bytearray(len(buffer))

    result = bytearray(len(buffer))

    for i in range(total_bits):
        src_index = i - shift_by

        if src_index < 0:
            continue

        bit = get_bit(buffer, src_index)
        set_bit(result, i, bit)

    old_buff = buffer
    return old_buff, result


def shift_right(buffer, shift_by):
    if shift_by < 0:
        raise ValueError("Shift must be non-negative")

    total_bits = len(buffer) * 8

    if shift_by >= total_bits:
        return bytearray(len(buffer))

    result = bytearray(len(buffer))

    for i in range(total_bits):
        src_index = i + shift_by

        if src_index >= total_bits:
            continue

        bit = get_bit(buffer, src_index)
        set_bit(result, i, bit)

    old_buff = buffer
    return old_buff, result
