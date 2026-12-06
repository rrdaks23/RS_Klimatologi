<div align="center">

# Remote Sensing & Klimatologi (`RS_Klimatologi`)

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-green.svg?logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
[![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg?logo=jupyter&logoColor=white)](https://jupyter.org/)

Repository komprehensif untuk pengolahan citra satelit, analisis geospasial multitemporal, pemodelan iklim mikro perkotaan (UHI), serta studi kesesuaian lahan energi terbarukan berbasis machine learning dan Google Earth Engine (GEE).

</div>

---

## Alur Kerja Analisis

Berikut adalah gambaran umum alur kerja terintegrasi yang diterapkan di repositori ini, mulai dari akuisisi data satelit multikonsorsium hingga inferensi spasial dan ekspor hasil analisis:

```mermaid
graph LR
    A[Koleksi Citra Satelit & Reanalisis<br/>Sentinel-1/2, Landsat 8/9, ERA5-Land, SRTM] --> B[Preprocessing & Cloud Masking<br/>QA60, QA_PIXEL, Median Compositing]
    B --> C[Ekstraksi Fitur & Parameter Spasial<br/>NDVI, NDMI, LST, Slope, Aspect, Proximity]
    C --> D[Analisis Spasial & Pemodelan Data<br/>Change Detection, Korelasi Pearson, ML Scoring]
    D --> E[Visualisasi & Ekspor<br/>Peta Interaktif geemap & Ekspor GeoTIFF ke Drive]
```

---

## Daftar Modul & Notebook

Seluruh modul notebook dirancang agar dapat dieksekusi langsung di Google Colab menggunakan infrastruktur cloud Google Earth Engine API:

| No | Modul / Notebook | Deskripsi & Dataset yang Digunakan | Akses Interaktif |
|:--:|---|---|:---:|
| 1 | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Analisis Urban Heat Island (UHI) dan deteksi perubahan tutupan vegetasi di Kota Payakumbuh rentang tahun 2018 vs 2026. Mencakup pemodelan korelasi Pearson multivariat LST-NDVI, kuantifikasi luas area degradasi/pemulihan (ha), serta ekspor layer GeoTIFF multi-band.<br>• **Dataset:** `COPERNICUS/S2_SR_HARMONIZED` (Sentinel-2 10m), `LANDSAT/LC08/C02/T1_L2` & `LANDSAT/LC09/C02/T1_L2` (Thermal ST_B10). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [`02_solar_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | Pemodelan kesesuaian tapak PLTS skala utilitas (50+ ha) di Pulau Kalimantan mengintegrasikan parameter multikriteria: iklim, biogeofisik, geomorfologi, dan risiko geoteknik berbasis Machine Learning (XGBoost/LightGBM).<br>• **Dataset:** `ECMWF/ERA5_LAND/DAILY_AGGR` (GHI, Ta, RH, Wind, Presipitasi), `COPERNICUS/S2_SR_HARMONIZED` (NDVI, NDMI), `GOOGLE/DYNAMICWORLD/V1`, `COPERNICUS/S1_GRD` (SAR Dual-Pol), `LANDSAT/LC09/C02/T1_L2` (LST), `USGS/SRTMGL1_003` (Elevasi, Slope, Aspect), `JRC/GSW1_4/GlobalSurfaceWater`, `UMD/hansen/global_forest_change`, `OpenLandMap` (SOC & Clay Fraction). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |

---

## Cara Penggunaan

### 1. Menjalankan Langsung via Google Colab
1. Klik badge **Open In Colab** pada modul yang ingin dijalankan di tabel atas.
2. Pastikan akun Google Anda telah terdaftar dan memiliki akses ke [Google Earth Engine](https://earthengine.google.com/).
3. Sesuaikan parameter `project` pada fungsi `ee.Initialize(project='project-anda')` dengan ID Google Cloud Project milik Anda.
4. Jalankan sel kode secara berurutan (*Runtime > Run all*).

### 2. Menjalankan di Lingkungan Lokal

1. **Clone repository ini ke komputer lokal Anda:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Buat virtual environment dan aktifkan:**
   ```bash
   python -m venv venv
   # Di Windows:
   venv\Scripts\activate
   # Di Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependensi yang diperlukan:**
   ```bash
   pip install earthengine-api geemap numpy pandas scipy matplotlib seaborn geopandas xgboost lightgbm folium
   ```

4. **Autentikasi Google Earth Engine:**
   ```bash
   earthengine authenticate
   ```

5. **Jalankan Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

---

## Pengembang

Dikembangkan dan dikelola oleh:

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Fokus Riset: Analisis Geospasial Spasio-Temporal, Sains Iklim, Remote Sensing Terapan, dan Pemodelan Berbasis Machine Learning.*
