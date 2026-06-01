# MarkItDown Web App

Μετατροπέας αρχείων σε Markdown, powered by [microsoft/markitdown](https://github.com/microsoft/markitdown).

## Εγκατάσταση & Εκκίνηση

### 1. Εγκατάσταση dependencies

```bash
pip install -r requirements.txt
```

Ή απευθείας:

```bash
pip install "markitdown[all]" flask flask-cors
```

### 2. Εκκίνηση server

```bash
python server.py
```

### 3. Άνοιξε στον browser

```
http://localhost:5000
```

## Υποστηριζόμενα format

| Κατηγορία | Format |
|-----------|--------|
| Έγγραφα | PDF, Word (.doc, .docx), ODT, RTF |
| Παρουσιάσεις | PowerPoint (.ppt, .pptx) |
| Υπολογιστικά φύλλα | Excel (.xls, .xlsx), CSV |
| Δεδομένα | JSON, XML |
| Web | HTML, HTM |
| Εικόνες | JPG, PNG, GIF, WebP (με OCR metadata) |
| Audio | MP3, WAV (με metadata & transcription) |
| Αρχεία | ZIP (επεξεργάζεται τα περιεχόμενα) |
| eBooks | EPub |
| Κείμενο | TXT, MD |

## Δομή project

```
markitdown-app/
├── server.py        ← Python Flask backend
├── index.html       ← Frontend UI
├── requirements.txt ← Python dependencies
└── README.md
```
