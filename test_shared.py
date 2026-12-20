from blockchain import load_chain, add_record, get_pending

data = load_chain("chain.json")

print("Blocks:", len(data["blocks"]))

add_record("chain.json", "Alice -> Bob: 30")

print(get_pending("chain.json"))
