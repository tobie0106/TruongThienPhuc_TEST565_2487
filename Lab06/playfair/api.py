from flask import Flask, request, jsonify
from cipher.playfair import PlayFairCipher
app = Flask(__name__)

playfair_cipher = PlayFairCipher()



@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():

    data = request.get_json()
    key = data.get("key")

    playfair_matrix = playfair_cipher.create_key(key)

    return jsonify({
        "playfair_matrix": playfair_matrix
    })


@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():

    data = request.get_json()

    plain_text = data.get("plain_text")
    key = data.get("key")

    playfair_matrix = playfair_cipher.create_key(key)

    encrypted_text = playfair_cipher.playfair_encrypt(
        plain_text,
        playfair_matrix
    )

    return jsonify({
        "encrypted_text": encrypted_text
    })


@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():

    data = request.get_json()

    cipher_text = data.get("cipher_text")
    key = data.get("key")

    playfair_matrix = playfair_cipher.create_key(key)

    decrypted_text = playfair_cipher.playfair_decrypt(
        cipher_text,
        playfair_matrix
    )

    return jsonify({
        "decrypted_text": decrypted_text
    })


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)