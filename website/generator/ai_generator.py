import json
import os
import re
import sys
import time
from pathlib import Path
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
]

IMAGE_MODELS = [
    "gemini-2.5-flash-image",
    "gemini-2.0-flash-preview-image-generation",
]

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

THEME_PRESETS = {
    "thermal": {
        "key": "thermal",
        "pattern": "thermal",
        "label": "Termal & UHI",
        "icon": "🔥",
        "primary": "#f97316",
        "secondary": "#ef4444",
        "accent": "#fdba74",
        "highlight": "#14b8a6",
        "bg_dark": "#160904",
        "bg_card": "rgba(38, 16, 8, 0.85)",
        "border": "rgba(249, 115, 22, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(34, 11, 4, 0.90) 0%, rgba(66, 23, 10, 0.78) 55%, rgba(20, 184, 166, 0.22) 100%)",
        "badge_bg": "rgba(249, 115, 22, 0.20)",
        "badge_text": "#fdba74",
        "explainer": {
            "title": "Apa Itu Urban Heat Island (UHI)?",
            "description": "Urban Heat Island (UHI) adalah fenomena ketika suhu udara dan permukaan di kawasan perkotaan jauh lebih panas dibandingkan wilayah pedesaan atau bervegetasi di sekitarnya. Alih fungsi lahan hijau menjadi beton dan aspal menyerap panas matahari sepanjang hari lalu melepaskannya perlahan di malam hari.",
            "highlights": [
                "Suhu permukaan (LST) naik tajam di pusat permukiman padat & koridor jalan.",
                "Ruang terbuka hijau dan tajuk pohon mampu menurunkan suhu lokal beberapa derajat.",
                "Integrasi Landsat 8/9 dan Sentinel-2 memantau laju degradasi vegetasi vs tren panas.",
            ],
        },
    },
    "solar_floating": {
        "key": "solar_floating",
        "pattern": "solar_floating",
        "label": "PLTS Terapung & Danau",
        "icon": "☀️",
        "primary": "#0ea5e9",
        "secondary": "#14b8a6",
        "accent": "#7dd3fc",
        "highlight": "#fbbf24",
        "bg_dark": "#04111e",
        "bg_card": "rgba(8, 28, 48, 0.85)",
        "border": "rgba(14, 165, 233, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 18, 36, 0.90) 0%, rgba(9, 41, 68, 0.78) 55%, rgba(251, 191, 36, 0.22) 100%)",
        "badge_bg": "rgba(251, 191, 36, 0.20)",
        "badge_text": "#fde68a",
        "explainer": {
            "title": "Mengenal PLTS Terapung (Floating Solar PV)",
            "description": "PLTS terapung menempatkan panel fotovoltaik di atas permukaan air seperti danau atau waduk sehingga tidak mengorbankan lahan produktif. Suhu air yang lebih sejuk menciptakan efek pendinginan alami yang meningkatkan efisiensi daya panel sekaligus mengurangi penguapan air danau.",
            "highlights": [
                "Efek pendinginan mikroklimat air meningkatkan efisiensi konversi sel surya.",
                "Analisis bayangan topografi (Copernicus DEM) penting di danau kaldera berbukit.",
                "Kombinasi ERA5-Land & model LSTM memproyeksikan variabilitas energi musiman.",
            ],
        },
    },
    "solar": {
        "key": "solar",
        "pattern": "solar",
        "label": "Energi Surya & PLTS",
        "icon": "⚡",
        "primary": "#f59e0b",
        "secondary": "#0ea5e9",
        "accent": "#fde68a",
        "highlight": "#eab308",
        "bg_dark": "#120d03",
        "bg_card": "rgba(33, 24, 7, 0.85)",
        "border": "rgba(245, 158, 11, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(24, 16, 4, 0.90) 0%, rgba(52, 34, 8, 0.78) 55%, rgba(14, 165, 233, 0.22) 100%)",
        "badge_bg": "rgba(245, 158, 11, 0.20)",
        "badge_text": "#fde68a",
        "explainer": {
            "title": "Mengenal Potensi Energi Surya & Analisis Tekno-Ekonomi",
            "description": "Penentuan lokasi PLTS skala besar memadukan faktor klimatologi (radiasi matahari global / GHI, tutupan awan, suhu) dengan kondisi topografi dan keekonomian (LCOE, NPV, CAPEX). Pendekatan Machine Learning spasial memetakan zona paling prospektif secara objektif di skala pulau.",
            "highlights": [
                "Audit multikolinearitas (VIF) menjaga model prediksi tetap stabil dan akurat.",
                "Perbandingan berbagai model ML & klastering K-Means++ mengelompokkan tipologi zona.",
                "Evaluasi LCOE & sensitivitas CAPEX mendukung keputusan investasi energi bersih.",
            ],
        },
    },
    "hydrology": {
        "key": "hydrology",
        "pattern": "hydrology",
        "label": "DAS & Hidrologi",
        "icon": "💧",
        "primary": "#3b82f6",
        "secondary": "#22d3ee",
        "accent": "#93c5fd",
        "highlight": "#10b981",
        "bg_dark": "#040d1d",
        "bg_card": "rgba(8, 22, 46, 0.85)",
        "border": "rgba(59, 130, 246, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 14, 34, 0.90) 0%, rgba(10, 34, 70, 0.78) 55%, rgba(16, 185, 129, 0.22) 100%)",
        "badge_bg": "rgba(59, 130, 246, 0.20)",
        "badge_text": "#93c5fd",
        "explainer": {
            "title": "Mengapa Koreksi Bias Presipitasi Penting untuk DAS?",
            "description": "Data curah hujan satelit (CHIRPS, GPM IMERG, ERA5-Land) menyediakan cakupan luas dan berkelanjutan, namun sering mengalami bias sistematis dibanding pengukur hujan di darat. Metode Empirical Quantile Mapping (EQM) menyelaraskan distribusi data satelit agar akurat sebagai input simulasi debit sungai dan banjir.",
            "highlights": [
                "Kurva CDF sebelum vs sesudah EQM memperlihatkan penurunan galat ekstrem hujan.",
                "Data terkoreksi sangat krusial untuk model hidrologi seperti SWAT.",
                "Membantu mitigasi risiko banjir dan perencanaan sumber daya air di wilayah DAS.",
            ],
        },
    },
    "atmosphere": {
        "key": "atmosphere",
        "pattern": "solar_floating",
        "label": "Atmosfer & Reanalisis",
        "icon": "🛰️",
        "primary": "#38bdf8",
        "secondary": "#818cf8",
        "accent": "#7dd3fc",
        "highlight": "#fbbf24",
        "bg_dark": "#050b1c",
        "bg_card": "rgba(9, 20, 46, 0.85)",
        "border": "rgba(56, 189, 248, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 14, 34, 0.90) 0%, rgba(16, 30, 72, 0.78) 55%, rgba(251, 191, 36, 0.20) 100%)",
        "badge_bg": "rgba(56, 189, 248, 0.20)",
        "badge_text": "#7dd3fc",
        "explainer": {
            "title": "Observasi Iklim & Atmosfer Berbasis Satelit",
            "description": "Integrasi citra penginderaan jauh dan data reanalisis global (ERA5-Land, CHIRPS, GPM) memungkinkan analisis perubahan iklim, radiasi surya, dan anomali hidrometeorologi secara spasial dan multitemporal di seluruh wilayah Indonesia.",
            "highlights": [
                "Pengolahan awan melalui Google Earth Engine mempercepat analisis skala besar.",
                "Validasi dengan data lapangan meningkatkan keandalan temuan ilmiah.",
                "Visualisasi WebGIS memudahkan pengambilan keputusan berbasis bukti spasial.",
            ],
        },
    },
}


