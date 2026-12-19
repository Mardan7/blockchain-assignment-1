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


def split_into_blocks(padded):
    blocks = []
    position = 0

    while position < len(padded):
        block = padded[position:position + 64]
        blocks.append(block)
        position += 64

    return blocks


def rotr(x, n):
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


def sigma0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)


def sigma1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)


def message_schedule(block):
    W = []

    for i in range(16):
        j = i * 4

        word = (
            (block[j] << 24)
            | (block[j + 1] << 16)
            | (block[j + 2] << 8)
            | block[j + 3]
        )

        W.append(word)

    for i in range(16, 64):
        value = (
            sigma1(W[i - 2])
            + W[i - 7]
            + sigma0(W[i - 15])
            + W[i - 16]
        ) & 0xFFFFFFFF

        W.append(value)

    return W 


if __name__ == "__main__":
    padded = pad_message(b"abc")
    assert len(padded) == 64
    assert padded[-1] == 24
    blocks = split_into_blocks(padded)
    assert len(blocks) == 1
    assert len(blocks[0]) == 64
    W = message_schedule(blocks[0])
    assert len(W) == 64
    assert W[0] == 0x61626380
    assert W[1] == 0
    assert W[14] == 0
    assert W[15] == 24
    assert W[16] == 0x61626380
    assert W[17] == 0x000F0000
    print("All SHA-256 tests passed!")