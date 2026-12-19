import sys

from blockchain import (
    load_chain,
    add_record,
    get_pending,
    mine_block,
    verify_chain,
    header_string
)

from merkle import merkle_proof, verify_proof


CHAIN_FILE = "chain.json"
AUTHOR = "Mardan Khalilov"


# Check miner name
if len(sys.argv) < 2:
    print("Usage: python main.py MinerName")
    sys.exit()


miner = sys.argv[1]


while True:

    # Always load fresh blockchain data
    data = load_chain(CHAIN_FILE)
    blocks = data["blocks"]

    # Header
    print("\n=== My Blockchain ===")
    print("Miner:", miner)
    print("author:", AUTHOR)
    print("file:", CHAIN_FILE)
    print("interface: handmade")
    print("blocks:", len(blocks))

    # Menu
    print("\n1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")

    choice = input("\nChoose an option: ")

    try:

        # 1. Add a record
        if choice == "1":
            record = input("Enter record: ")

            if record.strip():
                add_record(CHAIN_FILE, record)
                print("Record added!")
            else:
                print("Record cannot be empty.")

        # 2. Show waiting records
        elif choice == "2":
            pending = get_pending(CHAIN_FILE)

            print("\nWaiting records:")

            if not pending:
                print("No waiting records.")
            else:
                for record in pending:
                    print("-", record)

        # 3. Mine
        elif choice == "3":
            mine_block(CHAIN_FILE, miner)

        # 4. Verify
        elif choice == "4":
            print(verify_chain(CHAIN_FILE))

        # 5. Show blocks and block details
        elif choice == "5":

            print("\nBlocks:")

            for block in blocks:
                print(
                    "Block:", block["number"],
                    "| Miner:", block["miner"],
                    "| Hash:", block["hash"]
                )

            number = int(input("\nEnter block number for details: "))

            if number < 0 or number >= len(blocks):
                print("Block does not exist.")
            else:
                block = blocks[number]

                print("\nBlock details:")
                print("Header:", header_string(block))
                print("Records:")

                for record in block["records"]:
                    print("-", record)

        # 6. Check a record with a Merkle proof
        elif choice == "6":

            block_number = int(input("Enter block number: "))

            if block_number < 0 or block_number >= len(blocks):
                print("Block does not exist.")
                continue

            block = blocks[block_number]

            index = int(input("Enter record index: "))

            if index < 0 or index >= len(block["records"]):
                print("Record does not exist.")
                continue

            record = block["records"][index]

            proof = merkle_proof(block["records"], index)

            print("\nRecord:", record)
            print("Merkle proof:", proof)

            result = verify_proof(
                record,
                proof,
                block["merkle_root"]
            )

            print("Proof verification:", result)

        # 0. Exit
        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

    except ValueError:
        print("Invalid input. Please enter a number.")

    except (IndexError, KeyError, TypeError) as error:
        print("Invalid blockchain data:", error)

    except Exception as error:
        print("Error:", error)