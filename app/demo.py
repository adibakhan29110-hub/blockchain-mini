"""
Standalone demo: create wallets, send transactions, mine blocks, verify the chain.

Run:
    python app/demo.py
"""

from blockchain import Blockchain, Transaction, Wallet


def main():
    print("=== Mini Blockchain Demo ===\n")

    chain = Blockchain(difficulty=4, mining_reward=10.0)

    alice = Wallet()
    bob = Wallet()
    print(f"Alice's address: {alice.address}")
    print(f"Bob's address:   {bob.address}\n")

    print("Mining initial block to reward Alice...")
    chain.mine_pending_transactions(alice.address)
    print(f"Alice's balance: {chain.get_balance(alice.address)}\n")

    print("Alice sends 4 coins to Bob...")
    tx = Transaction(sender=alice.address, recipient=bob.address, amount=4)
    tx.sign_transaction(alice)
    chain.add_transaction(tx)

    print("Mining block to confirm the transaction (miner: Bob)...")
    chain.mine_pending_transactions(bob.address)

    print(f"\nAlice's balance: {chain.get_balance(alice.address)}")
    print(f"Bob's balance:   {chain.get_balance(bob.address)}")

    print(f"\nChain length: {len(chain.chain)}")
    print(f"Chain valid?  {chain.is_chain_valid()}")

    print("\n--- Tampering test ---")
    chain.chain[1].transactions[0]["amount"] = 999999
    print(f"Chain valid after tampering with block 1? {chain.is_chain_valid()}")


if __name__ == "__main__":
    main()
