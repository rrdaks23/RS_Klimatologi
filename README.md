<div align="center">

# 🌍 Remote Sensing & Klimatologi (`RS_Klimatologi`)

<b>Kumpulan analisis geospasial, klimatologi terapan, pemodelan energi terbarukan, dan hidrometeorologi berbasis Google Earth Engine (GEE) & Machine Learning.</b>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Google%20Earth%20Engine-GEE-green?style=for-the-badge&logo=googleearth&logoColor=white" alt="Google Earth Engine">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-orange?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter Notebook">
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--Learn%20%7C%20XGBoost%20%7C%20TensorFlow-yellow?style=for-the-badge&logo=tensorflow&logoColor=white" alt="Machine Learning">
  <img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge" alt="License">
</p>

</div>

---

## 📌 Pengantar

Repository **`RS_Klimatologi`** berisi koleksi skrip dan notebook analisis penginderaan jauh (*remote sensing*) serta iklim terapan. Seluruh notebook dirancang untuk memproses citra satelit resolusi tinggi dan dataset iklim reanalisis global guna memecahkan berbagai permasalahan lingkungan, energi terbarukan, hidrologi DAS, serta dinamika iklim perkotaan.

### ✨ Fitur Utama
* **Pengolahan Cloud-Based GEE**: Integrasi penuh API Google Earth Engine Python (`ee`) dan `geemap` untuk pemrosesan dataset berskala petabyte.
* **Analisis Spasial & Temporal Multi-Sensor**: Gabungan citra optik (Sentinel-2, Landsat 8/9), radar SAR (Sentinel-1), thermal, dan data reanalisis iklim (ERA5-Land, CHIRPS, GPM IMERG).
* **Pemodelan Machine Learning & Deep Learning**: Penggunaan XGBoost, LightGBM, Random Forest, SVR, dan LSTM untuk prediksi potensi energi dan analisis kerentanan.
* **Koreksi Bias Hidrometeorologi**: Penerapan *Empirical Quantile Mapping* (EQM) untuk kalibrasi presipitasi satelit terhadap data pengamatan stasiun lapangan.

---

## 🔄 Alur Kerja Analisis

Berikut adalah gambaran umum alur kerja pemrosesan data geospasial dan klimatologi yang diterapkan dalam repository ini:

```mermaid
graph LR
    A[🛰️ Data Satelit & Iklim<br/>Sentinel, Landsat, CHIRPS, ERA5, GPM] --> B[⚙️ Preprocessing & GEE<br/>Cloud Masking, Indeks Spasial, Spatial Sampling]
    B --> C[📊 Analisis Spasial & Statistik<br/>EQM Bias Correction, Change Detection, Korelasi]
    B --> D[🤖 Pemodelan ML / DL<br/>XGBoost, Random Forest, SVR, LSTM]
    C --> E[📈 Visualisasi & Export<br/>Peta Interaktif, Plot Deret Waktu, Raster Drive]
    D --> E
```

---

## 📚 Daftar Modul & Notebook

Berikut adalah seluruh notebook yang tersedia di dalam repository ini:

