#!/usr/bin/env python3

from flask import Flask, request, jsonify

app = Flask(__name__)

# Designed in-memory storage, working on implementating SQLite later.
aliens = []

# Health Check Endpoint
@app.route("/healthcheck", methods=["GET"])
def healthcheck():
    return jsonify({"status": "ok"}), 200

# Add Aliens to database Endpoint
@app.route("/api/aliens", methods=["POST"])
def createAliens():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Expected an array of aliens."}), 400

    for alien in data:
        aliens.append(alien)

    return jsonify({"message": f"Added {len(data)} aliens"}), 201

# Get Aliens with applied filters Endpoint
@app.route("/api/aliens", methods=["GET"])
def getAliens():
    filtered = aliens

    # Apply filters
    spd_lte = request.args.get("spd_lte", type=int)
    spd_gte = request.args.get("spd_gte", type=int)
    atk_lte = request.args.get("atk_lte", type=int)
    atk_gte = request.args.get("atk_gte", type=int)
    hp_lte = request.args.get("hp_lte", type=int)
    hp_gte = request.args.get("hp_gte", type=int)
    type_filter = request.args.get("type")

    if spd_lte is not None:
        filtered = [a for a in filtered if a.get("spd", 0) <= spd_lte]
    if spd_gte is not None:
        filtered = [a for a in filtered if a.get("spd", 0) >= spd_gte]
    if atk_lte is not None:
        filtered = [a for a in filtered if a.get("atk", 0) <= atk_lte]
    if atk_gte is not None:
        filtered = [a for a in filtered if a.get("atk", 0) >= atk_gte]
    if hp_lte is not None:
        filtered = [a for a in filtered if a.get("hp", 0) <= hp_lte]
    if hp_gte is not None:
        filtered = [a for a in filtered if a.get("hp", 0) >= hp_gte]
    if type_filter is not None:
        filtered = [a for a in filtered if a.get("type") == type_filter]

    return jsonify(filtered), 200

# Delete Aliens Endpoint
@app.route("/api/aliens", methods=["DELETE"])
def delete_aliens():
    aliens.clear()
    return jsonify({"message": "All aliens deleted"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
