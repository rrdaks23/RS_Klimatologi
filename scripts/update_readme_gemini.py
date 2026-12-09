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

CUSTOM_CSS = """/* Custom Stylesheet — Tema Iklim, Klimatologi & Observasi Satelit */
:root {
  --bg-space: #050b18;
  --bg-card: rgba(11, 22, 44, 0.82);
  --border-orbital: rgba(56, 189, 248, 0.22);
  --accent-satellite: #38bdf8;
  --accent-biosphere: #10b981;
  --accent-thermal: #f59e0b;
  --text-main: #f8fafc;
  --text-muted: #94a3b8;
}

html {
  scroll-behavior: smooth;
  background-color: var(--bg-space);
  color: var(--text-main);
}

/* Latar belakang grid koordinat lintang-bujur spasial */
.spatial-grid-bg {
  background-image:
    linear-gradient(to right, rgba(56, 189, 248, 0.06) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(56, 189, 248, 0.06) 1px, transparent 1px);
  background-size: 40px 40px;
}

/* Efek atmosfer bumi dan cahaya orbital di Hero */
.climate-atmosphere-hero {
  background:
    radial-gradient(ellipse at 85% 20%, rgba(56, 189, 248, 0.22), transparent 55%),
    radial-gradient(ellipse at 15% 85%, rgba(16, 185, 129, 0.16), transparent 50%),
    radial-gradient(circle at 50% 120%, rgba(245, 158, 11, 0.10), transparent 45%);
  border-bottom: 1px solid var(--border-orbital);
}

/* Kartu kaca bergaya terminal stasiun bumi / satelit */
.glass-card {
  background: var(--bg-card);
  backdrop-filter: blur(14px);
  border: 1px solid var(--border-orbital);
  transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
}

.glass-card:hover {
  transform: translateY(-4px);
  border-color: var(--accent-satellite);
  box-shadow: 0 12px 30px -6px rgba(56, 189, 248, 0.2);
}

/* Animasi satelit melayang & gelombang pemindaian sensor */
@keyframes satelliteFloat {
  0%, 100% { transform: translateY(0px) rotate(-6deg); }
  50% { transform: translateY(-10px) rotate(-2deg); }
}

@keyframes radarPulse {
  0% { opacity: 0.75; transform: scale(0.92); }
  50% { opacity: 0.25; transform: scale(1.06); }
  100% { opacity: 0.75; transform: scale(0.92); }
}

.satellite-float {
  animation: satelliteFloat 6s ease-in-out infinite;
}

.radar-scan-wave {
  animation: radarPulse 3.5s ease-in-out infinite;
  transform-origin: center;
}

/* Garis penanda kelompok skrip dengan gradasi iklim (biru hujan -> hijau vegetasi -> oranye termal) */
.script-group-section {
  border-left: 4px solid transparent;
  border-image: linear-gradient(to bottom, #38bdf8, #10b981, #f59e0b) 1;
  padding-left: 1.25rem;
}

.asset-preview-img {
  width: 100%;
  height: 240px;
  object-fit: contain;
  background-color: #071022;
  border-radius: 0.5rem;
  cursor: zoom-in;
  transition: transform 0.2s ease;
}

.asset-preview-img:hover {
  transform: scale(1.02);
}

/* Badge spektral / parameter iklim */
.climate-pill {
  background: rgba(56, 189, 248, 0.12);
  border: 1px solid rgba(56, 189, 248, 0.3);
  color: #7dd3fc;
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
1. Header terpusat (`<div align="center">`), judul **Remote Sensing & Klimatologi (`{REPO_NAME}`)**, deskripsi singkat observasi satelit & pemodelan iklim, badge Python, Google Earth Engine, Jupyter, serta tombol **Live Web Dashboard**: `[![Web Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0EA5E9?style=for-the-badge&logo=githubpages&logoColor=white)]({PAGES_URL})`.
2. Diagram Mermaid (`graph LR`) alur kerja akuisisi citra satelit & data iklim hingga pemodelan.
3. Tabel **Daftar Modul & Notebook** (Nomor, Nama file + link `github_url`, Ringkasan analisis & sensor satelit/dataset iklim seperti CHIRPS, ERA5, Sentinel, Landsat, MODIS, tombol `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`).
4. Jika ada item bertipe `"image"` di dalam `manifest_context`, tampilkan pratinjau hasil per sub-bagian nama skrip menggunakan `![caption](readme_path)` di bagian **Galeri Hasil Analisis**.
5. Bagian **Cara Penggunaan** dan kredit **Harun Al Rasyid (@{REPO_OWNER})**.

---
ATURAN 2 — UNTUK `"index_html"` (`docs/index.html` untuk GitHub Pages dengan **Tema Iklim, Klimatologi & Observasi Satelit**):
1. File HTML5 lengkap (`<!DOCTYPE html>`) yang wajib memuat `<link rel="stylesheet" href="style.css">` di dalam `<head>` bersama **Tailwind CSS CDN** (`https://cdn.tailwindcss.com`) dan **Chart.js CDN** (`https://cdn.jsdelivr.net/npm/chart.js`).
2. Terapkan class `spatial-grid-bg` pada `<body>` agar seluruh halaman memiliki nuansa peta koordinat spasial.
3. Gunakan seluruh class tema iklim & satelit dari `style.css`: `climate-atmosphere-hero`, `glass-card`, `satellite-float`, `radar-scan-wave`, `script-group-section`, `asset-preview-img`, dan `climate-pill`.
4. **Hero Section (`climate-atmosphere-hero`):**
   - Tampilkan judul **RS_Klimatologi — Earth Observation & Climate Analytics**, subjudul mengenai pemantauan atmosfer, hidrometeorologi, suhu permukaan, dan dinamika iklim berbasis penginderaan jauh satelit.
   - **Wajib sertakan ilustrasi SVG Satelit Observasi Bumi custom yang detail** di sisi kanan Hero menggunakan class `satellite-float` (lengkap dengan badan satelit, dua sayap panel surya biru ber-grid, antena parabola, lengkungan horizon atmosfer bumi, dan gelombang sinyal pemindaian dengan class `radar-scan-wave`).
   - Sertakan tombol menuju GitHub repository (`https://github.com/{REPO_OWNER}/{REPO_NAME}`) serta 3 kartu telemetri ringkas (Jumlah Modul Notebook, Jumlah Folder Skrip Aset, dan Total Visualisasi Spasial).
5. **Interactive Module Explorer:**
   - Pencarian real-time dan tombol filter domain iklim/penginderaan jauh (misalnya: Semua, Presipitasi & Hidrologi, Suhu & Termal, Vegetasi & Karbon, Atmosfer & Reanalisis) untuk **SEMUA** notebook.
   - Setiap kartu modul menampilkan badge sensor/dataset dengan class `climate-pill`, ringkasan metode, tombol **Lihat Kode (GitHub)** (`github_url`), dan **Buka di Google Colab** (`colab_url`).
6. **Galeri Hasil Eksekusi Dikelompokkan Berdasarkan Folder Skrip `.ipynb`:**
   - Tombol tab filter berdasarkan nama folder skrip (`asset_folder` / `notebook`) agar pengguna bisa memilih "Semua Skrip" atau melihat output spesifik dari satu skrip `.ipynb` saja.
   - Tiap grup skrip dibungkus kontainer `script-group-section` dengan header nama notebook (`notebook`) dan path foldernya (`docs/assets/<asset_folder>/`).
   - Untuk tipe `"image"`, render `<img src="web_path" alt="caption" class="asset-preview-img">` lengkap dengan nama file (`filename`) dan modal lightbox saat diklik agar citra/grafik bisa diperbesar.
   - Untuk tipe `"map"`, render `<iframe src="web_path" class="w-full h-96 rounded-lg border border-sky-800/50"></iframe>`.
   - Jika `total_assets == 0`, tampilkan kotak informasi bergaya telemetri bahwa folder `docs/assets/<asset_folder>/` siap menampung hasil citra/grafik.
7. **Grafik Ringkasan Sensor & Parameter Iklim (Chart.js)** (misalnya distribusi penggunaan sensor satelit/data klimatologi seperti CHIRPS, ERA5-Land, Sentinel-2, Landsat, MODIS) dan **Footer** dengan ikon satelit mini serta kredit **Harun Al Rasyid (`@{REPO_OWNER}`)**.
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Menghasilkan README.md & docs/index.html bertema Iklim & Satelit dengan model: {model_id}...")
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

    # 2. Tulis file stylesheet eksternal docs/style.css bertema Iklim & Satelit
    (docs_dir / "style.css").write_text(CUSTOM_CSS.strip() + "\n", encoding="utf-8")
    print("docs/style.css bertema Iklim & Satelit berhasil dibuat.")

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
