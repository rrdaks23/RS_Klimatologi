import os
import sys
import json
from pathlib import Path
from urllib.parse import quote
from google import genai
from google.genai import types

REPO_OWNER = "rrdaks23"
REPO_NAME = "RS_Klimatologi"
BRANCH = "main"
PAGES_URL = f"https://{REPO_OWNER}.github.io/{REPO_NAME}/"

api_key = os.environ.get("GEMINI_API_KEY", "").strip()
if not api_key:
    print("ERROR: GEMINI_API_KEY kosong atau belum ditambahkan di Settings - Secrets - Actions!")
    sys.exit(1)

client = genai.Client(api_key=api_key)

CANDIDATE_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.0-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]

CUSTOM_CSS = """/* Custom Stylesheet for RS_Klimatologi GitHub Pages */
:root {
  --bg-primary: #0b1120;
  --bg-card: #111827;
  --border-subtle: #1e293b;
  --accent-cyan: #06b6d4;
  --accent-emerald: #10b981;
  --text-main: #f1f5f9;
  --text-muted: #94a3b8;
}

html {
  scroll-behavior: smooth;
  background-color: var(--bg-primary);
  color: var(--text-main);
}

.glass-card {
  background: rgba(17, 24, 39, 0.85);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border-subtle);
  transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}

.glass-card:hover {
  transform: translateY(-3px);
  border-color: var(--accent-cyan);
  box-shadow: 0 10px 25px -5px rgba(6, 182, 212, 0.15);
}

.hero-gradient {
  background: radial-gradient(circle at top right, rgba(6, 182, 212, 0.18), transparent 50%),
              radial-gradient(circle at bottom left, rgba(16, 185, 129, 0.14), transparent 50%);
}

.script-group-section {
  border-left: 3px solid var(--accent-cyan);
  padding-left: 1.25rem;
}

.asset-preview-img {
  width: 100%;
  height: 240px;
  object-fit: contain;
  background-color: #0f172a;
  border-radius: 0.5rem;
  cursor: zoom-in;
  transition: transform 0.2s ease;
}

.asset-preview-img:hover {
  transform: scale(1.02);
}
"""


def extract_root_notebooks():
    notebooks_data = []
    for nb_path in sorted(Path(".").glob("*.ipynb")):
        filename = nb_path.name
        encoded_name = quote(filename)

        github_url = f"https://github.com/{REPO_OWNER}/{REPO_NAME}/blob/{BRANCH}/{encoded_name}"
        colab_url = f"https://colab.research.google.com/github/{REPO_OWNER}/{REPO_NAME}/blob/{BRANCH}/{encoded_name}"

        try:
            raw_nb = json.loads(nb_path.read_text(encoding="utf-8"))
            clean_cells = []
            for cell in raw_nb.get("cells", []):
                ctype = cell.get("cell_type")
                source = "".join(cell.get("source", [])).strip()
                if source and ctype in {"markdown", "code"}:
                    clean_cells.append(f"[{ctype.upper()}]\n{source}")

            full_text = "\n\n".join(clean_cells)
            if len(full_text) > 12000:
                full_text = full_text[:12000] + "\n... [kode dipotong] ..."

            notebooks_data.append({
                "filename": filename,
                "github_url": github_url,
                "colab_url": colab_url,
                "content": full_text,
            })
        except Exception as e:
            print(f"Peringatan: Gagal membaca {filename}: {e}")

    return notebooks_data


def load_grouped_manifest():
    manifest_path = Path("docs/assets/manifest.json")
    if manifest_path.exists():
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    return []


