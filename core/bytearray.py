class CreateByteArray:
    def __init__(self, data):
        self.buffer = None
        self.initialize(data)

    def initialize(self, data):
        if data < 0:
            print("No Input Given")
            return

        if isinstance(data, int):
            if data < 0:
                print("Negative integers not supported")
            length = (data.bit_length() + 7) // 8 or 1
            raw = data.to_bytes(length, byteorder="big")
            self.buffer = bytearray(raw)
            return

        if isinstance(data, (bytes, bytearray)):
            self.buffer = bytearray(data)
            return
        print(data)
        raise TypeError("Unsupported Input Type")

    def get_buffer(self):
        return self.buffer

    def update_buffer(self, buffer):
        self.buffer = buffer