def infer_theme_for_project(text: str, priority_text: str = "") -> dict:
    """Pilih preset tema otomatis: prioritaskan nama skrip/judul, lalu isi laporan.md."""
    def _match(t: str) -> dict | None:
        if any(k in t for k in ("terapung", "floating", "fpv", "danau")):
            return dict(THEME_PRESETS["solar_floating"])
        if any(k in t for k in ("plts", "solar", "surya", "lcoe", "npv", "fotovoltaik")):
            return dict(THEME_PRESETS["solar"])
        if any(k in t for k in ("uhi", "urban heat", "suhu permukaan", "lst", "termal", "thermal", "payakumbuh")):
            return dict(THEME_PRESETS["thermal"])
        if any(k in t for k in ("das ", "cileungsi", "presipitasi", "hidrologi", "chirps", "imerg", "swat", "banjir")):
            return dict(THEME_PRESETS["hydrology"])
        return None

    if priority_text:
        hit = _match(priority_text.lower())
        if hit:
            return hit
    return _match((text or "").lower()) or dict(THEME_PRESETS["atmosphere"])


def _valid_hex(val: str, default: str) -> str:
    if isinstance(val, str) and HEX_RE.match(val.strip()):
        return val.strip()
    return default


def _hex_to_rgba(hex_color: str, alpha: float) -> str:
    c = hex_color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"


