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

# 1. Validasi keberadaan GEMINI_API_KEY
api_key = os.environ.get("GEMINI_API_KEY", "").strip()
if not api_key:
    print("ERROR: GEMINI_API_KEY kosong atau belum ditambahkan di Settings - Secrets - Actions!")
    sys.exit(1)

client = genai.Client(api_key=api_key)

# Daftar model berurutan dari versi terbaru/terbaik hingga generasi sebelumnya
CANDIDATE_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.0-flash",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
]


def extract_root_notebooks():
    """Membaca seluruh file .ipynb di root repository tanpa output gambar base64."""
    notebooks_data = []
    nb_files = sorted(Path(".").glob("*.ipynb"))

    for nb_path in nb_files:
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
                "content": full_text
            })
        except Exception as e:
            print(f"Peringatan: Gagal membaca {filename}: {e}")

    return notebooks_data


def build_readme_with_gemini(notebooks_data):
    """Meminta Gemini menyusun ulang README.md dengan mencoba daftar model dari yang terbaik."""
    nb_context = json.dumps(notebooks_data, ensure_ascii=False, indent=2) if notebooks_data else "[]"

    prompt = f"""
Kamu adalah pakar Remote Sensing, Klimatologi, dan Google Earth Engine.
Buatlah file `README.md` berbahasa Indonesia yang menarik, rapi, dan informatif untuk repository GitHub `{REPO_OWNER}/{REPO_NAME}`.

Berikut adalah daftar seluruh file Jupyter Notebook (`.ipynb`) yang ada di root repository beserta URL GitHub, URL Google Colab langsung, dan isi kode/markdown-nya:

{nb_context}

---
ATURAN WAJIB DALAM PENYUSUNAN `README.md`:
1. Awali dengan header terpusat (`<div align="center">`), judul proyek **Remote Sensing & Klimatologi (`{REPO_NAME}`)**, deskripsi singkat, serta badge Python, Google Earth Engine, dan Jupyter.
2. Buat bagian **Alur Kerja Analisis** menggunakan diagram Mermaid (`graph LR`) yang mencerminkan alur kerja analisis penginderaan jauh dan klimatologi.
3. Buat tabel **Daftar Modul & Notebook**:
   - Jika daftar JSON kosong (`[]`), tampilkan satu baris keterangan bahwa belum ada file `.ipynb` yang diunggah ke root repository.
   - Jika ada file `.ipynb`, muat **SEMUA** notebook tanpa terlewat dengan 4 kolom:
     - Kolom 1: Nomor urut.
     - Kolom 2: Nama file dengan tautan ke `github_url` (contoh: `[nama_file.ipynb](github_url)`).
     - Kolom 3: Ringkasan tujuan analisis & dataset satelit/iklim yang terdeteksi dari isi kode (misalnya CHIRPS, ERA5, MODIS, Landsat, Sentinel, dll.).
     - Kolom 4: Tombol badge Google Colab persis menggunakan `colab_url`:
       `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`
4. Sertakan bagian **Cara Penggunaan** (via Google Colab dan instalasi lokal `pip install -r requirements.txt`) serta kredit pengembang **Harun Al Rasyid (@{REPO_OWNER})**.
5. Keluarkan **HANYA** konten mentah Markdown untuk `README.md` tanpa pembungkus blok kode ```markdown di bagian paling luar.
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Mencoba menghasilkan README dengan model: {model_id}...")
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(temperature=0.2),
            )
            output = response.text.strip()
            if output.startswith("```markdown"):
                output = output[len("```markdown"):].strip()
            if output.startswith("```"):
                output = output[3:].strip()
            if output.endswith("```"):
                output = output[:-3].strip()
            print(f"Sukses menggunakan model: {model_id}")
            return output
        except Exception as e:
            print(f"Model {model_id} dilewati (error/tidak tersedia): {e}")
            last_error = e

    print(f"ERROR FATAL: Semua model dalam daftar gagal dipanggil. Detail terakhir: {last_error}")
    sys.exit(1)


def main():
    notebooks = extract_root_notebooks()
    print(f"Ditemukan {len(notebooks)} file .ipynb di root.")
    readme_content = build_readme_with_gemini(notebooks)
    Path("README.md").write_text(readme_content + "\n", encoding="utf-8")
    print("README.md berhasil diperbarui!")


if __name__ == "__main__":
    main()
