from sha256_hash import sha256


def merkle_root(records):
    if len(records) == 0:
        raise ValueError("Records list cannot be empty")

    
    level = [sha256(record) for record in records]

    
    while len(level) > 1:

        
        if len(level) % 2 != 0:
            level.append(level[-1])

        new_level = []

        
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i + 1]

            combined_hash = sha256(left + right)
            new_level.append(combined_hash)

        level = new_level


    return level[0]

def merkle_proof(records, index):
    if len(records) == 0:
        raise ValueError("Records list cannot be empty")

    if index < 0 or index >= len(records):
        raise IndexError("Invalid record index")

    level = [sha256(r) for r in records]
    pos = index
    proof = []

    while len(level) > 1:

        # Duplicate the last hash if the number is odd
        if len(level) % 2 != 0:
            level.append(level[-1])

        # Save the sibling hash
        if pos % 2 == 0:
            proof.append(("right", level[pos + 1]))
        else:
            proof.append(("left", level[pos - 1]))

        # Build the next level
        new_level = []

        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i + 1]

            new_level.append(sha256(left + right))

        level = new_level
        pos = pos // 2

    return proof

def verify_proof(record, proof, root):
    current = sha256(record)

    for side, sibling in proof:
        if side == "right":
            current = sha256(current + sibling)
        else:
            current = sha256(sibling + current)

    return current == root