from merkle import merkle_proof, merkle_root, verify_proof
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


# Test 5: Proof for three records
records = ["a", "b", "c"]
root = merkle_root(records)

for i in range(3):
    proof = merkle_proof(records, i)

    assert verify_proof(records[i], proof, root) == True

print("Test 5 passed: Proof for all three records")


# Test 6: Check proof for record "c"
proof_c = merkle_proof(records, 2)

pair_ab = sha256(sha256("a") + sha256("b"))

assert proof_c[0] == ("right", sha256("c"))
assert proof_c[1] == ("left", pair_ab)

print("Test 6 passed: Correct proof for record c")


proof = merkle_proof(records, 2)

assert verify_proof("x", proof, root) == False

print("Test 7 passed: Modified record rejected")


# Test 8: Five and seven records
for count in [5, 7]:
    test_records = []

    for i in range(count):
        test_records.append("record" + str(i))

    test_root = merkle_root(test_records)

    for i in range(count):
        proof = merkle_proof(test_records, i)

        assert verify_proof(
            test_records[i],
            proof,
            test_root
        ) == True

print("Test 8 passed: Five and seven records")


print("\nAll Merkle proof tests passed!")