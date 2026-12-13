import os
import sys
import json
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.0-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]


def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GEMINI_API_KEY tidak ditemukan! Tambahkan di Settings -> Secrets and variables -> Actions.")
        sys.exit(1)
    return genai.Client(api_key=api_key)


def generate_ai_content(config: dict, notebooks_payload: list) -> dict:
    if not notebooks_payload:
        print("PERINGATAN: Tidak ditemukan file .ipynb di root repository.")
        return {
            "readme_md": f"# {config['repo_name']}\n\nBelum ada file `.ipynb` di root repository. Unggah file `.ipynb` untuk memulai otomatisasi WebGIS & README.\n",
            "projects": [],
        }

    client = get_gemini_client()
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"

    compact_payload = []
    for item in notebooks_payload:
        copy_item = dict(item)
        if len(copy_item.get("content", "")) > 4500:
            copy_item["content"] = copy_item["content"][:4500] + "\n... [dipotong] ..."
        compact_payload.append(copy_item)

    prompt = f"""
Kamu adalah pakar Remote Sensing, Klimatologi, Hidrometeorologi, Google Earth Engine, dan WebGIS Developer.
Analisis daftar modul klimatologi di repository `{config['repo_owner']}/{config['repo_name']}` berikut ini:

{json.dumps(compact_payload, ensure_ascii=False, indent=2)}

ATURAN PENANGANAN INPUT MANUAL / SKRIP BERMASALAH:
- Periksa `is_fallback`, `nb_read_error`, `manual_report`, dan `assets` pada setiap modul.
- Jika file `.ipynb` bermasalah (`nb_read_error` tidak kosong) atau kosong, gunakan `manual_report` (catatan dari `research/outputs/<slug>/laporan.md`), nama file, dan daftar gambar di `assets` untuk menyusun ringkasan dan laporan singkat secara otomatis.

URL WebGIS GitHub Pages: {pages_url}

Hasilkan JSON valid berisi:
1. `readme_md`: Dokumentasi `README.md` lengkap berbahasa Indonesia dengan header terpusat (`<div align="center">`), judul **{config['repo_name']}**, tombol **Live Climate WebGIS** menuju `{pages_url}`, diagram Mermaid (`graph LR`), tabel daftar notebook di root repository (Nomor, Nama File + link `github_url`, Lokasi Kajian & Sensor/Dataset Iklim, Ringkasan Laporan, tombol Colab), galeri `![caption](readme_path)` jika ada gambar di `assets`, dan kredit **{config['author']} (@{config['repo_owner']})**.
2. `projects`: Array objek untuk setiap modul dengan field:
   - `slug`: harus sama persis dengan `slug` input.
   - `title`: judul riset klimatologi / penginderaan jauh yang informatif.
   - `category`: salah satu dari `["Presipitasi & Hidrologi", "Suhu & Termal (UHI/LST)", "Kekeringan & Vegetasi", "Atmosfer & Reanalisis"]`.
   - `location_name`: nama lokasi kajian di Indonesia.
   - `lat`: koordinat lintang desimal float akurat untuk lokasi kajian tersebut.
   - `lon`: koordinat bujur desimal float akurat untuk lokasi kajian tersebut.
   - `sensors`: array string sensor/dataset iklim yang digunakan (misalnya `["CHIRPS", "ERA5-Land", "Landsat 8/9 LST", "Sentinel-2", "Google Earth Engine"]`).
   - `summary`: ringkasan padat 2-3 kalimat.
   - `brief_report`: laporan singkat terstruktur (3-5 poin ringkas temuan klimatologi & spasial) dalam bahasa Indonesia.
   - `methodology_html`: penjelasan metodologi & temuan dalam HTML bersih (`<p>`, `<ul>`, `<li>`, `<strong>`).
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Memanggil Gemini ({model_id}) untuk menyusun WebGIS Klimatologi & README...")
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema={
                        "type": "OBJECT",
                        "properties": {
                            "readme_md": {"type": "STRING"},
                            "projects": {
                                "type": "ARRAY",
                                "items": {
                                    "type": "OBJECT",
                                    "properties": {
                                        "slug": {"type": "STRING"},
                                        "title": {"type": "STRING"},
                                        "category": {"type": "STRING"},
                                        "location_name": {"type": "STRING"},
                                        "lat": {"type": "NUMBER"},
                                        "lon": {"type": "NUMBER"},
                                        "sensors": {"type": "ARRAY", "items": {"type": "STRING"}},
                                        "summary": {"type": "STRING"},
                                        "brief_report": {"type": "STRING"},
                                        "methodology_html": {"type": "STRING"},
                                    },
                                    "required": [
                                        "slug", "title", "category", "location_name",
                                        "lat", "lon", "sensors", "summary", "brief_report", "methodology_html"
                                    ],
                                },
                            },
                        },
                        "required": ["readme_md", "projects"],
                    },
                    temperature=0.2,
                ),
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"Model {model_id} gagal: {type(e).__name__} -> {e}")
            last_error = e

    print(f"ERROR FATAL: Semua model Gemini gagal: {last_error}")
    sys.exit(1)
