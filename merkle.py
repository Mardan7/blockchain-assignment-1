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