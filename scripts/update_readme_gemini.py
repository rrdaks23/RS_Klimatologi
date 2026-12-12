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

CUSTOM_CSS = """/* Custom Stylesheet — Tema Iklim, Klimatologi, Observasi Satelit & Peta Wilayah Kajian */
:root {
  --bg-space: #050b18;
  --bg-card: rgba(11, 22, 44, 0.84);
  --border-orbital: rgba(56, 189, 248, 0.25);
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

.spatial-grid-bg {
  background-image:
    linear-gradient(to right, rgba(56, 189, 248, 0.06) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(56, 189, 248, 0.06) 1px, transparent 1px);
  background-size: 40px 40px;
}

.climate-atmosphere-hero {
  background:
    radial-gradient(ellipse at 85% 20%, rgba(56, 189, 248, 0.22), transparent 55%),
    radial-gradient(ellipse at 15% 85%, rgba(16, 185, 129, 0.16), transparent 50%),
    radial-gradient(circle at 50% 120%, rgba(245, 158, 11, 0.10), transparent 45%);
  border-bottom: 1px solid var(--border-orbital);
}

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

@keyframes satelliteFloat {
  0%, 100% { transform: translateY(0px) rotate(-6deg); }
  50% { transform: translateY(-10px) rotate(-2deg); }
}

@keyframes radarPulse {
  0% { opacity: 0.75; transform: scale(0.92); }
  50% { opacity: 0.25; transform: scale(1.06); }
  100% { opacity: 0.75; transform: scale(0.92); }
}

@keyframes orbitSpin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.satellite-float {
  animation: satelliteFloat 6s ease-in-out infinite;
}

.radar-scan-wave {
  animation: radarPulse 3.5s ease-in-out infinite;
  transform-origin: center;
}

.orbit-ring-spin {
  animation: orbitSpin 28s linear infinite;
  transform-origin: center;
}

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

.climate-pill {
  background: rgba(56, 189, 248, 0.12);
  border: 1px solid rgba(56, 189, 248, 0.3);
  color: #7dd3fc;
}

/* Styling kontainer peta Leaflet wilayah kajian */
#study-area-map {
  height: 440px;
  width: 100%;
  border-radius: 0.75rem;
  border: 1px solid var(--border-orbital);
  z-index: 10;
}

.leaflet-popup-content-wrapper, .leaflet-popup-tip {
  background: #0b162c !important;
  color: #f8fafc !important;
  border: 1px solid rgba(56, 189, 248, 0.4);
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
3. Tabel **Daftar Modul & Notebook** (Nomor, Nama file + link `github_url`, Ringkasan analisis & sensor satelit/dataset iklim, tombol `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`).
4. Jika ada item bertipe `"image"` di dalam `manifest_context`, tampilkan pratinjau hasil per sub-bagian nama skrip menggunakan `![caption](readme_path)` di bagian **Galeri Hasil Analisis**.
5. Bagian **Cara Penggunaan** dan kredit **Harun Al Rasyid (@{REPO_OWNER})**.

---
ATURAN 2 — UNTUK `"index_html"` (`docs/index.html` untuk GitHub Pages dengan **Tema Iklim, Satelit & Peta Koordinat Wilayah Kajian**):
1. File HTML5 lengkap (`<!DOCTYPE html>`) yang wajib memuat di `<head>`:
   - `<link rel="stylesheet" href="style.css">`
   - **Tailwind CSS CDN** (`https://cdn.tailwindcss.com`)
   - **Chart.js CDN** (`https://cdn.jsdelivr.net/npm/chart.js`)
   - **Leaflet CSS & JS CDN** (`https://unpkg.com/leaflet@1.9.4/dist/leaflet.css` dan `https://unpkg.com/leaflet@1.9.4/dist/leaflet.js`)
2. Terapkan class `spatial-grid-bg` pada `<body>`.
3. Gunakan seluruh class tema iklim & satelit dari `style.css`: `climate-atmosphere-hero`, `glass-card`, `satellite-float`, `radar-scan-wave`, `orbit-ring-spin`, `script-group-section`, `asset-preview-img`, dan `climate-pill`.
4. **Hero Section (`climate-atmosphere-hero`):**
   - Judul **RS_Klimatologi — Earth Observation & Climate Analytics**, ringkasan observasi atmosfer & dinamika iklim berbasis penginderaan jauh satelit.
   - **Ilustrasi SVG Globe Atmosfer + Satelit Mengorbit** di sisi kanan Hero: bola bumi dengan garis lintang/bujur, cincin lintasan orbit beranimasi (`orbit-ring-spin`), dan ikon satelit dengan panel surya (`satellite-float`) yang memancarkan gelombang radar (`radar-scan-wave`).
   - Tombol ke GitHub repository (`https://github.com/{REPO_OWNER}/{REPO_NAME}`) serta 3 kartu telemetri (Jumlah Notebook, Jumlah Folder Aset Skrip, Total Visualisasi).
5. **Peta Interaktif Koordinat Wilayah Kajian & Stasiun (`#study-area-map`):**
   - Ekstrak secara cerdas seluruh koordinat geografis (`latitude`, `longitude`) atau lokasi kajian (misalnya Payakumbuh, Bogor, Leuser, Ujung Kulon, Kalimantan, atau wilayah Indonesia lainnya) dari kode/teks tiap notebook di `nb_context` (jika ada notebook tanpa koordinat eksplisit, estimasikan titik pusat wilayah kajian Indonesia yang relevan atau titik referensi IPB Dramaga `-6.558, 106.726` sebagai pusat telemetri).
   - Inisialisasi peta **Leaflet.js** di `<div id="study-area-map"></div>` dengan layer switcher bawaan (`L.control.layers`) antara **Citra Satelit (Esri World Imagery)** dan **Peta Gelap (CartoDB Dark Matter)**, terpusat di wilayah Indonesia (`[-2.5, 118.0]`, zoom `5`).
   - Tampilkan marker/lingkaran radar untuk setiap lokasi kajian lengkap dengan popup berisi nama wilayah, koordinat (`Lat, Lon`), parameter iklim/sensor satelit, serta tautan langsung menuju notebook atau galeri skrip terkait, ditambah daftar tombol cepat (*flyTo*) di samping/bawah peta agar pengunjung bisa langsung terbang ke koordinat tiap lokasi kajian.
6. **Interactive Module Explorer:**
   - Pencarian real-time dan filter kategori iklim untuk **SEMUA** notebook dengan tombol **Lihat Kode (GitHub)** (`github_url`) dan **Buka di Google Colab** (`colab_url`).
7. **Galeri Hasil Eksekusi Dikelompokkan Berdasarkan Folder Skrip `.ipynb`:**
   - Tab filter berdasarkan nama folder skrip (`asset_folder` / `notebook`), kontainer `script-group-section`, modal lightbox saat `<img class="asset-preview-img">` diklik, dan `<iframe>` untuk peta HTML.
8. **Grafik Ringkasan Sensor & Parameter Iklim (Chart.js)** & **Footer** kredit **Harun Al Rasyid (`@{REPO_OWNER}`)**.
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Menghasilkan README.md & docs/index.html (Tema Satelit + Peta Wilayah Kajian) dengan model: {model_id}...")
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

    (docs_dir / ".nojekyll").write_text("", encoding="utf-8")
    print("docs/.nojekyll berhasil dibuat.")

    (docs_dir / "style.css").write_text(CUSTOM_CSS.strip() + "\n", encoding="utf-8")
    print("docs/style.css berhasil dibuat.")

    notebooks = extract_root_notebooks()
    grouped_manifest = load_grouped_manifest()
    print(f"Ditemukan {len(notebooks)} notebook dan {len(grouped_manifest)} grup folder aset.")

    result = generate_readme_and_pages(notebooks, grouped_manifest)

    Path("README.md").write_text(result["readme_md"].strip() + "\n", encoding="utf-8")
    print("README.md berhasil diperbarui!")

    (docs_dir / "index.html").write_text(result["index_html"].strip() + "\n", encoding="utf-8")
    print(f"docs/index.html berhasil diperbarui! ({len(result['index_html'])} karakter)")


if __name__ == "__main__":
    main()
