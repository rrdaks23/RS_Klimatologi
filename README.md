<div align="center">

# 🌍 Remote Sensing & Klimatologi (`RS_Klimatologi`)

**Platform Analisis Pemodelan Geospasial, Penginderaan Jauh Satelit, dan Klimatologi Terapan Berbasis Google Earth Engine & Python**

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0EA5E9?style=for-the-badge&logo=githubpages&logoColor=white)](https://rrdaks23.github.io/RS_Klimatologi/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-GEE-28A745?style=for-the-badge&logo=googleearth&logoColor=white)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)

---

</div>

## 📌 Deskripsi Repositori

Repositori **RS_Klimatologi** berisi kumpulan skrip komprehensif untuk pengolahan citra satelit multiband, analisis perubahan suhu permukaan tanah (*Land Surface Temperature* / LST), analisis *Urban Heat Island* (UHI), potensi energi terbarukan (PLTS darat dan PLTS terapung Danau Talang), serta preparasi data iklim hidrometeorologi DAS Cileungsi dengan koreksi bias *Empirical Quantile Mapping* (EQM).

Integrasi multi-sensor satelit mencakup **Sentinel-2 SR (10m)**, **Sentinel-1 SAR GRD**, **Landsat 8/9 T1_L2**, **ERA5-Land Daily/Monthly Aggregation**, **UCSB CHIRPS Daily**, **NASA GPM IMERG V07**, **Google Dynamic World V1**, **VIIRS Nighttime Lights**, dan **Copernicus DEM / SRTM 30m**.

---

## 🔄 Alur Pemrosesan & Arsitektur Data

```mermaid
graph LR
    A[Pemerolehan Citra Satelit & Datasets Iklim] --> B[GEE Server-Side Filtering & Cloud Masking]
    B --> C[Ekstraksi Indeks & Sensor Multi-Spectral/SAR]
    C --> D[Analisis Spasial-Temporal & Koreksi Bias]
    D --> E[Pemodelan Machine Learning & Fisika Iklim]
    E --> F[WebGIS Dashboard & Visualisasi Interaktif]

    subgraph Satelit & Model Iklim
        A1[Sentinel-2 SR & Sentinel-1 SAR] --> A
        A2[Landsat 8/9 Thermal LST] --> A
        A3[ERA5-Land, GPM IMERG, CHIRPS] --> A
    end

    subgraph Pemrosesan GEE & Machine Learning
        C --> C1[NDVI / MNDWI / NDTI / LST]
        D --> D1[Empirical Quantile Mapping EQM]
        E --> E1[LSTM, SVR, Random Forest, GBR]
    end
```

---

## 📓 Daftar Modul & Notebook

| No | Notebook & Modul | Deskripsi Analisis & Datasets Satelit | Akses Direct Colab |
|:---:|:---|:---|:---:|
| **01** | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Analisis *Urban Heat Island* (UHI) Kota Payakumbuh 2018–2026. Mengintegrasikan Sentinel-2 SR (NDVI 10m) & Landsat 8/9 (LST 30m), deteksi perubahan luas degradasi/pemulihan vegetasi, serta korelasi Pearson ganda spasial-temporal. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [`02_solar_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) | Penilaian potensi PLTS 50 Ha Pulau Kalimantan berbasis 1.200 sampel grid geospasial. Menggabungkan radiasi GHI ERA5-Land, optik Sentinel-2, Dynamic World V1, SAR VV/VH Sentinel-1, Landsat 9 LST, SRTM Topografi (Slope/Aspect), serta indikator geoteknik & tanah lunak OpenLandMap. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_solar_Kalimantan.ipynb) |
| **03** | [`03_Das_Cileungsi.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | Pemrosesan data hidrometeorologi DAS Cileungsi untuk input model SWAT. Pengambilan deret waktu curah hujan harian CHIRPS, intensitas ekstrem 30-menitan GPM IMERG V07, parameter cuaca ERA5-Land, serta koreksi bias spasial *Grid-Self Empirical Quantile Mapping* (EQM) terhadap 3 stasiun lapangan Bekasi. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Studi kelayakan PLTS Terapung (*Floating Photovoltaic* / FPV) Danau Talang, Sumatera Barat. Pemodelan fisika termal perairan vs daratan, estimasi *Performance Ratio* (PR), simulasi tutupan air permanen (Permen PUPR No. 7/2023), bayangan kaldera GLO30, serta pemodelan prediktif energi ML/DL (LSTM, Random Forest, SVR, GBR). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Hasil Analisis

### 🏙️ 1. Urban Heat Island (UHI) Payakumbuh
![01_UHI_Payakumbuh_2018-2026 Output 01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![01_UHI_Payakumbuh_2018-2026 Output 02](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)

### 🌧️ 2. Hidrometeorologi DAS Cileungsi & Koreksi Bias EQM
![03_Das_Cileungsi Output 01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![03_Das_Cileungsi Output 02](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png)

### ⚡ 3. PLTS Terapung Danau Talang & Pemodelan Machine Learning
![04_Danau_Talang Output 01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
![04_Danau_Talang Output 02](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png)

---

## 💻 Cara Penggunaan

1. **Kloning Repositori:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```

2. **Instalasi Dependensi Python:**
   ```bash
   pip install earthengine-api geemap numpy pandas matplotlib seaborn scipy scikit-learn tensorflow statsmodels geopandas shapely
   ```

3. **Inisialisasi Google Earth Engine:**
   ```python
   import ee
   ee.Authenticate()
   ee.Initialize(project='YOUR_GEE_PROJECT_ID')
   ```

4. **Jalankan melalui Google Colab:**
   Klik badge **Open In Colab** pada tabel notebook di atas untuk menjalankan analisis interaktif secara langsung di cloud.

---

## 👥 Kontributor & Peneliti

* **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23)) - *Remote Sensing & Climate Data Analyst*
* Repositori GitHub: [rrdaks23/RS_Klimatologi](https://github.com/rrdaks23/RS_Klimatologi)
* Live WebGIS Dashboard: [https://rrdaks23.github.io/RS_Klimatologi/](https://rrdaks23.github.io/RS_Klimatologi/)
