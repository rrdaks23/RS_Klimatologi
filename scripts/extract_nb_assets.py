import base64
import json
import re
import nbformat
from pathlib import Path

ASSETS_DIR = Path("docs/assets")
ASSETS_DIR.mkdir(parents=True, exist_ok=True)


def sanitize_slug(filename_stem: str) -> str:
    """Mengubah nama file .ipynb menjadi nama folder/file yang valid untuk URL web."""
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", filename_stem).strip("_").lower()
    return slug or "notebook"


def process_all_notebook_assets():
    grouped_manifest = []
    valid_image_exts = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

    for nb_path in sorted(Path(".").glob("*.ipynb")):
        slug = sanitize_slug(nb_path.stem)
        nb_folder = ASSETS_DIR / slug
        nb_folder.mkdir(parents=True, exist_ok=True)

        # 1. Kumpulkan file gambar yang sudah di-upload manual oleh user di folder skrip ini
        # (Abaikan file hasil ekstraksi otomatis sebelumnya yang berpola <slug>_auto_*)
        manual_files = sorted(
            f for f in nb_folder.iterdir()
            if f.is_file()
            and f.suffix.lower() in valid_image_exts
            and not f.name.startswith(f"{slug}_auto_")
        )

        # Hapus hanya file hasil ekstraksi otomatis lama agar tidak duplikat saat re-run
        for old_auto in nb_folder.glob(f"{slug}_auto_*"):
            old_auto.unlink()

        extracted_items = []
        counter = 1

        # Daftarkan & rapikan penamaan file upload manual terlebih dahulu
        for m_file in manual_files:
            ext = m_file.suffix.lower()
            target_name = f"{slug}_{counter:02d}{ext}"
            target_path = nb_folder / target_name
            if m_file.name != target_name:
                m_file.rename(target_path)

            extracted_items.append({
                "source": "manual",
                "type": "image",
                "filename": target_name,
                "folder": slug,
                "web_path": f"assets/{slug}/{target_name}",
                "readme_path": f"docs/assets/{slug}/{target_name}",
                "caption": f"{nb_path.stem} — Visualisasi #{counter:02d}"
            })
            counter += 1

        # 2. Ekstrak output gambar & peta interaktif dari dalam sel file .ipynb
        nb = nbformat.read(nb_path, as_version=4)
        for cell in nb.cells:
            if cell.cell_type != "code":
                continue

            for output in cell.get("outputs", []):
                data = output.get("data", {})

                if "image/png" in data:
                    out_name = f"{slug}_auto_{counter:02d}.png"
                    out_path = nb_folder / out_name
                    out_path.write_bytes(base64.b64decode(data["image/png"]))
                    extracted_items.append({
                        "source": "notebook_output",
                        "type": "image",
                        "filename": out_name,
                        "folder": slug,
                        "web_path": f"assets/{slug}/{out_name}",
                        "readme_path": f"docs/assets/{slug}/{out_name}",
                        "caption": f"{nb_path.stem} — Output Grafik #{counter:02d}"
                    })
                    counter += 1

                elif "image/jpeg" in data:
                    out_name = f"{slug}_auto_{counter:02d}.jpg"
                    out_path = nb_folder / out_name
                    out_path.write_bytes(base64.b64decode(data["image/jpeg"]))
                    extracted_items.append({
                        "source": "notebook_output",
                        "type": "image",
                        "filename": out_name,
                        "folder": slug,
                        "web_path": f"assets/{slug}/{out_name}",
                        "readme_path": f"docs/assets/{slug}/{out_name}",
                        "caption": f"{nb_path.stem} — Output Citra #{counter:02d}"
                    })
                    counter += 1

                elif "text/html" in data:
                    html_str = "".join(data["text/html"])
                    if any(k in html_str.lower() for k in ["folium", "leaflet", "ipyleaflet"]):
                        out_name = f"{slug}_auto_{counter:02d}.html"
                        out_path = nb_folder / out_name
                        out_path.write_text(html_str, encoding="utf-8")
                        extracted_items.append({
                            "source": "notebook_output",
                            "type": "map",
                            "filename": out_name,
                            "folder": slug,
                            "web_path": f"assets/{slug}/{out_name}",
                            "readme_path": f"docs/assets/{slug}/{out_name}",
                            "caption": f"{nb_path.stem} — Peta Interaktif #{counter:02d}"
                        })
                        counter += 1

        # Tambahkan .gitkeep jika folder masih kosong agar folder tetap tercatat di GitHub
        gitkeep = nb_folder / ".gitkeep"
        if not extracted_items:
            gitkeep.write_text("", encoding="utf-8")
        elif gitkeep.exists():
            gitkeep.unlink()

        grouped_manifest.append({
            "notebook": nb_path.name,
            "stem": nb_path.stem,
            "asset_folder": slug,
            "total_assets": len(extracted_items),
            "items": extracted_items
        })

    (ASSETS_DIR / "manifest.json").write_text(
        json.dumps(grouped_manifest, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print(f"Selesai memproses {len(grouped_manifest)} folder skrip di {ASSETS_DIR}.")


if __name__ == "__main__":
    process_all_notebook_assets()
