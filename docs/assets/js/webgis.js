document.addEventListener("DOMContentLoaded", () => {
  // 1. Peta Interaktif Esri World Imagery (Satelit) sebagai Basemap Utama
  const mapEl = document.getElementById("webgis-map");
  if (mapEl && typeof L !== "undefined" && window.STUDY_SITES) {
    const map = L.map("webgis-map").setView(window.MAP_CENTER || [-2.2, 116.5], window.MAP_ZOOM || 5);

    const esriSatellite = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 19, attribution: "Tiles &copy; Esri &mdash; Source: Esri, Maxar, Earthstar Geographics" }
    );

    const esriHybrid = L.layerGroup([
      L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", { maxZoom: 19 }),
      L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}", { maxZoom: 19 })
    ]);

    const esriTopo = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 19, attribution: "Tiles &copy; Esri" }
    );

    const osmStandard = L.tileLayer(
      "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
      { maxZoom: 19, attribution: "&copy; OpenStreetMap contributors" }
    );

    esriSatellite.addTo(map);
    L.control.layers(
      {
        "Esri Satelit (World Imagery)": esriSatellite,
        "Esri Satelit + Label Wilayah": esriHybrid,
        "Esri Topografi & Elevasi": esriTopo,
        "OpenStreetMap": osmStandard
      },
      null,
      { position: "topright", collapsed: false }
    ).addTo(map);

    L.control.scale({ imperial: false, position: "bottomleft" }).addTo(map);

    const markersBySlug = {};
    window.STUDY_SITES.forEach((site) => {
      const markerColor = site.is_fallback ? "#f59e0b" : "#38bdf8";
      const marker = L.circleMarker([site.lat, site.lon], {
        radius: 10,
        fillColor: markerColor,
        color: "#f0f9ff",
        weight: 2.5,
        opacity: 1,
        fillOpacity: 0.9
      }).addTo(map);

      marker.bindPopup(`
        <div class="p-1.5 min-w-[230px]">
          <span class="text-[11px] uppercase tracking-wider text-sky-400 font-bold">${site.location_name}</span>
          <h4 class="font-bold text-sm mt-0.5 text-white">${site.title}</h4>
          <p class="text-xs text-slate-300 mt-1">${site.summary}</p>
          <div class="mt-2.5 flex gap-2 text-xs">
            <a href="projects/${site.slug}.html" class="px-2.5 py-1 bg-sky-600 hover:bg-sky-500 text-white font-semibold rounded">Detail &amp; Laporan</a>
            <a href="${site.colab_url}" target="_blank" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded">Colab</a>
          </div>
        </div>
      `);
      markersBySlug[site.slug] = { marker, site };
    });

    window.flyToSite = (slug) => {
      const target = markersBySlug[slug];
      if (!target) return;
      map.flyTo([target.site.lat, target.site.lon], 11, { duration: 1.5 });
      target.marker.openPopup();
      document.getElementById("webgis-section")?.scrollIntoView({ behavior: "smooth" });
    };
  }

  // 2. Pencarian & Filter Interaktif Modul Klimatologi
  const searchInput = document.getElementById("module-search");
  const filterButtons = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".module-card");
  let activeCat = "ALL";

  function applyFilters() {
    const query = (searchInput?.value || "").toLowerCase().trim();
    cards.forEach((card) => {
      const cat = card.getAttribute("data-category") || "";
      const text = card.innerText.toLowerCase();
      const matchCat = activeCat === "ALL" || cat === activeCat;
      const matchText = !query || text.includes(query);
      card.style.display = matchCat && matchText ? "flex" : "none";
    });
  }

  searchInput?.addEventListener("input", applyFilters);
  filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterButtons.forEach((b) => b.classList.remove("bg-sky-600", "text-white"));
      btn.classList.add("bg-sky-600", "text-white");
      activeCat = btn.getAttribute("data-filter") || "ALL";
      applyFilters();
    });
  });

  // 3. Lightbox Modal untuk Memperbesar Grafik/Citra
  const modal = document.getElementById("img-lightbox");
  const modalImg = document.getElementById("lightbox-img");
  const modalCap = document.getElementById("lightbox-cap");
  document.querySelectorAll(".asset-thumb").forEach((img) => {
    img.addEventListener("click", () => {
      if (!modal || !modalImg) return;
      modalImg.src = img.src;
      if (modalCap) modalCap.textContent = img.alt || "";
      modal.classList.remove("hidden");
    });
  });
  modal?.addEventListener("click", () => modal.classList.add("hidden"));
});
