def encode_int(value, byteorder="big"):
    if not isinstance(value, int):
        raise TypeError("Value must be integer")

    if value < 0:
        raise ValueError("Negative integers not supported")

    if byteorder not in ("big", "little"):
        raise ValueError("byteorder must be 'big' or 'little'")

    if value == 0:
        return bytearray(b"\x00")

    length = (value.bit_length() + 7) // 8 or 1

    raw = value.to_bytes(length, byteorder)

    return bytearray(raw)


def decode_int(data, byteorder="big"):
    if not isinstance(data, (bytes, bytearray)):
        raise TypeError("Data must be bytes or bytearray")

    if byteorder not in ("big", "little"):
        raise ValueError("byteorder must be 'big' or 'little'")

    if len(data) == 0:
        return 0

    value = int.from_bytes(data, byteorder)
    return value
