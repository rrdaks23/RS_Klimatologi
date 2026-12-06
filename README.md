<div align="center">
  <h1>🌍 Remote Sensing & Klimatologi (<code>RS_Klimatologi</code>)</h1>
  <p>Repositori komputasi geospasial dan analisis klimatologi terapan berbasis citra satelit multi-sensor menggunakan Google Earth Engine (GEE), Python, dan algoritma Machine Learning.</p>

  [![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-4285F4?style=for-the-badge&logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
  [![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
  [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)
</div>

---

## 📌 Deskripsi Proyek

Repositori **`RS_Klimatologi`** berisi kumpulan alur kerja (*workflows*), pemodelan komputasi spasial, serta analisis statistik temporal untuk studi lingkungan dan iklim. Analisis berfokus pada integrasi citra optik multispektral, radar aperture sintetis (SAR), data termal, reanalisis iklim global, dan data topografi guna memecahkan tantangan lingkungan nyata seperti fenomena pemanasan perkotaan (*Urban Heat Island*) hingga evaluasi spasial potensi energi terbarukan (PLTS).

---

## 🔄 Alur Kerja Analisis

Pemrosesan data dalam repositori ini dirancang secara modular dan memanfaatkan komputasi awan skala besar (*cloud computing*) melalui Google Earth Engine:

```mermaid
graph LR
    A[Akuisisi Data Multi-Sensor<br/>Landsat, Sentinel-1/2, ERA5, SRTM] --> B[Preprocessing & Cloud Masking<br/>QA Pixel, QA60, Radiometric Corr]
    B --> C[Ekstraksi Parameter Spasial<br/>NDVI, LST, GHI, Slope, SAR VV/VH]
    C --> D[Analisis Spatiotemporal & ML<br/>Korelasi Pearson, Change Detection, Multi-Criteria]
    D --> E[Visualisasi Interaktif & Ekspor<br/>Geemap Hybrid, GeoTIFF Google Drive]
```

---

## 📂 Daftar Modul & Notebook

Berikut adalah katalog notebook analisis yang tersedia di dalam repositori:

| No | File Notebook | Ringkasan Analisis & Dataset | Eksekusi di Colab |
|:--:|:---|:---|:---:|
| 1 | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Analisis Urban Heat Island (UHI) & Dinamika Vegetasi (2018 vs 2026) Kota Payakumbuh**<br>• Menghitung dinamika suhu permukaan tanah (*Land Surface Temperature* / LST) dan kerapatan vegetasi (*NDVI*).<br>• Deteksi perubahan spasial (*change detection*) dengan kuantifikasi luasan (hektar) kategori degradasi/pemulihan tutupan hijau.<br>• Uji korelasi statistik Pearson ganda (NDVI vs LST per tahun dan korelasi antar-tahun).<br>• **Dataset**: *Sentinel-2 SR Harmonized* (10 m), *Landsat 8 & 9 Collection 2 Tier 1 L2* (30 m). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [`02_solar_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | **Kesesuaian Lahan Terpadu PLTS Skala Besar di Pulau Kalimantan**<br>• Ekstraksi parameter iklim multi-tahun: radiasi matahari global (*Global Horizontal Irradiance* / GHI), variabilitas harian (*CV GHI*), suhu udara (*Ta*), kelembapan relatif (*RH* via formula Magnus-Tetens), kecepatan angin (*W10*), dan curah hujan.<br>• Integrasi multi-kriteria: optik Sentinel-2 (NDVI, NDMI), radar Sentinel-1 SAR (rasio VV/VH), tutupan lahan dinamis Google Dynamic World, LST Landsat 9, topografi SRTM (elevasi, lereng, *aspect* radiasi khatulistiwa), jarak kedekatan infrastruktur/air/hutan, serta faktor kerentanan geoteknik gambut (*Soil Organic Carbon* & *Clay*).<br>• **Dataset**: *ECMWF ERA5-Land Daily Aggregated*, *Sentinel-2 SR*, *Sentinel-1 GRD*, *Dynamic World V1*, *Landsat 9 L2*, *SRTMGL1_003*, *Hansen Forest Change*, *JRC Global Surface Water*, *OpenLandMap*. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |

---

## 🚀 Cara Penggunaan

### 1. Menjalankan Langsung via Google Colab (Direkomendasikan)
1. Klik tombol **Open In Colab** pada tabel modul di atas untuk notebook yang ingin dijalankan.
2. Pastikan Anda telah memiliki akun [Google Earth Engine](https://earthengine.google.com/) yang aktif.
3. Jalankan sel pertama untuk autentikasi dan inisialisasi GEE:
   ```python
   import ee
   ee.Authenticate()
   ee.Initialize(project='ID-PROJECT-GEE-ANDA')
   ```
4. Sesuaikan parameter path aset (jika menggunakan batas shapefile/AOI personal) dan jalankan seluruh sel secara berurutan.

### 2. Menjalankan di Lingkungan Lokal (*Local Environment*)

1. **Clone repository ini:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Buat dan aktifkan virtual environment:**
   ```bash
   python -m venv venv
   # Linux/macOS:
   source venv/bin/activate
   # Windows:
   venv\Scripts\activate
   ```

3. **Install paket dependensi yang dibutuhkan:**
   ```bash
   pip install earthengine-api geemap numpy pandas scipy matplotlib seaborn xgboost lightgbm geopandas shapely
   ```

4. **Autentikasi GEE CLI:**
   ```bash
   earthengine authenticate
   ```

5. **Buka Jupyter Lab atau Notebook:**
   ```bash
   jupyter lab
   ```

---

## 🛠️ Tumpukan Teknologi & Pustaka

- **Komputasi Cloud & Geospasial**: Google Earth Engine (`earthengine-api`), `geemap`, `geopandas`, `shapely`.
- **Analisis Data & Statistik**: `numpy`, `pandas`, `scipy`.
- **Machine Learning**: `xgboost`, `lightgbm`.
- **Visualisasi Data**: `matplotlib`, `seaborn`, `folium`.

---

## 👨‍💻 Kontributor & Pengembang

Dikembangkan dan dipelihara oleh:

**Harun Al Rasyid**  
GitHub: [@rrdaks23](https://github.com/rrdaks23)  
*Keahlian: Remote Sensing, Geocomputation, Climatology & Spatial Data Science*
