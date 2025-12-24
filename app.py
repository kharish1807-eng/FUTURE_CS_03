from flask import Flask, request, send_file, render_template
import os
from encryption import encrypt_file, decrypt_file

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        data = file.read()
        encrypted_data = encrypt_file(data)

        with open(os.path.join(UPLOAD_FOLDER, file.filename), "wb") as f:
            f.write(encrypted_data)

        return "File uploaded and encrypted successfully"

    return render_template("index.html")

@app.route("/download/<filename>")
def download(filename):
    with open(os.path.join(UPLOAD_FOLDER, filename), "rb") as f:
        encrypted_data = f.read()

    decrypted_data = decrypt_file(encrypted_data)

    filepath = f"uploads/decrypted_{filename}"
    with open(filepath, "wb") as f:
        f.write(decrypted_data)

    return send_file(filepath, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