def normalize_theme(raw_theme: dict | None, fallback_text: str, priority_text: str = "") -> dict:
    """Gabungkan tema hasil Gemini dengan fallback preset agar warna dan pola selalu valid."""
    base = infer_theme_for_project(fallback_text, priority_text=priority_text)
    if not isinstance(raw_theme, dict):
        return base

    primary = _valid_hex(raw_theme.get("primary", ""), base["primary"])
    secondary = _valid_hex(raw_theme.get("secondary", ""), base["secondary"])
    accent = _valid_hex(raw_theme.get("accent", ""), base["accent"])
    highlight = _valid_hex(raw_theme.get("highlight", ""), base["highlight"])
    bg_dark = _valid_hex(raw_theme.get("bg_dark", ""), base["bg_dark"])
    bg_card_hex = _valid_hex(raw_theme.get("bg_card", ""), "")
    bg_card = _hex_to_rgba(bg_card_hex, 0.85) if bg_card_hex else base["bg_card"]

    label = str(raw_theme.get("label") or base["label"]).strip()[:40]
    icon = str(raw_theme.get("icon") or base["icon"]).strip()[:8]
    pattern = str(raw_theme.get("pattern") or base["pattern"]).strip().lower()
    if pattern not in THEME_PRESETS:
        pattern = base["pattern"]

    return {
        "key": str(raw_theme.get("key") or base["key"]).strip()[:32],
        "pattern": pattern,
        "label": label,
        "icon": icon,
        "primary": primary,
        "secondary": secondary,
        "accent": accent,
        "highlight": highlight,
        "bg_dark": bg_dark,
        "bg_card": bg_card,
        "border": _hex_to_rgba(primary, 0.40),
        "hero_gradient": (
            f"linear-gradient(135deg, {_hex_to_rgba(bg_dark, 0.90)} 0%, "
            f"{_hex_to_rgba(primary, 0.28)} 52%, {_hex_to_rgba(highlight, 0.22)} 100%)"
        ),
        "badge_bg": _hex_to_rgba(primary, 0.20),
        "badge_text": accent,
        "explainer": base["explainer"],
    }


def normalize_explainer(raw_exp: dict | None, theme: dict) -> dict:
    base = theme.get("explainer") or THEME_PRESETS["atmosphere"]["explainer"]
    if not isinstance(raw_exp, dict):
        return base
    title = str(raw_exp.get("title") or base["title"]).strip()
    desc = str(raw_exp.get("description") or base["description"]).strip()
    highlights = raw_exp.get("highlights")
    if not isinstance(highlights, list) or not highlights:
        highlights = base["highlights"]
    return {
        "title": title[:120],
        "description": desc[:700],
        "highlights": [str(h).strip()[:200] for h in highlights[:4]],
    }


def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GEMINI_API_KEY tidak ditemukan! Tambahkan di Settings -> Secrets and variables -> Actions.")
        sys.exit(1)
    return genai.Client(api_key=api_key)


def generate_cover_image_if_missing(slug: str, title: str, theme: dict, summary: str, images_dir: Path) -> str | None:
    """Buat gambar cover sinematik ilmiah otomatis untuk notebook .ipynb baru bila belum ada."""
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        existing = images_dir / f"{slug}{ext}"
        if existing.exists():
            return f"assets/images/{existing.name}"

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    try:
        client = genai.Client(api_key=api_key)
        images_dir.mkdir(parents=True, exist_ok=True)
        prompt = (
            f"Cinematic ultra-realistic scientific editorial photograph illustrating: {title}. "
            f"Topic context: {summary[:220]}. Indonesian climatology, hydrology, solar energy, and satellite remote sensing theme. "
            f"Vibrant dark color palette inspired by {theme.get('primary', '#38bdf8')}, "
            f"{theme.get('secondary', '#818cf8')}, and {theme.get('highlight', '#fbbf24')}. "
            f"No text, no labels, no watermarks, 16:9 widescreen."
        )
        for img_model in IMAGE_MODELS:
            try:
                print(f"Mencoba generate cover otomatis untuk '{slug}' ({img_model})...")
                resp = client.models.generate_content(
                    model=img_model,
                    contents=prompt,
                    config=types.GenerateContentConfig(response_modalities=["IMAGE"]),
                )
                for part in getattr(resp, "candidates", [None])[0].content.parts:
                    inline = getattr(part, "inline_data", None)
                    if inline and getattr(inline, "data", None):
                        out_path = images_dir / f"{slug}.png"
                        out_path.write_bytes(inline.data)
                        print(f"Cover otomatis berhasil dibuat: {out_path}")
                        return f"assets/images/{out_path.name}"
            except Exception as inner_e:
                print(f"Info: {img_model} dilewati untuk '{slug}': {inner_e}")
    except Exception as e:
        print(f"Info: Auto-generate cover dilewati untuk '{slug}': {e}")
    return None


