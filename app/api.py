"""
Flask API for interacting with the blockchain over HTTP.

Run:
    python app/api.py

Then explore endpoints with curl / Postman / the included demo.py script.
"""

from flask import Flask, jsonify, request

from blockchain import Blockchain, Transaction, Wallet

app = Flask(__name__)

# In-memory blockchain instance (resets on restart) + a demo "network" wallet
blockchain = Blockchain(difficulty=4, mining_reward=10.0)
wallets: dict[str, Wallet] = {}  # address -> Wallet (demo only; keep keys client-side in real apps)


@app.route("/wallet/new", methods=["POST"])
def new_wallet():
    w = Wallet()
    wallets[w.address] = w
    return jsonify({"address": w.address, "public_key": w.public_key}), 201


@app.route("/chain", methods=["GET"])
def get_chain():
    return jsonify({"length": len(blockchain.chain), "chain": blockchain.to_dict()}), 200


@app.route("/chain/validate", methods=["GET"])
def validate_chain():
    return jsonify({"valid": blockchain.is_chain_valid()}), 200


@app.route("/transactions/new", methods=["POST"])
def new_transaction():
    data = request.get_json(force=True)
    required = {"sender", "recipient", "amount"}
    if not required.issubset(data):
        return jsonify({"error": f"Missing fields, required: {required}"}), 400

    sender_wallet = wallets.get(data["sender"])
    if sender_wallet is None:
        return jsonify({"error": "Unknown sender wallet. Create one via /wallet/new first."}), 400

    tx = Transaction(sender=data["sender"], recipient=data["recipient"], amount=data["amount"])
    tx.sign_transaction(sender_wallet)

    try:
        blockchain.add_transaction(tx)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify({"message": "Transaction added to pending pool", "transaction": tx.to_dict()}), 201


@app.route("/transactions/pending", methods=["GET"])
def pending_transactions():
    return jsonify([tx.to_dict() for tx in blockchain.pending_transactions]), 200


@app.route("/mine", methods=["POST"])
def mine():
    data = request.get_json(silent=True) or {}
    miner_address = data.get("miner_address", "anonymous-miner")
    block = blockchain.mine_pending_transactions(miner_address)
    return jsonify({"message": "New block mined", "block": {
        "index": block.index,
        "hash": block.hash,
        "nonce": block.nonce,
        "transactions": block.transactions,
    }}), 200


@app.route("/balance/<address>", methods=["GET"])
def balance(address: str):
    return jsonify({"address": address, "balance": blockchain.get_balance(address)}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
