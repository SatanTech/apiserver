from flask import Flask, request, jsonify
import subprocess
import json
import re

app = Flask(__name__)

# Fungsi untuk membersihkan output Bash agar menjadi JSON murni
def clean_json_output(output):
    try:
        # Mencari teks di antara { dan } secara akurat
        match = re.search(r'(\{.*\})', output, re.DOTALL)
        if match:
            json_str = match.group(1)
            # Validasi apakah benar-benar bisa di-load sebagai JSON
            data = json.loads(json_str)
            return data
        return None
    except:
        return None

@app.route('/create-ssh', methods=['GET'])
def create_ssh():
    username = request.args.get('username')
    password = request.args.get('password')
    limitip = request.args.get('limitip') or request.args.get('iplimit')
    expiry = request.args.get('exp') or request.args.get('expiry')

    if not all([username, password, limitip, expiry]):
        return jsonify({"status": "failed", "message": "Parameter tidak lengkap"}), 400

    cmd = f"add-ssh {username} {password} {limitip} {expiry}"
    output = subprocess.getoutput(cmd)
    
    data = clean_json_output(output)
    if data:
        return jsonify(data), 200
    else:
        return jsonify({"status": "error", "message": "Script gagal menghasilkan JSON", "raw": output}), 500

@app.route('/create-vmess', methods=['GET'])
def create_vmess():
    user = request.args.get('username')
    quota = request.args.get('quota') or "0"
    limitip = request.args.get('limitip') or "0"
    exp = request.args.get('exp')

    if not all([user, exp]):
        return jsonify({"status": "failed", "message": "Parameter wajib diisi"}), 400

    cmd = f"add-vme {user} {quota} {limitip} {exp}"
    output = subprocess.getoutput(cmd)
    
    data = clean_json_output(output)
    if data:
        return jsonify(data), 200
    else:
        return jsonify({"status": "error", "message": "Gagal generate link", "raw": output}), 500

@app.route('/create-vless', methods=['GET'])
def create_vless():
    user = request.args.get('username')
    quota = request.args.get('quota') or "0"
    limitip = request.args.get('limitip') or "0"
    exp = request.args.get('exp')

    if not all([user, exp]):
        return jsonify({"status": "failed", "message": "Parameter wajib diisi"}), 400

    cmd = f"add-vle {user} {quota} {limitip} {exp}"
    output = subprocess.getoutput(cmd)
    
    data = clean_json_output(output)
    if data:
        return jsonify(data), 200
    else:
        return jsonify({"status": "error", "message": "Gagal generate link", "raw": output}), 500

@app.route('/create-trojan', methods=['GET'])
def create_trojan():
    user = request.args.get('username')
    quota = request.args.get('quota') or "0"
    limitip = request.args.get('limitip') or "0"
    exp = request.args.get('exp')

    if not all([user, exp]):
        return jsonify({"status": "failed", "message": "Parameter wajib diisi"}), 400

    cmd = f"add-tro {user} {quota} {limitip} {exp}"
    output = subprocess.getoutput(cmd)
    
    data = clean_json_output(output)
    if data:
        return jsonify(data), 200
    else:
        return jsonify({"status": "error", "message": "Gagal generate link", "raw": output}), 500

@app.route('/create-zi', methods=['GET'])
def create_zi():
    user = request.args.get('username')
    password = request.args.get('password')
    exp = request.args.get('exp')

    if not user:
        return jsonify({"status": "failed", "message": "Username wajib diisi"}), 400

    try:
        # Menjalankan script add-zi dengan argumen
        cmd = f"add-zi {user} {password} {exp}"
        output = subprocess.getoutput(cmd)
        
        # Bersihkan JSON dari output bash
        data = clean_json_output(output)
        if data:
            return jsonify(data), 200
        else:
            return jsonify({"status": "error", "message": "Gagal generate akun", "raw": output}), 500
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=1000)

