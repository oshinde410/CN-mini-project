from flask import Flask, request, jsonify, send_file, render_template
import os
from utils.hash import generate_hash
from utils.file_split import split_file
from utils.file_merge import merge_chunks
from utils.metadata import load_metadata, save_metadata
import random
import shutil

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
CACHE_FOLDER = "cache"
NODES = ["nodes/node1/", "nodes/node2/", "nodes/node3/"]

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CACHE_FOLDER, exist_ok=True)
for node in NODES:
    os.makedirs(node, exist_ok=True)

# ================= HOME =================
@app.route("/")
def home():
    return render_template("index.html")

# ================= UPLOAD =================
@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    file_hash = generate_hash(path)
    chunks = split_file(path)

    locations = []
    for chunk in chunks:
        node = random.choice(NODES)
        shutil.move(chunk, node + chunk)
        locations.append({"chunk": chunk, "node": node})

    data = load_metadata()
    data[file_hash] = {
        "filename": file.filename,
        "chunks": locations,
        "owner": "user1",
        "shared": []
    }
    save_metadata(data)

    return jsonify({"message": "Uploaded", "hash": file_hash})

# ================= DOWNLOAD =================
@app.route("/download/<file_hash>")
def download(file_hash):
    data = load_metadata()

    if file_hash not in data:
        return "File not found"

    file_info = data[file_hash]
    output = os.path.join(CACHE_FOLDER, file_info["filename"])

    # caching
    if os.path.exists(output):
        return send_file(output, as_attachment=True)

    paths = []
    for c in file_info["chunks"]:
        paths.append(c["node"] + c["chunk"])

    merge_chunks(paths, output)
    return send_file(output, as_attachment=True)

# ================= SEARCH =================
@app.route("/search")
def search():
    query = request.args.get("q")
    data = load_metadata()
    results = []

    for h, info in data.items():
        if query.lower() in info["filename"].lower():
            results.append({"hash": h, "name": info["filename"]})

    return jsonify(results)

# ================= SHARE =================
@app.route("/share", methods=["POST"])
def share():
    file_hash = request.json["hash"]
    user = request.json["user"]

    data = load_metadata()
    data[file_hash]["shared"].append(user)
    save_metadata(data)

    return jsonify({"message": "File shared"})

if __name__ == "__main__":
    app.run(debug=True)

# p2p-file-storage/
# │
# ├── app.py
# ├── metadata.json
# ├── requirements.txt
# ├── README.md
# │
# ├── templates/
# │   └── index.html
# │
# ├── static/
# │   ├── css/
# │   │   └── style.css
# │   ├── js/
# │   │   └── script.js
# │   └── images/
# │
# ├── uploads/              # temporary uploaded files
# │
# ├── cache/                # merged downloaded files (for caching)
# │
# ├── nodes/                # simulated P2P nodes
# │   ├── node1/
# │   ├── node2/
# │   ├── node3/
# │
# └── utils/                # helper modules (optional but recommended)
#     ├── file_split.py
#     ├── file_merge.py
#     ├── hash.py
#     ├── metadata.py
#     └── security.py