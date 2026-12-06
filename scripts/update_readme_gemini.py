import os
import json
from pathlib import Path
from urllib.parse import quote
from google import genai
from google.genai import types

REPO_OWNER = "rrdaks23"
REPO_NAME = "RS_Klimatologi"
BRANCH = "main"

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.8-flash"  # Model Free Tier dari Google AI Studio


def extract_root_notebooks():
    """Membaca seluruh file .ipynb di root repository tanpa output gambar base64."""
    notebooks_data = []

    # Mengambil semua file .ipynb langsung di folder root utama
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
            # Batasi maksimal 12.000 karakter per notebook agar hemat kuota token gratis
            if len(full_text) > 12000:
                full_text = full_text[:12000] + "\n... [kode dipotong] ..."

            notebooks_data.append({
                "filename": filename,
                "github_url": github_url,
                "colab_url": colab_url,
                "content": full_text
            })
        except Exception as e:
            print(f"Gagal membaca {filename}: {e}")

    return notebooks_data


def build_readme_with_gemini(notebooks_data):
    """Meminta Gemini menyusun ulang README.md berdasarkan isi notebook terbaru."""
    nb_context = json.dumps(notebooks_data, ensure_ascii=False, indent=2)

    prompt = f"""
Kamu adalah pakar Remote Sensing, Klimatologi, dan Google Earth Engine.
Buatlah file `README.md` berbahasa Indonesia yang menarik, rapi, dan informatif untuk repository GitHub `{REPO_OWNER}/{REPO_NAME}`.

Berikut adalah daftar seluruh file Jupyter Notebook (`.ipynb`) yang ada di root repository beserta URL GitHub, URL Google Colab langsung, dan isi kode/markdown-nya:

{nb_context}

---
ATURAN WAJIB DALAM PENYUSUNAN `README.md`:
1. Awali dengan header terpusat (`<div align="center">`), judul proyek **Remote Sensing & Klimatologi (`{REPO_NAME}`)**, deskripsi singkat, serta badge Python, Google Earth Engine, dan Jupyter.
2. Buat bagian **Alur Kerja Analisis** menggunakan diagram Mermaid (`graph LR`) yang mencerminkan alur kerja umum dari notebook-notebook tersebut.
3. Buat tabel **Daftar Modul & Notebook** yang memuat **SEMUA** notebook pada data JSON di atas tanpa ada yang terlewat:
   - Kolom 1: Nomor urut.
   - Kolom 2: Nama file dengan tautan ke `github_url` (contoh: `[nama_file.ipynb](github_url)`).
   - Kolom 3: Ringkasan tujuan analisis & dataset satelit/iklim yang terdeteksi dari isi kode (misalnya CHIRPS, ERA5, MODIS, Landsat, Sentinel, dll.).
   - Kolom 4: Tombol badge Google Colab menggunakan `colab_url` persis seperti di JSON:
     `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`
4. Sertakan bagian **Cara Penggunaan** (via Google Colab dan instalasi lokal `pip install -r requirements.txt`) serta kredit pengembang **Harun Al Rasyid (@{REPO_OWNER})**.
5. Keluarkan **HANYA** konten mentah Markdown untuk `README.md` tanpa pembungkus blok kode ```markdown di bagian paling luar.
"""

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
        ),
    )

    output = response.text.strip()
    if output.startswith("```markdown"):
        output = output[len("```markdown"):].strip()
    if output.startswith("```"):
        output = output[3:].strip()
    if output.endswith("```"):
        output = output[:-3].strip()

    return output


def main():
    notebooks = extract_root_notebooks()
    print(f"Ditemukan {len(notebooks)} file .ipynb di root. Memproses dengan {MODEL_ID}...")
    readme_content = build_readme_with_gemini(notebooks)
    Path("README.md").write_text(readme_content + "\n", encoding="utf-8")
    print("README.md berhasil diperbarui!")


if __name__ == "__main__":
    main()
