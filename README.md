<div align="center">

# 🌍 Remote Sensing & Klimatologi (`RS_Klimatologi`)
### *Earth Observation, Spatial Microclimate Analytics & Hydro-Meteorological Modeling*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-GEE_API-28A745?style=for-the-badge&logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Web Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0EA5E9?style=for-the-badge&logo=githubpages&logoColor=white)](https://rrdaks23.github.io/RS_Klimatologi/)

---

Repository ini berisi kumpulan analisis komprehensif **Penginderaan Jauh (Remote Sensing)** dan **Klimatologi Terapan** berbasis **Google Earth Engine (GEE)**, data observasi satelit multi-sensor (Sentinel-1/2, Landsat 8/9, GPM IMERG V07, CHIRPS, VIIRS), serta reanalisis iklim ECMWF ERA5-Land. Analisis mencakup identifikasi *Urban Heat Island* (UHI), potensi energi surya & PLTS Terapung (FPV), hingga koreksi bias hidrometeorologi tingkat DAS.

</div>

---

## 🔄 Alur Kerja Pemrosesan Spasial & Klimatologi

```mermaid
graph LR
    A[Data Satelit & Reanalisis<br/>Sentinel, Landsat, ERA5, CHIRPS] --> B[Google Earth Engine API<br/>Cloud Masking & Spectral Index]
    B --> C[Ekstraksi Parametrik<br/>NDVI, LST, GHI, MNDWI, SAR]
    C --> D[Pemodelan Fisika & ML<br/>Quantile Mapping, RF, SVR, LSTM]
    D --> E[Visualisasi Spasial & WebGIS<br/>Geemap, Matplotlib, GitHub Pages]
```

---

## 📚 Daftar Modul & Notebook Analisis

| No | Notebook & Deskripsi Analisis | Sensor & Dataset | Akses Colab |
| :---: | :--- | :--- | :---: |
| **01** | [**`01_UHI_Payakumbuh_2018-2026.ipynb`**](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb)<br/>Analisis dinamika *Urban Heat Island* (UHI) Kota Payakumbuh periode 2018 vs 2026. Mengkaji tutupan vegetasi (NDVI 10m) & suhu permukaan tanah (LST 30m), kuantifikasi area degradasi/pemulihan (Hektar), serta korelasi spasial-temporal Pearson. | **Sentinel-2 SR** (NDVI 10m)<br/>**Landsat 8/9 L2** (LST 30m)<br/>**GEE Asset SHP** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [**`02_solar_Kalimantan.ipynb`**](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb)<br/>Pemetaan kesesuaian lokasi Pembangkit Listrik Tenaga Surya (PLTS) skala besar (50 Ha) di seluruh daratan Kalimantan. Mengekstrak 1.200 titik sampel spasial mencakup radiasi surya (GHI), topografi, vegetasi, tutupan lahan, SAR VV/VH, serta indikator kerentanan geoteknik/gambut. | **ERA5-Land Daily** (GHI, Ta, W10)<br/>**Sentinel-1/2**, **Landsat 9**<br/>**Dynamic World V1**<br/>**OpenLandMap & SRTM** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |
| **03** | [**`03_Das_Cileungsi.ipynb`**](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb)<br/>Ekstraksi data iklim harian dan koreksi bias *Empirical Quantile Mapping* (EQM) presipitasi satelit terhadap stasiun penakar hujan lapangan di Sub-DAS Cileungsi (2019-2025). Mengolah indeks intensitas hujan ekstrem RAINHHMX GPM IMERG 12 bulan. | **CHIRPS Daily** (5.5 km)<br/>**GPM IMERG V07** (RAINHHMX)<br/>**ERA5-Land Daily** (Temp, Slr, Wnd)<br/>**SRTM 30m DEM** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [**`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`**](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb)<br/>Analisis potensi PLTS Terapung (*Floating Photovoltaic* / FPV) di Danau Talang, Sumatera Barat. Pemodelan fisika efisiensi pendinginan air danau (*water cooling effect*), analisis pembayangan kaldera Gunung Talang, kuota regulasi 20% Permen PUPR, serta prediksi daya listrik kuartalan dengan Machine Learning (RF, SVR, GBR, LSTM). | **Sentinel-2** (MNDWI, NDTI)<br/>**Sentinel-1 GRD** (VV)<br/>**Landsat Thermal** (LST Water)<br/>**ERA5-Land Monthly**<br/>**VIIRS Nighttime Lights** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Hasil Analisis Spasial

### 🔹 1. Analisis UHI & Dinamika Termal Kota Payakumbuh (2018–2026)

| Visualisasi Korelasi & Distribusi Spasial | Output Grafik | Output Grafik |
| :---: | :---: | :---: |
| ![UHI Output 01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png) | ![UHI Output 02](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png) | ![UHI Output 03](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_03.png) |
| *Korelasi NDVI vs LST 2018* | *Korelasi NDVI vs LST 2026* | *Pergeseran Pola Vegetasi Inter-annual* |

![UHI Output 04](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_04.png)
*Gambar: Perbandingan Selisih Suhu Permukaan (LST Difference) dan Klasifikasi Perubahan Vegetasi Kota Payakumbuh.*

---

### 🔹 2. Hidrometeorologi & Koreksi Bias DAS Cileungsi

| Koreksi Bias Hujan | Evaluasi Statistik Quantile | Profil Harian DAS |
| :---: | :---: | :---: |
| ![DAS Output 01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png) | ![DAS Output 02](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png) | ![DAS Output 03](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_03.png) |
| *Perbandingan CHIRPS Raw vs EQM Corrected* | *Kurva Empiris Quantile Matching Stasiun Bekasi* | *Time-Series Deret Waktu Iklim Harian Grid DAS* |

---

### 🔹 3. Pemodelan PLTS Terapung Danau Talang

| Parameter Kualitas Air & Radiasi | Pemodelan Fisika Co-Cooling Effect | Prediksi Generasi Daya ML/LSTM |
| :---: | :---: | :---: |
| ![Danau Talang 01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png) | ![Danau Talang 02](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png) | ![Danau Talang 03](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_03.png) |

| Evaluasi Model Machine Learning | Korelasi Parametrik FPV | Profil Kuartalan Energi Danau Talang |
| :---: | :---: | :---: |
| ![Danau Talang 04](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_04.png) | ![Danau Talang 05](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_05.png) | ![Danau Talang 06](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_06.png) |

---

## 🛠️ Cara Penggunaan & Environment

1. **Cloning Repository**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Instalasi Dependencies**
   ```bash
   pip install earthengine-api geemap pandas numpy matplotlib seaborn scipy xgboost lightgbm scikit-learn tensorflow
   ```

3. **Autentikasi Google Earth Engine**
   Pastikan Anda telah memiliki akun Google Cloud Project yang terhubung dengan GEE:
   ```python
   import ee
   ee.Authenticate()
   ee.Initialize(project='PROJECT_ID_ANDA')
   ```

---

## 👤 Penulis & Lisensi

* **Developer / Author**: **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))
* **Keahlian**: Remote Sensing Specialist, Spatial Climatologist, & WebGIS Developer
* **Web Dashboard**: [https://rrdaks23.github.io/RS_Klimatologi/](https://rrdaks23.github.io/RS_Klimatologi/)
