K = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5,
    0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC,
    0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7,
    0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3,
    0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5,
    0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2
]

H_INIT = [
    0x6A09E667,
    0xBB67AE85,
    0x3C6EF372,
    0xA54FF53A,
    0x510E527F,
    0x9B05688C,
    0x1F83D9AB,
    0x5BE0CD19
]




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


def Ch(e, f, g):
    return (e & f) ^ ((~e & 0xFFFFFFFF) & g)


def Maj(a, b, c):
    return (a & b) ^ (a & c) ^ (b & c)


def Sigma0(a):
    return rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22)


def Sigma1(e):
    return rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25)

def compress(H, W):
    a, b, c, d, e, f, g, h = H

    for i in range(64):
        T1 = (
            h + Sigma1(e) + Ch(e, f, g) + K[i] + W[i]
        ) & 0xFFFFFFFF

        T2 = (
            Sigma0(a) + Maj(a, b, c)
        ) & 0xFFFFFFFF

        h = g
        g = f
        f = e
        e = (d + T1) & 0xFFFFFFFF
        d = c
        c = b
        b = a
        a = (T1 + T2) & 0xFFFFFFFF

    new_H = [
        (H[0] + a) & 0xFFFFFFFF,
        (H[1] + b) & 0xFFFFFFFF,
        (H[2] + c) & 0xFFFFFFFF,
        (H[3] + d) & 0xFFFFFFFF,
        (H[4] + e) & 0xFFFFFFFF,
        (H[5] + f) & 0xFFFFFFFF,
        (H[6] + g) & 0xFFFFFFFF,
        (H[7] + h) & 0xFFFFFFFF
    ]

    return new_H

def sha256(data):
    if isinstance(data, str):
        data = data.encode("utf-8")

    padded = pad_message(data)
    blocks = split_into_blocks(padded)

    H = H_INIT.copy()

    for block in blocks:
        W = message_schedule(block)
        H = compress(H, W)

    result = ""

    for word in H:
        result += "%08x" % word

    return result

def avalanche(text1, text2):
    hash1 = sha256(text1)
    hash2 = sha256(text2)

    number1 = int(hash1, 16)
    number2 = int(hash2, 16)

    difference = number1 ^ number2

    count = 0

    while difference > 0:
        count += difference & 1
        difference = difference >> 1

    return count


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
    padded = pad_message(b"abc")
    blocks = split_into_blocks(padded)
    W = message_schedule(blocks[0])

    result = compress(H_INIT, W)

    hash_result = ""

    for word in result:
        hash_result += "%08x" % word

    print(hash_result)

    expected = (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )

    assert hash_result == expected
    print("Step 3 passed!")
    
    assert sha256("") == (
        "e3b0c44298fc1c149afbf4c8996fb924"
        "27ae41e4649b934ca495991b7852b855"
    )

    
    assert sha256("abc") == (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )

    
    import hashlib

    text_56 = "a" * 56

    assert sha256(text_56) == hashlib.sha256(
        text_56.encode("utf-8")
    ).hexdigest()

    
    text_long = "Hello, this is a longer SHA-256 test message!"

    assert sha256(text_long) == hashlib.sha256(
        text_long.encode("utf-8")
    ).hexdigest()

    
    difference = avalanche("abc", "abd")

    print("Different bits:", difference)

    assert 100 <= difference <= 155

    print("All Step 4 tests passed!")


