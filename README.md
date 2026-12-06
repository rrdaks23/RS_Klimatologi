<div align="center">

# Remote Sensing & Klimatologi (`RS_Klimatologi`)

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-green.svg?logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Kompilasi alur kerja geospasial tingkat lanjut berbasis **Google Earth Engine (GEE)**, analitik iklim, dan pemodelan machine learning. Repository ini mencakup kajian dinamika *Urban Heat Island* (UHI), potensi energi terbarukan tenaga surya skala regional, hingga hidroklimatologi dan koreksi bias cuaca untuk pemodelan hidrologi DAS.

</div>

---

## 📌 Alur Kerja Analisis

```mermaid
graph LR
    A[Data Multumber: Satelit & Reanalisis] --> B[Preprocessing & Cloud Masking di GEE]
    B --> C[Ekstraksi Fitur Spatiotemporal & Indeks]
    C --> D[Analisis Statistik, ML & Koreksi Bias]
    D --> E[Visualisasi Interaktif & Ekspor Produk GeoTIFF/CSV]

    subgraph "Sumber Data"
        A1[Landsat 8/9 & Sentinel-2] --> A
        A2[ERA5-Land & CHIRPS / IMERG] --> A
        A3[Dynamic World, SRTM & S1 SAR] --> A
    end

    subgraph "Metode & Pemodelan"
        D1[Statistik Pearson & Deteksi Perubahan] --> D
        D2[Machine Learning Regresi/Klasifikasi] --> D
        D3[Empirical Quantile Mapping - EQM] --> D
    end
```

---

## 📚 Daftar Modul & Notebook

Berikut adalah modul analisis lengkap yang tersedia di dalam repositori:

| No | Modul / Notebook | Fokus Analisis & Sumber Daya Satelit / Iklim | Akses Langsung |
| :---: | :--- | :--- | :---: |
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Analisis Urban Heat Island (UHI) & Dinamika Vegetasi Kota Payakumbuh:**<br>• Menghitung dinamika LST (*Land Surface Temperature*) dan kerapatan vegetasi (NDVI).<br>• Analisis selisih multitemporal (2018 vs. 2026), matriks luas perubahan tutupan, serta uji korelasi Pearson.<br>• **Dataset:** `LANDSAT/LC08/C02/T1_L2`, `LANDSAT/LC09/C02/T1_L2`, `COPERNICUS/S2_SR_HARMONIZED`. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [02_solar_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | **Studi Kelayakan Lokasi PLTS Skala Besar di Kalimantan:**<br>• Integrasi multi-kriteria iklim radiasi (GHI, suhu, angin), optik (NDVI/NDMI), radar SAR kebasahan, geomorfometri lereng, jarak proksimitas, dan risiko geoteknik gambut.<br>• Rekayasa fitur lanjutan dan pemodelan machine learning (XGBoost/LightGBM).<br>• **Dataset:** `ECMWF/ERA5_LAND/DAILY_AGGR`, `COPERNICUS/S2_SR_HARMONIZED`, `COPERNICUS/S1_GRD`, `GOOGLE/DYNAMICWORLD/V1`, `USGS/SRTMGL1_003`, `OpenLandMap`, `JRC/GSW1_4/GlobalSurfaceWater`. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |
| 3 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **Ekstraksi Hidroklimatologi & Koreksi Bias Grid DAS Cileungsi:**<br>• Pipeline ekstraksi time-series meteorologi harian multi-grid (suhu, angin, radiasi, kelembapan, presipitasi harian & intensitas sub-harian RAINHHMX).<br>• Koreksi bias satelit terhadap observasi stasiun permukaan menggunakan *Empirical Quantile Mapping* (EQM) untuk input model hidrologi (SWAT).<br>• **Dataset:** `UCSB-CHG/CHIRPS/DAILY`, `NASA/GPM_L3/IMERG_V07`, `ECMWF/ERA5_LAND/DAILY_AGGR`, `USGS/SRTMGL1_003`. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |

---

## 🚀 Cara Penggunaan

### 1. Menjalankan via Google Colab (Direkomendasikan)
Klik tombol **Open in Colab** pada tabel di atas untuk langsung membuka notebook di lingkungan cloud Google Colab tanpa konfigurasi awal yang rumit. Pastikan Anda memiliki akun [Google Earth Engine](https://earthengine.google.com/) yang aktif untuk autentikasi API.

### 2. Menjalankan di Lingkungan Lokal

1. **Clone repository:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Buat virtual environment dan aktifkan:**
   ```bash
   python -m venv venv
   # Di Linux / macOS:
   source venv/bin/activate
   # Di Windows:
   venv\Scripts\activate
   ```

3. **Instal pustaka yang dibutuhkan:**
   ```bash
   pip install earthengine-api geemap pandas numpy scipy matplotlib seaborn geopandas xgboost lightgbm folium
   ```

4. **Autentikasi Google Earth Engine:**
   ```bash
   earthengine authenticate
   ```

5. **Jalankan Jupyter Notebook:**
   ```bash
   jupyter lab
   # atau
   jupyter notebook
   ```

---

## 👨‍💻 Kontributor & Pengembang

Proyek ini dikembangkan dan dikelola oleh:

* **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
  *Remote Sensing, GIS & Climatology Specialist*
