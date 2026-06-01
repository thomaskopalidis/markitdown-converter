#!/usr/bin/env python3
"""
MarkItDown Web Server
Τρέξε: python server.py
Άνοιξε: http://localhost:5000
"""

import os
import tempfile
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from markitdown import MarkItDown

app = Flask(__name__, static_folder=".")
CORS(app)

md_converter = MarkItDown()

ALLOWED_EXTENSIONS = {
    "pdf", "doc", "docx", "ppt", "pptx", "xls", "xlsx",
    "csv", "json", "xml", "html", "htm", "txt", "md",
    "jpg", "jpeg", "png", "gif", "webp",
    "mp3", "wav",
    "zip", "epub", "odt", "rtf"
}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/convert", methods=["POST"])
def convert():
    if "file" not in request.files:
        return jsonify({"error": "Δεν βρέθηκε αρχείο"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Δεν επιλέχθηκε αρχείο"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": f"Μη υποστηριζόμενος τύπος αρχείου"}), 400

    suffix = "." + file.filename.rsplit(".", 1)[1].lower()

    try:
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
            file.save(tmp.name)
            tmp_path = tmp.name

        result = md_converter.convert(tmp_path)
        markdown_text = result.text_content

        os.unlink(tmp_path)

        return jsonify({
            "markdown": markdown_text,
            "chars": len(markdown_text),
            "words": len(markdown_text.split()),
            "lines": markdown_text.count("\n") + 1,
        })

    except Exception as e:
        if "tmp_path" in locals() and os.path.exists(tmp_path):
            os.unlink(tmp_path)
        return jsonify({"error": f"Σφάλμα μετατροπής: {str(e)}"}), 500

if __name__ == "__main__":
    print("=" * 50)
    print("  MarkItDown Server")
    print("  http://localhost:5000")
    print("=" * 50)
    app.run(debug=False, host="0.0.0.0", port=5000)
