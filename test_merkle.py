from merkle import merkle_root
from sha256_hash import sha256


# Test 1: Two records
root = merkle_root(["a", "b"])

assert root == (
    "62af5c3cb8da3e4f25061e829ebeea5c"
    "7513c54949115b1acc225930a90154da"
)

print("Test 1 passed: Two records")



root = merkle_root(["a", "b", "c"])

assert root == (
    "0bdf27bf7ec894ca7cadfe491ec1a3ec"
    "e840f117989e8c5e9bd7086467bf6c38"
)

print("Test 2 passed: Three records")


assert merkle_root(["a"]) == sha256("a")

print("Test 3 passed: One record")


try:
    merkle_root([])
    assert False, "ValueError was not raised"
except ValueError:
    print("Test 4 passed: Empty records")


print("\nAll Merkle tests passed!")