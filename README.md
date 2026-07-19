# ⛓️ Mini Blockchain (Python + Flask)

A from-scratch Proof-of-Work blockchain you can run, mine, and poke at through a REST API.
Great for understanding what actually happens under the hood of Bitcoin-style chains.

## Features
- Block hashing (SHA-256) & Proof-of-Work mining with adjustable difficulty
- Chain validation / tamper detection
- Wallets with real RSA digital signatures (via `pycryptodome`)
- Pending transaction pool + mining rewards
- REST API (Flask) to create wallets, send transactions, mine, and check balances
- Unit tests (pytest)

## Project structure
```
blockchain-mini/
├── app/
│   ├── blockchain.py   # core chain, block, transaction, wallet logic
│   ├── api.py          # Flask REST API
│   └── demo.py         # standalone CLI walkthrough (no server needed)
├── tests/
│   └── test_blockchain.py
├── .vscode/
│   └── launch.json      # one-click run/debug configs
└── requirements.txt
```

## Setup

```bash
cd blockchain-mini
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run the CLI demo (fastest way to see it work)
```bash
python app/demo.py
```
This creates two wallets, mines a block, sends a signed transaction, mines it in,
prints balances, validates the chain, then tampers with a block to show validation failing.

## Run the API
```bash
python app/api.py
```
Server starts at `http://localhost:5000`. Try it with curl:

```bash
# 1. Create a wallet
curl -X POST http://localhost:5000/wallet/new

# 2. Create another wallet (save both addresses)
curl -X POST http://localhost:5000/wallet/new

# 3. Mine a block to fund wallet A (mining reward)
curl -X POST http://localhost:5000/mine -H "Content-Type: application/json" \
  -d '{"miner_address": "<WALLET_A_ADDRESS>"}'

# 4. Send coins from A to B
curl -X POST http://localhost:5000/transactions/new -H "Content-Type: application/json" \
  -d '{"sender": "<WALLET_A_ADDRESS>", "recipient": "<WALLET_B_ADDRESS>", "amount": 3}'

# 5. Mine the pending transaction
curl -X POST http://localhost:5000/mine -H "Content-Type: application/json" \
  -d '{"miner_address": "<WALLET_B_ADDRESS>"}'

# 6. Check balances
curl http://localhost:5000/balance/<WALLET_A_ADDRESS>

# 7. View the full chain & validate it
curl http://localhost:5000/chain
curl http://localhost:5000/chain/validate
```

## Run tests
```bash
pytest tests/ -v
```

## Ideas to extend
- Persist the chain to disk / SQLite instead of memory
- Add a P2P layer so multiple nodes can sync chains (longest-chain rule)
- Add a simple UTXO or account-balance consensus check before accepting transactions
- Build a small React/HTML frontend that talks to the API
- Lower difficulty for faster mining while experimenting (`Blockchain(difficulty=2)`)

## Opening in VS Code
1. Unzip and open the `blockchain-mini` folder in VS Code.
2. Select the `venv` Python interpreter (Ctrl/Cmd+Shift+P → "Python: Select Interpreter").
3. Use the Run & Debug panel — two configs are pre-set: **Run: Blockchain Demo** and **Run: Flask API**.
