from core.bytearray import CreateByteArray
from core.bit_ops import get_bit, set_bit, toggle
from core.shift_ops import shift_left, shift_right
from core.encoding import encode_int, decode_int


class BitManipulation:
    def __init__(self, decimal):
        self.buffer = CreateByteArray(decimal)

    def get(self, index):
        bit = get_bit(self.buffer.get_buffer(), index)
        if bit == 1:
            print("Bit Is On!")

        else:
            print("Bit Is Off!")

    def set(self, index, value):
        result = set_bit(self.buffer.get_buffer(), index, value)
        old_byte = result[0]
        new_byte = result[1]
        print("Old Byte", format(old_byte, "08b"))
        print("New Byte", format(new_byte, "08b"))

    def toggle(self, index):
        result = toggle(self.buffer.get_buffer(), index)
        old_byte = result[0]
        new_byte = result[1]
        print("Old Byte", format(old_byte, "08b"))
        print("New Byte", format(new_byte, "08b"))

    def shift_left(self, shift_by):
        result = shift_left(self.buffer.get_buffer(), shift_by)
        print("Old", format(result[0][0], "08b"))
        print("New", format(result[1][0], "08b"))

    def shift_right(self, shift_by):
        result = shift_right(self.buffer.get_buffer(), shift_by)
        print("Old", format(result[0][0], "08b"))
        print("New", format(result[1][0], "08b"))

    def from_int(self, value):
        buffer = encode_int(value)
        self.buffer.update_buffer(buffer)
        print("New Buffer Is", [format(b, "08b") for b in buffer])

    def to_int(self):
        integer = decode_int(self.buffer.get_buffer())
        print("The Integer Is", integer)

    def bit_length(self):
        integer = decode_int(self.buffer.get_buffer())
        bit_length = integer.bit_length()
        print("Final Bit Length Is", bit_length)
