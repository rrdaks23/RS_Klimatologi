import json
import html


def render_project_detail_page(config: dict, project: dict, nb_meta: dict) -> str:
    title = html.escape(project["title"])
    loc = html.escape(project["location_name"])
    sensors_html = "".join(
        f'<span class="px-2.5 py-1 text-xs rounded-full bg-sky-950 text-sky-300 border border-sky-700/50">{html.escape(s)}</span>'
        for s in project.get("sensors", [])
    )

    fallback_notice = ""
    if nb_meta.get("is_fallback"):
        fallback_notice = f"""
        <div class="rounded-xl p-4 badge-fallback text-xs space-y-1">
          <div class="font-bold uppercase tracking-wider">Mode Input Manual / Laporan Singkat Aktif</div>
          <p>Dirangkum otomatis oleh Gemini AI dari folder input <code>{html.escape(nb_meta.get('input_folder', ''))}/</code>.</p>
        </div>
        """

    assets_cards = []
    for item in nb_meta.get("assets", []):
        web_rel = f"../{item['web_path']}"
        cap = html.escape(item["caption"])
        if item["type"] == "image":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4">
              <img src="{web_rel}" alt="{cap}" class="asset-thumb mb-3">
              <p class="text-xs text-sky-400 font-mono">{html.escape(item['filename'])}</p>
              <p class="text-sm text-slate-200 mt-1">{cap}</p>
            </div>
            """)
        elif item["type"] == "map":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4 col-span-full">
              <p class="text-sm font-semibold text-sky-300 mb-2">{cap}</p>
              <iframe src="{web_rel}" class="w-full h-96 rounded-lg border border-sky-800/50"></iframe>
            </div>
            """)

    gallery_html = (
        f'<div class="grid grid-cols-1 md:grid-cols-2 gap-6">{"".join(assets_cards)}</div>'
        if assets_cards
        else f'<p class="text-sm text-slate-400 italic">Belum ada gambar. Unggah gambar hasil ke <code>{html.escape(nb_meta.get("input_folder", ""))}/</code>.</p>'
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — {html.escape(config['repo_name'])}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="../assets/css/webgis.css">
</head>
<body class="orbital-grid-bg min-h-screen flex flex-col">
  <nav class="border-b border-sky-900/60 bg-slate-950/90 backdrop-blur sticky top-0 z-30">
    <div class="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
      <a href="../index.html" class="text-sky-400 hover:text-sky-300 font-semibold text-sm flex items-center gap-2">
        &larr; Kembali ke WebGIS Klimatologi
      </a>
      <span class="text-xs font-mono text-sky-200/70">{html.escape(nb_meta['filename'])}</span>
    </div>
  </nav>

  <main class="max-w-6xl mx-auto px-6 py-10 flex-1 space-y-8">
    {fallback_notice}
    <header class="webgis-card rounded-2xl p-8">
      <div class="flex flex-wrap items-center gap-3 text-xs text-sky-400 font-semibold uppercase tracking-wider mb-2">
        <span>{html.escape(project['category'])}</span>
        <span>&bull;</span>
        <span>{loc} ({project['lat']:.4f}, {project['lon']:.4f})</span>
      </div>
      <h1 class="text-2xl md:text-4xl font-bold text-white">{title}</h1>
      <p class="text-slate-300 mt-3 leading-relaxed">{html.escape(project['summary'])}</p>
      <div class="flex flex-wrap gap-2 mt-5">{sensors_html}</div>
      <div class="flex flex-wrap gap-3 mt-6 pt-6 border-t border-sky-900/50">
        <a href="{nb_meta['github_url']}" target="_blank" class="px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-white text-sm font-medium">
          Lihat Kode di GitHub
        </a>
        <a href="{nb_meta['colab_url']}" target="_blank" class="px-4 py-2 rounded-lg bg-sky-600 hover:bg-sky-500 text-white text-sm font-medium">
          Buka di Google Colab
        </a>
      </div>
    </header>

    <section class="webgis-card rounded-2xl p-8 border-l-4 border-amber-500">
      <h2 class="text-xl font-bold text-amber-400 mb-3">Laporan Singkat Hasil Analisis</h2>
      <p class="text-slate-200 whitespace-pre-line leading-relaxed">{html.escape(project.get('brief_report', ''))}</p>
    </section>

    <section class="webgis-card rounded-2xl p-8">
      <h2 class="text-xl font-bold text-sky-400 mb-4">Metodologi &amp; Analisis Klimatologi</h2>
      <div class="prose prose-invert max-w-none text-slate-300 space-y-3 leading-relaxed">
        {project['methodology_html']}
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-bold text-white">Output Grafik &amp; Peta ({len(assets_cards)})</h2>
      {gallery_html}
    </section>
  </main>

  <footer class="border-t border-sky-900/50 py-6 text-center text-xs text-slate-400">
    {html.escape(config['repo_name'])} &mdash; Dikembangkan oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>
</body>
</html>
"""


def render_home_page(config: dict, projects: list, nb_map: dict) -> str:
    total_assets = sum(len(nb_map[p["slug"]].get("assets", [])) for p in projects if p["slug"] in nb_map)
    categories = sorted({p["category"] for p in projects})

    cat_buttons = ['<button data-filter="ALL" class="filter-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-sky-600 text-white">Semua Modul</button>']
    for c in categories:
        cat_buttons.append(
            f'<button data-filter="{html.escape(c)}" class="filter-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-sky-800/60 text-sky-200 hover:bg-sky-900/60">{html.escape(c)}</button>'
        )

    site_buttons = []
    project_cards = []
    gallery_sections = []

    for p in projects:
        slug = p["slug"]
        meta = nb_map.get(slug, {})
        title = html.escape(p["title"])
        loc = html.escape(p["location_name"])
        cat = html.escape(p["category"])
        is_fb = meta.get("is_fallback", False)

        site_buttons.append(f"""
        <button onclick="flyToSite('{slug}')" class="text-left p-3.5 rounded-xl bg-sky-950/60 hover:bg-sky-900/70 border border-sky-800/60 transition">
          <div class="text-xs text-sky-400 font-semibold">{loc}</div>
          <div class="text-sm font-bold text-white truncate">{title}</div>
          <div class="text-[11px] font-mono text-sky-200/60 mt-0.5">Lat: {p['lat']:.3f}, Lon: {p['lon']:.3f}</div>
        </button>
        """)

        sensors_badges = "".join(
            f'<span class="px-2 py-0.5 text-[11px] rounded bg-sky-950 text-sky-300 border border-sky-800/60">{html.escape(s)}</span>'
            for s in p.get("sensors", [])[:4]
        )

        fb_badge = (
            '<span class="px-2 py-0.5 text-[10px] rounded badge-fallback font-semibold">Laporan Manual</span>'
            if is_fb else ""
        )

        project_cards.append(f"""
        <article class="module-card webgis-card rounded-2xl p-6 flex flex-col justify-between" data-category="{cat}">
          <div>
            <div class="flex items-center justify-between gap-2 text-xs text-sky-400 font-semibold mb-2">
              <span>{cat}</span>
              <div class="flex items-center gap-1.5">{fb_badge}<span class="font-mono text-slate-400">{html.escape(meta.get('filename', ''))}</span></div>
            </div>
            <h3 class="text-lg font-bold text-white">{title}</h3>
            <p class="text-xs text-teal-300 mt-1">{loc}</p>
            <p class="text-sm text-slate-300 mt-3">{html.escape(p['summary'])}</p>
            <div class="mt-3 p-3 rounded-lg bg-sky-950/50 border border-sky-900/60 text-xs text-sky-100/90">
              <strong class="text-amber-400 block mb-1">Laporan Singkat:</strong>
              {html.escape(p.get('brief_report', ''))}
            </div>
            <div class="flex flex-wrap gap-1.5 mt-4">{sensors_badges}</div>
          </div>
          <div class="mt-6 pt-4 border-t border-sky-900/50 flex flex-wrap gap-2">
            <a href="projects/{slug}.html" class="px-3 py-1.5 rounded-lg bg-sky-600 hover:bg-sky-500 text-white text-xs font-semibold">
              Buka Laporan &amp; Detail
            </a>
            <button onclick="flyToSite('{slug}')" class="px-3 py-1.5 rounded-lg bg-teal-900/70 hover:bg-teal-800 text-teal-200 text-xs font-medium">
              Terbang ke Peta
            </button>
            <a href="{meta.get('colab_url', '#')}" target="_blank" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-medium">
              Colab
            </a>
          </div>
        </article>
        """)

        items = meta.get("assets", [])
        item_cards = []
        for it in items:
            if it["type"] == "image":
                item_cards.append(f"""
                <div class="webgis-card rounded-xl p-3">
                  <img src="{it['web_path']}" alt="{html.escape(it['caption'])}" class="asset-thumb mb-2">
                  <div class="text-xs font-mono text-sky-400">{html.escape(it['filename'])}</div>
                  <div class="text-xs text-slate-300">{html.escape(it['caption'])}</div>
                </div>
                """)

        gallery_content = (
            f'<div class="grid grid-cols-1 md:grid-cols-3 gap-4">{"".join(item_cards)}</div>'
            if item_cards
            else f'<p class="text-xs text-slate-400">Belum ada gambar. Unggah gambar hasil ke <code>{html.escape(meta.get("input_folder", ""))}/</code> untuk ditampilkan otomatis di sini.</p>'
        )

        gallery_sections.append(f"""
        <div class="border-l-4 border-sky-500 pl-4 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h3 class="text-lg font-bold text-white">{title}</h3>
            <span class="text-xs font-mono text-sky-300/80">Input: {html.escape(meta.get('input_folder', ''))}/ &rarr; Web: docs/assets/{slug}/</span>
          </div>
          <p class="text-xs text-slate-300 bg-sky-950/40 p-3 rounded-lg border border-sky-900/50">{html.escape(p.get('brief_report', ''))}</p>
          {gallery_content}
        </div>
        """)

    study_sites_json = json.dumps([
        {
            "slug": p["slug"],
            "title": p["title"],
            "location_name": p["location_name"],
            "lat": p["lat"],
            "lon": p["lon"],
            "summary": p["summary"],
            "is_fallback": nb_map.get(p["slug"], {}).get("is_fallback", False),
            "colab_url": nb_map.get(p["slug"], {}).get("colab_url", "#"),
        }
        for p in projects
    ], ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(config['site_title'])}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <link rel="stylesheet" href="assets/css/webgis.css">
</head>
<body class="orbital-grid-bg min-h-screen flex flex-col">
  <header class="hero-atmosphere">
    <div class="max-w-7xl mx-auto px-6 py-14 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
      <div class="lg:col-span-7 space-y-4">
        <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-sky-950 text-sky-300 border border-sky-600/60">
          Satellite Earth Observation &amp; Climatology WebGIS
        </span>
        <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight">
          {html.escape(config['site_title'])}
        </h1>
        <p class="text-sky-100/80 text-base md:text-lg max-w-2xl leading-relaxed">
          {html.escape(config['site_subtitle'])}
        </p>
        <div class="flex flex-wrap gap-3 pt-2">
          <a href="#webgis-section" class="px-5 py-2.5 rounded-xl bg-sky-600 hover:bg-sky-500 text-white font-semibold text-sm shadow-lg shadow-sky-950">
            Jelajahi Peta Satelit Esri
          </a>
          <a href="https://github.com/{html.escape(config['repo_owner'])}/{html.escape(config['repo_name'])}" target="_blank" class="px-5 py-2.5 rounded-xl bg-sky-950/90 hover:bg-sky-900 border border-sky-700/60 text-sky-200 font-semibold text-sm">
            Repository GitHub
          </a>
        </div>
      </div>

      <!-- Ilustrasi Satelit & Atmosfer -->
      <div class="lg:col-span-5 flex flex-col items-center gap-4">
        <svg viewBox="0 0 260 170" class="w-64 h-40 satellite-float" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="130" cy="185" r="95" fill="url(#earthGrad)" stroke="#38bdf8" stroke-width="1.5" stroke-opacity="0.5"/>
          <path d="M95 105 L130 62 L165 105 Z" fill="#38bdf8" fill-opacity="0.14" class="radar-pulse"/>
          <rect x="35" y="45" width="58" height="26" rx="3" fill="#0284c7" stroke="#7dd3fc" stroke-width="1.5"/>
          <line x1="54" y1="45" x2="54" y2="71" stroke="#bae6fd" stroke-width="1"/>
          <line x1="74" y1="45" x2="74" y2="71" stroke="#bae6fd" stroke-width="1"/>
          <rect x="167" y="45" width="58" height="26" rx="3" fill="#0284c7" stroke="#7dd3fc" stroke-width="1.5"/>
          <line x1="186" y1="45" x2="186" y2="71" stroke="#bae6fd" stroke-width="1"/>
          <line x1="206" y1="45" x2="206" y2="71" stroke="#bae6fd" stroke-width="1"/>
          <line x1="93" y1="58" x2="112" y2="58" stroke="#94a3b8" stroke-width="3"/>
          <line x1="148" y1="58" x2="167" y2="58" stroke="#94a3b8" stroke-width="3"/>
          <rect x="112" y="42" width="36" height="32" rx="6" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
          <circle cx="130" cy="58" r="6" fill="#f59e0b"/>
          <defs>
            <radialGradient id="earthGrad" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(130 130) rotate(90) scale(95)">
              <stop stop-color="#0ea5e9" stop-opacity="0.45"/>
              <stop offset="1" stop-color="#040916" stop-opacity="0.9"/>
            </radialGradient>
          </defs>
        </svg>

        <div class="grid grid-cols-3 gap-3 w-full">
          <div class="webgis-card rounded-xl p-3 text-center">
            <div class="text-[11px] text-sky-300/80">Modul (.ipynb)</div>
            <div class="text-2xl font-extrabold text-sky-400">{len(projects)}</div>
          </div>
          <div class="webgis-card rounded-xl p-3 text-center">
            <div class="text-[11px] text-sky-300/80">Titik Kajian</div>
            <div class="text-2xl font-extrabold text-teal-400">{len(projects)}</div>
          </div>
          <div class="webgis-card rounded-xl p-3 text-center">
            <div class="text-[11px] text-sky-300/80">Grafik &amp; Peta</div>
            <div class="text-2xl font-extrabold text-amber-400">{total_assets}</div>
          </div>
        </div>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-6 py-12 space-y-14 flex-1 w-full">
    <section id="webgis-section" class="space-y-4">
      <div>
        <h2 class="text-2xl font-bold text-white">Peta Satelit Interaktif Wilayah Kajian Klimatologi</h2>
        <p class="text-sm text-sky-200/70">Basemap default menggunakan <strong>Esri World Imagery (Satelit)</strong>. Gunakan panel kanan atas peta untuk beralih ke Hybrid, Topografi, atau OpenStreetMap.</p>
      </div>
      <div id="webgis-map"></div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 pt-2">
        {"".join(site_buttons)}
      </div>
    </section>

    <section class="space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 class="text-2xl font-bold text-white">Katalog Riset &amp; Laporan Singkat</h2>
          <p class="text-sm text-sky-200/70">Filter berdasarkan parameter iklim atau cari judul/sensor satelit.</p>
        </div>
        <input id="module-search" type="text" placeholder="Cari CHIRPS, LST, ERA5, Payakumbuh..." class="px-4 py-2 rounded-xl bg-slate-950 border border-sky-800/60 text-sm text-white focus:outline-none focus:border-sky-400 w-full md:w-72">
      </div>
      <div class="flex flex-wrap gap-2">
        {"".join(cat_buttons)}
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {"".join(project_cards)}
      </div>
    </section>

    <section class="space-y-6">
      <div>
        <h2 class="text-2xl font-bold text-white">Galeri Visualisasi &amp; Laporan per Skrip</h2>
        <p class="text-sm text-sky-200/70">Klik gambar untuk memperbesar. Input manual tersedia di <code>research/outputs/&lt;nama_skrip&gt;/</code>.</p>
      </div>
      <div class="space-y-8">
        {"".join(gallery_sections)}
      </div>
    </section>
  </main>

  <footer class="border-t border-sky-900/50 py-8 text-center text-xs text-sky-200/60">
    {html.escape(config['repo_name'])} &bull; WebGIS Klimatologi &amp; Otomasi AI oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>

  <!-- Lightbox Modal -->
  <div id="img-lightbox" class="hidden fixed inset-0 z-50 bg-black/85 backdrop-blur-sm flex flex-col items-center justify-center p-6 cursor-zoom-out">
    <img id="lightbox-img" src="" alt="" class="max-h-[82vh] max-w-[92vw] rounded-lg border border-sky-500/50 shadow-2xl">
    <p id="lightbox-cap" class="text-sm text-sky-200 mt-3"></p>
  </div>

  <script>
    window.MAP_CENTER = {json.dumps(config['default_map_center'])};
    window.MAP_ZOOM = {config['default_map_zoom']};
    window.STUDY_SITES = {study_sites_json};
  </script>
  <script src="assets/js/webgis.js"></script>
</body>
</html>
"""
