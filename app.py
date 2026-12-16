from flask import Flask, render_template_string, request
from cipher import NAME_KEY, decrypt, encrypt, normalize_text

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ghaisani Shift-Tag Cipher</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --card-2: #0f172a;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-2: #818cf8;
      --border: #334155;
      --success: #34d399;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      background: radial-gradient(circle at top right, #1e293b 0%, var(--bg) 55%);
      color: var(--text);
      min-height: 100vh;
      padding: 36px 16px;
    }

    .container {
      max-width: 720px;
      margin: 0 auto;
    }

    .card {
      background: rgba(30, 41, 59, 0.92);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 28px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
    }

    .header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      margin-bottom: 18px;
    }

    h1 {
      margin: 0;
      font-size: 1.55rem;
      letter-spacing: -0.02em;
    }

    .subtitle {
      margin: 6px 0 0;
      color: var(--muted);
      font-size: 0.92rem;
    }

    .badge {
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent);
      border: 1px solid rgba(56, 189, 248, 0.35);
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
      white-space: nowrap;
    }

    .meta-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 20px;
      font-size: 0.82rem;
      color: var(--muted);
    }

    .meta-pill {
      background: var(--card-2);
      border: 1px solid var(--border);
      padding: 6px 10px;
      border-radius: 8px;
    }

    .meta-pill strong {
      color: var(--text);
    }

    label {
      display: block;
      font-size: 0.88rem;
      font-weight: 600;
      margin-bottom: 6px;
      color: #e2e8f0;
    }

    input[type="number"], textarea {
      width: 100%;
      background: var(--card-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 13px;
      font-size: 0.95rem;
      font-family: inherit;
      margin-bottom: 16px;
      transition: border-color 0.2s, box-shadow 0.2s;
    }

    input[type="number"]:focus, textarea:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18);
    }

    textarea {
      resize: vertical;
      min-height: 96px;
    }

    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }

    button {
      border: none;
      border-radius: 10px;
      padding: 11px 18px;
      font-size: 0.92rem;
      font-weight: 600;
      cursor: pointer;
      transition: transform 0.12s, opacity 0.15s;
    }

    button:active {
      transform: scale(0.98);
    }

    .btn-encrypt {
      background: linear-gradient(135deg, var(--accent), var(--accent-2));
      color: #09111e;
    }

    .btn-decrypt {
      background: #334155;
      color: var(--text);
      border: 1px solid #475569;
    }

    .btn-ghost {
      background: transparent;
      color: var(--muted);
      border: 1px solid var(--border);
    }

    .btn-copy {
      background: rgba(52, 211, 153, 0.14);
      color: var(--success);
      border: 1px solid rgba(52, 211, 153, 0.35);
      padding: 6px 12px;
      font-size: 0.8rem;
      border-radius: 8px;
    }

    .result-box {
      margin-top: 22px;
      background: var(--card-2);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }

    .result-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }

    .result-title {
      font-size: 0.85rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--accent);
    }

    .row {
      margin-bottom: 12px;
    }

    .row:last-child {
      margin-bottom: 0;
    }

    .row-label {
      font-size: 0.8rem;
      color: var(--muted);
      margin-bottom: 4px;
    }

    .mono {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.92rem;
      line-height: 1.5;
      word-break: break-word;
      background: rgba(30, 41, 59, 0.65);
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid rgba(51, 65, 85, 0.7);
    }

    .copied-note {
      font-size: 0.78rem;
      color: var(--success);
      margin-left: 8px;
      display: none;
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <div class="header">
        <div>
          <h1>Ghaisani Shift-Tag Cipher</h1>
          <p class="subtitle">Substitusi angka tergeser (mod 26) + tag huruf identitas nama</p>
        </div>
        <span class="badge">Custom Symmetric Cipher</span>
      </div>

      <div class="meta-bar">
        <div class="meta-pill">Format: <strong>[01-26][Tag]</strong> dipisah <strong>-</strong></div>
        <div class="meta-pill">Name Tag: <strong>{{ name_key }}</strong></div>
      </div>

      <form method="post">
        <label for="key">Key Pergeseran (Angka)</label>
        <input id="key" type="number" name="key" value="{{ key }}" required>

        <label for="teks">Input Teks (Plaintext atau Ciphertext)</label>
        <textarea id="teks" name="teks" placeholder="Contoh plaintext: mie sukses isi dua rasa rendang&#10;Contoh ciphertext: 23G-08H-22A" required>{{ teks }}</textarea>

        <div class="actions">
          <button type="submit" name="aksi" value="encrypt" class="btn-encrypt">Encrypt</button>
          <button type="submit" name="aksi" value="decrypt" class="btn-decrypt">Decrypt</button>
          <button type="button" class="btn-ghost" onclick="fillSample()">Isi Contoh</button>
        </div>
      </form>

      {% if hasil is not none %}
      <div class="result-box">
        <div class="result-header">
          <span class="result-title">Hasil {{ mode_label }}</span>
          <div>
            <button type="button" class="btn-copy" onclick="copyResult()">Salin Hasil</button>
            <span id="copiedNote" class="copied-note">Tersalin!</span>
          </div>
        </div>

        {% if norm is not none %}
        <div class="row">
          <div class="row-label">Normalisasi (A-Z)</div>
          <div class="mono">{{ norm }}</div>
        </div>
        {% endif %}

        <div class="row">
          <div class="row-label">Output</div>
          <div id="outputText" class="mono">{{ hasil }}</div>
        </div>
      </div>
      {% endif %}
    </div>
  </div>

  <script>
    function fillSample() {
      document.getElementById("key").value = 3;
      document.getElementById("teks").value = "mie sukses isi dua rasa rendang";
    }

    function copyResult() {
      const el = document.getElementById("outputText");
      if (!el) return;
      navigator.clipboard.writeText(el.innerText).then(() => {
        const note = document.getElementById("copiedNote");
        note.style.display = "inline";
        setTimeout(() => { note.style.display = "none"; }, 1800);
      });
    }
  </script>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    teks = ""
    key = 3
    hasil = None
    norm = None
    mode_label = ""

    if request.method == "POST":
        teks = request.form.get("teks", "")
        key = int(request.form.get("key", "3") or "3")
        aksi = request.form.get("aksi", "")

        if aksi == "encrypt":
            mode_label = "Enkripsi"
            norm = normalize_text(teks)
            hasil = encrypt(teks, key)
        elif aksi == "decrypt":
            mode_label = "Dekripsi"
            hasil = decrypt(teks, key)

    return render_template_string(
        HTML,
        teks=teks,
        key=key,
        hasil=hasil,
        norm=norm,
        mode_label=mode_label,
        name_key=NAME_KEY,
    )


if __name__ == "__main__":
    app.run(debug=True)