| No. | Notebook / Modul | Deskripsi & Dataset Utama | Akses Colab |
| :---: | :--- | :--- | :---: |
| **01** | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Analisis Urban Heat Island (UHI) & Dinamika Vegetasi Kota Payakumbuh (2018 vs 2026)**<br/>Menganalisis pergeseran suhu permukaan (*Land Surface Temperature* / LST) dan dinamika kerapatan vegetasi (NDVI), mengkuantifikasi luas degradasi/pemulihan vegetasi dalam hektar, menguji korelasi spasial-temporal Pearson, serta mengekspor GeoTIFF multi-layer 10m ke Google Drive.<br/>**Dataset:** Sentinel-2 SR Harmonized (NDVI 10m), Landsat 8 & 9 L2 (LST 30m). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [`02_solar_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | **Studi Kesesuaian Lahan & Pemodelan Potensi PLTS Skala Besar di Kalimantan (50 Ha)**<br/>Mengintegrasikan data iklim harian, tutupan lahan, orientasi topografi surya, jarak infrastruktur, serta analisis kerentanan tanah lunak/gambut menggunakan algoritma Machine Learning (XGBoost, LightGBM).<br/>**Dataset:** ERA5-Land (GHI, Ta, W10, RH, Presipitasi), Sentinel-2 (NDVI, NDMI), Dynamic World V1 (LULC), Sentinel-1 SAR (VV/VH), Landsat 9 LST, SRTM DEM 30m, OpenLandMap (Organic Carbon & Clay Fraction). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |
| **03** | [`03_Das_Cileungsi.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **Ekstraksi Presipitasi & Koreksi Bias Hidrometeorologi DAS Cileungsi**<br/>Ekstraksi deret waktu presipitasi harian dan variabel iklim multi-grid, pemrosesan puncak intensitas presipitasi bulanan (RAINHHMX), serta koreksi bias kuantil empiris (*Empirical Quantile Mapping* - EQM) terkalibrasi data observasi stasiun lapangan.<br/>**Dataset:** CHIRPS Daily (5.5 km), GPM IMERG V07 (RAINHHMX 11 km), ERA5-Land Daily (Suhu, Radiasi, Kelembapan, Angin), SRTM DEM, Data Stasiun Bekas/Lapangan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Analisis Potensi & Kelayakan PLTS Terapung (Floating PV) Danau Talang**<br/>Evaluasi dinamika luasan air permanen (kuota 20% Permen PUPR No. 7/2023), analisis pembayangan topografi kaldera gunung api, neraca termal air-darat, serta pemodelan prediksi energi fisika-ML (Random Forest, SVR, Gradient Boosting) & Deep Learning (LSTM).<br/>**Dataset:** JRC Global Surface Water, Copernicus DEM GLO30, Sentinel-2 (MNDWI, NDTI), Sentinel-1 SAR (VV), Landsat 8/9 LST, ERA5-Land Monthly, VIIRS Nighttime Lights (Infrastruktur 100 km). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🚀 Cara Penggunaan

### 1. Jalankan Langsung via Google Colab (Direkomendasikan)
Cara termudah untuk menjalankan notebook adalah dengan mengeklik tombol **Open In Colab** pada tabel di atas.
* Pastikan Anda telah memiliki akun Google Cloud yang sudah terhubung dengan **Google Earth Engine (GEE)**.
* Saat pertama kali menjalankan sel kode, skrip akan meminta autentikasi akun Google Earth Engine Anda (`ee.Authenticate()`).

### 2. Jalankan secara Lokal (*Local Setup*)

1. **Clone repository ini:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Buat virtual environment (opsional tetapi disarankan):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Untuk Linux/macOS
   # venv\Scripts\activate   # Untuk Windows
   ```

3. **Install pustaka (*dependencies*) yang dibutuhkan:**
   ```bash
   pip install earthengine-api geemap pandas numpy matplotlib seaborn scipy scikit-learn xgboost lightgbm tensorflow pymannkendall statsmodels tabulate openpyxl geopandas shapely
   ```

4. **Inisialisasi Google Earth Engine di CLI:**
   ```bash
   earthengine authenticate
   ```

5. **Buka Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

---

## 🛠️ Pustaka & Teknologi Utama

- **Google Earth Engine API (`ee`) & `geemap`**: Akses dan pengolahan data geospasial berbasis awan.
- **Data Manipulation & Analysis**: `pandas`, `numpy`, `scipy`, `statsmodels`, `pymannkendall`.
- **Machine Learning & Deep Learning**: `scikit-learn`, `xgboost`, `lightgbm`, `tensorflow` (Keras).
- **Visualisasi Data**: `matplotlib`, `seaborn`, `folium`.

---

## 👨‍💻 Penulis & Kredit

Dikembangkan oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23)).

> 💡 *Jika Anda menggunakan skrip atau ide dari repository ini untuk penelitian atau proyek akademis, dipersilakan memberikan bintang (⭐) pada repository ini atau mencantumkan referensi ke repository `rrdaks23/RS_Klimatologi`.*
