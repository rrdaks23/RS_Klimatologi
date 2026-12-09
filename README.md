<div align="center">

# 🛰️ Remote Sensing & Klimatologi (`RS_Klimatologi`)
### Portofolio WebGIS, Penginderaan Jauh, dan Pemodelan Iklim Berbasis Google Earth Engine & Machine Learning

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-GEE-28A745?style=for-the-badge&logo=googleearth&logoColor=white)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0EA5E9?style=for-the-badge&logo=githubpages&logoColor=white)](https://rrdaks23.github.io/RS_Klimatologi/)

--- 
**Dikembangkan oleh:** [Harun Al Rasyid (@rrdaks23)](https://github.com/rrdaks23)
</div>

## 📌 Ringkasan Repository

Repository **`RS_Klimatologi`** memuat kumpulan analisis komprehensif di bidang **Penginderaan Jauh (Remote Sensing)**, **Klimatologi Terapan**, dan **WebGIS**. Integrasi memanfaatkan **Google Earth Engine (GEE API)**, **Python Data Science (Pandas, Scipy, Seaborn, Matplotlib)**, serta algoritma **Machine Learning & Deep Learning (XGBoost, LightGBM, Random Forest, SVR, LSTM)** untuk pemodelan spasial-temporal presisi tinggi.

### 🔄 Alur Kerja Analisis Berbasis Cloud & GEE

```mermaid
graph LR
    A[Data Satelit: Sentinel-1/2, Landsat 8/9, ERA5-Land, CHIRPS, GPM] --> B[GEE Filtering & Masking Awan/Vapor]
    B --> C[Ekstraksi Indeks & Parameter Spasial: NDVI, LST, MNDWI, Slope/Aspect]
    C --> D[Korelasi Spasial-Temporal & Koreksi Bias EQM]
    D --> E[Pemodelan Prediktif Machine Learning & LSTM]
    E --> F[Visualisasi Dashboard Interaktif WebGIS & Ekspor Raster Drive]
```

---

## 📂 Daftar Modul Analisis & Jupyter Notebook

| No | File Notebook | Deskripsi & Dataset | Akses Colab |
|---|---|---|---|
| **01** | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Analisis Urban Heat Island (UHI) Kota Payakumbuh 2018 vs 2026. Ekstraksi NDVI Sentinel-2 (10m) & LST Landsat 8/9 (30m), kuantifikasi perubahan area (ha), serta korelasi Pearson spasial-temporal. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [`02_solar_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | Penilaian Kesesuaian Lahan PLTS Skala Besar 50 Ha di Kalimantan. Integrasi ERA5-Land (GHI, Ta, W10, RH), Sentinel-2 (NDVI, NDMI), Dynamic World V1, Sentinel-1 SAR, Landsat 9 LST, SRTM Topografi, dan Proximity Geoteknik. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |
| **03** | [`03_Das_Cileungsi.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | Koreksi Bias Presipitasi Satelit Empirical Quantile Mapping (EQM) Sub-DAS Cileungsi (2019–2025). Menggabungkan CHIRPS Daily, GPM IMERG V07 (RAINHHMX), ERA5-Land, dan stasiun hidrometeorologi lapangan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Analisis Kelayakan Fisika PLTS Terapung (FPV) Danau Talang. Menggunakan JRC Water, Copernicus DEM 30m (pencahayaan kaldera), Sentinel-2 (MNDWI/NDTI), Sentinel-1, Landsat 8/9 LST, ERA5-Land, VIIRS Nighttime, dan Deep Learning LSTM. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Hasil Analisis & Visualisasi

### 🏙️ 01. Urban Heat Island (UHI) Payakumbuh (2018 - 2026)
- **Folder Output**: `docs/assets/01_uhi_payakumbuh_2018-2026/`  
- **Deskripsi Visual**: Perbandingan tutupan vegetasi (NDVI Sentinel-2) dan suhu permukaan tanah (LST Landsat 8/9), matriks korelasi Pearson, serta peta selisih (change detection) peningkatan suhu perkotaan.

![01_UHI_Payakumbuh_2018-2026 — Output Grafik #01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #02](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #03](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_03.png)
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #04](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_04.png)

---

### ☀️ 02. Analisis Kesesuaian PLTS Kalimantan (50 Ha)
- **Folder Output**: `docs/assets/02_solar_kalimantan/`  
- **Status Output**: Direktori siap menampung hasil pemetaan Machine Learning (XGBoost/LightGBM) & kriteria overlay geoteknik/gambut.

---

### 🌊 03. Koreksi Bias Presipitasi & Hidroklimatologi DAS Cileungsi
- **Folder Output**: `docs/assets/03_das_cileungsi/`  
- **Deskripsi Visual**: Scatter plot & kurva ECDF perbandingan curah hujan CHIRPS/GPM IMERG sebelum dan sesudah Empirical Quantile Mapping (EQM) terhadap stasiun observasi Bekasi.

![03_Das_Cileungsi — Output Grafik #01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![03_Das_Cileungsi — Output Grafik #02](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png)
![03_Das_Cileungsi — Output Grafik #03](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_03.png)

---

### ⚡ 04. Potensi PLTS Terapung Danau Talang (FPV)
- **Folder Output**: `docs/assets/04_analisis_potensi_plts_terapung_danau_talang/`  
- **Deskripsi Visual**: Estimasi efisiensi pendinginan air danau, efek pembayangan topografi kaldera Gunung Talang, tren deret waktu per kuartal (2020-2025), serta hasil prediksi Deep Learning (LSTM).

![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #02](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #03](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_03.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #04](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_04.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #05](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_05.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #06](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_06.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #07](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_07.png)

---

## 🛠️ Instalasi & Cara Penggunaan

### 1. Clone Repository
```bash
git clone https://github.com/rrdaks23/RS_Klimatologi.git
cd RS_Klimatologi
```

### 2. Setup Environment Python
```bash
python -m venv venv
source venv/bin/activate  # Untuk Linux/macOS
# venv\Scripts\activate   # Untuk Windows

pip install -r requirements.txt
```

### 3. Autentikasi Google Earth Engine
```python
import ee
ee.Authenticate()
ee.Initialize(project='YOUR_GEE_PROJECT_ID')
```

---

## 👤 Penulis & Lisensi

* **Peneliti & Developer**: [Harun Al Rasyid (@rrdaks23)](https://github.com/rrdaks23)
* **Kepemilikan Project ID GEE**: `collaboration-512712`, `swat-klim03`, `tplh2021`
* **Lisensi**: MIT License — Silakan gunakan dan kembangkan untuk riset & publikasi ilmiah.