def build_offline_fallback(config: dict, notebooks_payload: list) -> dict:
    """Fallback otomatis jika seluruh server Gemini sedang 503 high demand."""
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"
    projects = []
    rows = []

    for idx, item in enumerate(notebooks_payload, start=1):
        slug = item["slug"]
        title = item["filename"].replace(".ipynb", "").replace("_", " ").title()
        manual_rep = item.get("manual_report", "").strip()
        summary_text = (
            manual_rep[:260].replace("\n", " ") + ("..." if len(manual_rep) > 260 else "")
            if manual_rep
            else f"Modul analisis klimatologi dan penginderaan jauh dari {item['filename']}."
        )
        brief_text = manual_rep if manual_rep else f"Ringkasan modul {item['filename']} (mode fallback offline)."
        theme = infer_theme_for_project(manual_rep, priority_text=f"{item['filename']} {slug}")

        projects.append({
            "slug": slug,
            "title": title,
            "category": "Atmosfer & Reanalisis",
            "location_name": "Indonesia",
            "lat": config.get("default_map_center", [-2.2, 116.5])[0],
            "lon": config.get("default_map_center", [-2.2, 116.5])[1],
            "sensors": ["CHIRPS", "ERA5-Land", "Landsat 8/9 LST", "Google Earth Engine"],
            "summary": summary_text,
            "brief_report": brief_text,
            "methodology_html": f"<p>{brief_text}</p>",
            "theme": theme,
            "topic_explainer": normalize_explainer(None, theme),
        })
        rows.append(
            f"| {idx} | [{item['filename']}]({item['github_url']}) | {summary_text} | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({item['colab_url']}) |"
        )

    readme_md = (
        f"<div align=\"center\">\n\n"
        f"# {config['repo_name']}\n\n"
        f"**{config['site_subtitle']}**\n\n"
        f"[![Live Climate WebGIS](https://img.shields.io/badge/Live_Climate_WebGIS-Buka_Peta_Interaktif-0284c7?style=for-the-badge)]({pages_url})\n\n"
        f"</div>\n\n"
        f"## Daftar Modul Klimatologi & Observasi Bumi\n\n"
        f"| No | Skrip Notebook | Ringkasan | Colab |\n"
        f"|---|---|---|---|\n"
        + "\n".join(rows)
        + f"\n\n---\nDikembangkan oleh **{config['author']}** (@{config['repo_owner']}).\n"
    )
    return {"readme_md": readme_md, "projects": projects}