def generate_readme_and_pages(notebooks_data, grouped_manifest):
    nb_context = json.dumps(notebooks_data, ensure_ascii=False, indent=2) if notebooks_data else "[]"
    manifest_context = json.dumps(grouped_manifest, ensure_ascii=False, indent=2) if grouped_manifest else "[]"

    prompt = f"""
Kamu adalah pakar Remote Sensing, Klimatologi, Google Earth Engine, dan WebGIS Frontend Developer.
Hasilkan DUA file dokumentasi berbahasa Indonesia sekaligus dalam format JSON valid (`"readme_md"` dan `"index_html"`) untuk repository `{REPO_OWNER}/{REPO_NAME}`.

Data Jupyter Notebook (`.ipynb`) di root repository:
{nb_context}

Data pengelompokan folder & file aset di dalam `docs/assets/<nama_skrip>/`:
{manifest_context}

URL GitHub Pages aktif: {PAGES_URL}

---
ATURAN 1 — UNTUK `"readme_md"` (`README.md`):
1. Header terpusat (`<div align="center">`), judul **Remote Sensing & Klimatologi (`{REPO_NAME}`)**, deskripsi singkat, badge Python, Google Earth Engine, Jupyter, serta tombol **Live Web Dashboard**: `[![Web Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0EA5E9?style=for-the-badge&logo=githubpages&logoColor=white)]({PAGES_URL})`.
2. Diagram Mermaid (`graph LR`) alur kerja analisis.
3. Tabel **Daftar Modul & Notebook** (Nomor, Nama file + link `github_url`, Ringkasan analisis & dataset, tombol `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`).
4. Jika ada item bertipe `"image"` di dalam `manifest_context`, tampilkan pratinjau hasil per sub-bagian nama skrip menggunakan `![caption](readme_path)` di bagian **Galeri Hasil Analisis**.
5. Bagian **Cara Penggunaan** dan kredit **Harun Al Rasyid (@{REPO_OWNER})**.

---
ATURAN 2 — UNTUK `"index_html"` (`docs/index.html` untuk GitHub Pages):
1. File HTML5 lengkap (`<!DOCTYPE html>`) yang wajib memuat `<link rel="stylesheet" href="style.css">` di dalam `<head>` bersama **Tailwind CSS CDN** (`https://cdn.tailwindcss.com`) dan **Chart.js CDN** (`https://cdn.jsdelivr.net/npm/chart.js`).
2. Gunakan class custom dari `style.css` (`glass-card`, `hero-gradient`, `script-group-section`, `asset-preview-img`).
3. Komponen wajib di dalam halaman web:
   - **Hero Section (`hero-gradient`):** Judul `RS_Klimatologi`, ringkasan penelitian penginderaan jauh & klimatologi, tombol ke GitHub repo, dan kartu metrik (jumlah notebook, jumlah folder aset skrip, total visualisasi hasil).
   - **Interactive Module Explorer:** Pencarian dan filter kategori untuk **SEMUA** notebook dengan tombol **Lihat Kode (GitHub)** (`github_url`) dan **Buka di Google Colab** (`colab_url`).
   - **Galeri Hasil Eksekusi Dikelompokkan Berdasarkan Folder Skrip `.ipynb`:**
     - Buat tombol tab filter berdasarkan nama folder skrip (`asset_folder` / `notebook`) agar pengguna bisa memilih "Semua Skrip" atau melihat output spesifik dari satu skrip `.ipynb` saja.
     - Tampilkan tiap grup skrip menggunakan kontainer `script-group-section` dengan header nama notebook (`notebook`) dan path foldernya (`docs/assets/<asset_folder>/`).
     - Untuk tipe `"image"`, render `<img src="web_path" alt="caption" class="asset-preview-img">` lengkap dengan nama file (`filename`) dan modal lightbox saat diklik agar gambar bisa diperbesar.
     - Untuk tipe `"map"`, render `<iframe src="web_path" class="w-full h-96 rounded-lg border border-slate-700"></iframe>`.
     - Jika sebuah grup notebook memiliki `total_assets == 0`, tampilkan keterangan bahwa folder `docs/assets/<asset_folder>/` sudah siap menampung gambar hasil eksekusi atau upload manual.
   - **Grafik Ringkasan Dataset (Chart.js)** & **Footer** kredit **Harun Al Rasyid (`@{REPO_OWNER}`)**.
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Menghasilkan README.md & docs/index.html dengan model: {model_id}...")
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema={
                        "type": "OBJECT",
                        "properties": {
                            "readme_md": {"type": "STRING"},
                            "index_html": {"type": "STRING"},
                        },
                        "required": ["readme_md", "index_html"],
                    },
                    temperature=0.25,
                ),
            )
            parsed = json.loads(response.text)
            if not parsed.get("index_html", "").strip():
                raise ValueError("Field index_html kosong dari respons Gemini")
            return parsed
        except Exception as e:
            print(f"Model {model_id} gagal: {e}")
            last_error = e

    print(f"ERROR FATAL: Semua model gagal dipanggil. Detail terakhir: {last_error}")
    sys.exit(1)


def main():
    docs_dir = Path("docs")
    docs_dir.mkdir(parents=True, exist_ok=True)

    # 1. Buat file .nojekyll agar GitHub Pages tidak menjalankan Jekyll SCSS converter
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8")
    print("docs/.nojekyll berhasil dibuat.")

    # 2. Tulis file stylesheet eksternal docs/style.css
    (docs_dir / "style.css").write_text(CUSTOM_CSS.strip() + "\n", encoding="utf-8")
    print("docs/style.css berhasil dibuat.")

    # 3. Kumpulkan notebook dan manifest aset yang dikelompokkan per folder skrip
    notebooks = extract_root_notebooks()
    grouped_manifest = load_grouped_manifest()
    print(f"Ditemukan {len(notebooks)} notebook dan {len(grouped_manifest)} grup folder aset.")

    # 4. Generate README.md dan docs/index.html via Gemini
    result = generate_readme_and_pages(notebooks, grouped_manifest)

    Path("README.md").write_text(result["readme_md"].strip() + "\n", encoding="utf-8")
    print("README.md berhasil diperbarui!")

    (docs_dir / "index.html").write_text(result["index_html"].strip() + "\n", encoding="utf-8")
    print(f"docs/index.html berhasil diperbarui! ({len(result['index_html'])} karakter)")


if __name__ == "__main__":
    main()
