def pad_message(data):
    bit_length = len(data) * 8

    padded = data + b"\x80"

    while len(padded) % 64 != 56:
        padded = padded + b"\x00"

    length_bytes = []
    shift = 56

    while shift >= 0:
        length_bytes.append((bit_length >> shift) & 0xFF)
        shift = shift - 8

    padded = padded + bytes(length_bytes)
    return padded


if __name__ == "__main__":
    result = pad_message(b"abc")
    assert len(result) == 64
    assert result[-1] == 24

    result_56 = pad_message(b"a" * 56)
    assert len(result_56) == 128

    print("All padding checks passed.")