def generate_ai_content(config: dict, notebooks_payload: list) -> dict:
    if not notebooks_payload:
        print("PERINGATAN: Tidak ditemukan file .ipynb di root repository.")
        return {
            "readme_md": f"# {config['repo_name']}\n\nBelum ada file `.ipynb` di root repository.\n",
            "projects": [],
        }

    client = get_gemini_client()
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"

    compact_payload = []
    payload_by_slug = {}
    for item in notebooks_payload:
        copy_item = dict(item)
        if len(copy_item.get("content", "")) > 4500:
            copy_item["content"] = copy_item["content"][:4500] + "\n... [dipotong] ..."
        compact_payload.append(copy_item)
        payload_by_slug[item["slug"]] = item

    prompt = f"""
Kamu adalah pakar Remote Sensing, Klimatologi, Hidrometeorologi, Google Earth Engine, dan WebGIS Developer.
Analisis daftar modul klimatologi pada repository `{config['repo_owner']}/{config['repo_name']}` berikut ini:

{json.dumps(compact_payload, ensure_ascii=False, indent=2)}

ATURAN PRIORITAS INPUT MANUAL:
- Jika `manual_report` tidak kosong, wajib gunakan seluruh data, lokasi, angka, dan temuan dari `manual_report` sebagai sumber utama untuk menyusun `summary`, `brief_report`, `methodology_html`, `theme`, dan `topic_explainer`.
- Jika `nb_read_error` tidak kosong, tetap hasilkan ringkasan lengkap berdasarkan `manual_report`, nama file, dan daftar `assets`.

ATURAN TEMA VISUAL DINAMIS (`theme`):
- Setiap proyek WAJIB memiliki tema warna gelap yang **vibrant, tri-color (3 warna harmonis), dan BERBEDA** sesuai topik risetnya (mis. UHI/LST = oranye + merah + teal, PLTS darat = emas + biru elektrik + amber, PLTS terapung = biru danau + emas + toska, DAS/presipitasi = biru azure + aqua + hijau hulu).
- Gunakan format warna hex 6 digit valid (`#RRGGBB`) untuk `primary`, `secondary`, `accent`, `highlight`, `bg_dark`, dan `bg_card`.
- Isi `pattern` dengan salah satu: `["thermal", "solar", "solar_floating", "hydrology", "atmosphere"]`.

ATURAN `topic_explainer`:
- Berikan penjelasan ilmiah singkat & mudah dipahami (seperti *"Apa Itu Urban Heat Island (UHI)?"* atau *"Mengenal PLTS Terapung"*) terdiri dari `title`, `description` (2-3 kalimat), dan `highlights` (3 poin ringkas).

URL WebGIS GitHub Pages: {pages_url}

Hasilkan JSON valid berisi:
1. `readme_md`: Dokumentasi `README.md` lengkap berbahasa Indonesia dengan header terpusat (`<div align="center">`), judul **{config['repo_name']}**, tombol **Live Climate WebGIS** menuju `{pages_url}`, diagram Mermaid (`graph LR`), tabel daftar notebook di root repository (Nomor, Nama File + link `github_url`, Lokasi Kajian & Sensor/Dataset Iklim, Ringkasan Laporan, tombol Colab), galeri `![caption](readme_path)` jika ada gambar di `assets`, dan kredit **{config['author']} (@{config['repo_owner']})**.
2. `projects`: Array objek untuk setiap modul.
"""

    for model_id in CANDIDATE_MODELS:
        for attempt in range(1, 4):
            try:
                print(f"Memanggil Gemini ({model_id}, percobaan {attempt}/3)...")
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
                                            "theme": {
                                                "type": "OBJECT",
                                                "properties": {
                                                    "key": {"type": "STRING"},
                                                    "pattern": {"type": "STRING"},
                                                    "label": {"type": "STRING"},
                                                    "icon": {"type": "STRING"},
                                                    "primary": {"type": "STRING"},
                                                    "secondary": {"type": "STRING"},
                                                    "accent": {"type": "STRING"},
                                                    "highlight": {"type": "STRING"},
                                                    "bg_dark": {"type": "STRING"},
                                                    "bg_card": {"type": "STRING"},
                                                },
                                                "required": ["label", "icon", "primary", "secondary", "accent", "highlight", "bg_dark"],
                                            },
                                            "topic_explainer": {
                                                "type": "OBJECT",
                                                "properties": {
                                                    "title": {"type": "STRING"},
                                                    "description": {"type": "STRING"},
                                                    "highlights": {"type": "ARRAY", "items": {"type": "STRING"}},
                                                },
                                                "required": ["title", "description", "highlights"],
                                            },
                                        },
                                        "required": [
                                            "slug", "title", "category", "location_name",
                                            "lat", "lon", "sensors", "summary", "brief_report",
                                            "methodology_html", "theme", "topic_explainer"
                                        ],
                                    },
                                },
                            },
                            "required": ["readme_md", "projects"],
                        },
                        temperature=0.2,
                    ),
                )
                result = json.loads(response.text)
                for p in result.get("projects", []):
                    src = payload_by_slug.get(p.get("slug", ""), {})
                    priority_text = f"{src.get('filename', '')} {p.get('slug', '')} {p.get('title', '')}"
                    p["theme"] = normalize_theme(p.get("theme"), src.get("manual_report", ""), priority_text=priority_text)
                    p["topic_explainer"] = normalize_explainer(p.get("topic_explainer"), p["theme"])
                return result
            except Exception as e:
                err_str = str(e)
                print(f"Model {model_id} gagal (percobaan {attempt}): {type(e).__name__} -> {err_str}")
                if "503" in err_str or "429" in err_str or "UNAVAILABLE" in err_str:
                    wait_sec = attempt * 10
                    print(f"Server sibuk (503/429). Menunggu {wait_sec} detik sebelum mencoba ulang...")
                    time.sleep(wait_sec)
                else:
                    break

    print("PERINGATAN: Semua model Gemini sedang sibuk (503). Menggunakan fallback offline dari laporan.md agar build tetap sukses.")
    return build_offline_fallback(config, notebooks_payload)
