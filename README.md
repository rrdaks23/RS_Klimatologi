<div align="center">

# RS_Klimatologi
### Geospasial, Penginderaan Jauh Klimatologi, Hidrometeorologi, & Pemodelan Energi Terbarukan

<p align="center">
  <a href="https://rrdaks23.github.io/RS_Klimatologi/">
    <img src="https://img.shields.io/badge/Live%20Climate%20WebGIS-Aplikasi%20Interaktif-0284c7?style=for-the-badge&logo=googleearth&logoColor=white" alt="Live Climate WebGIS" />
  </a>
  <a href="https://github.com/rrdaks23/RS_Klimatologi">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repo" />
  </a>
</p>

<p align="center">
  Kompendium riset komputasi geospasial berbasis <strong>Google Earth Engine (GEE)</strong>, <strong>Machine Learning Spasial</strong>, dan <strong>Analisis Klimatologi Multitemporal</strong> untuk mitigasi iklim mikro perkotaan, studi kelayakan energi terbarukan (PLTS darat & terapung), serta hidrometeorologi DAS.
</p>

</div>

---

## Alur Riset Klimatologi & Geospasial

```mermaid
graph LR
    A[Data Satelit: Landsat, Sentinel-2, ERA5, GPM/CHIRPS] --> B[Google Earth Engine Cloud Computing]
    B --> C[Ekstraksi Parameter Biofisik & Radiasi]
    C --> D[Spatial Machine Learning & Bias Correction]
    D --> E[Simulasi Tekno-Ekonomi & Mitigasi Tata Ruang]
    E --> F[Dashboard WebGIS Interaktif & Portofolio Spasial]
```

---

## Daftar Modul Analisis

| No | Modul Notebook | Lokasi & Dataset Iklim | Ringkasan Analisis & Temuan Utama | Akses Colab |
| :---: | :--- | :--- | :--- | :---: |
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumbar**<br>`Sentinel-2 (10m)`, `Landsat 8/9 LST (30m)` | Penurunan NDVI (-0,0587) dengan luas degradasi vegetasi 3.024,05 Ha (40,0%), kenaikan LST +2,48 °C (31,92 °C → 34,40 °C), korelasi negatif LST-NDVI menguat ($r = -0,5746$). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan**<br>`Copernicus DEM`, `ERA5-Land`, `VIIRS`, `CatBoost ML` | Evaluasi 1.941 titik sampel, model CatBoost ($R^2 = 0,9667$). Seleksi 10 tapak prioritas (@50 Ha, total 375 MWp), Capex USD 255 Juta, LCOE rerata USD 0,0524/kWh, NPV USD 88,88 Juta, Payback 7,93 tahun. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| 3 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **DAS Cileungsi, Jabar**<br>`CHIRPS`, `GPM IMERG V07`, `ERA5-Land`, `Stasiun Lapangan` | Kalibrasi hidrometeorologi dan koreksi bias empiris (EQM) data satelit presipitasi multitemporal (2019-2025) terhadap jaringan stasiun darat untuk pemodelan limpasan dan mitigasi banjir. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| 4 | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Kab. Solok, Sumbar**<br>`Copernicus DEM 30m`, `JRC GSW`, `ERA5-Land`, `LSTM/RF` | Pemodelan potensi Floating Solar PV (FPV) kaldera vulkanik Danau Talang, mitigasi bayangan lereng topografi (*hillshade* multitemporal), pendinginan termal air danau (*cooling effect*), serta peramalan radiasi LSTM. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |
| 5 | [05_Setiabudi_Panel.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) | **Kecamatan Setiabudi, Jakarta Selatan**<br>`OSM Building Footprints`, `Copernicus/AW3D30`, `ERA5` | Penilaian potensi PLTS atap (*rooftop PV*) perkotaan padat, kalkulasi luas atap efektif, *solar irradiance* bidang miring, reduksi bayangan kanopi gedung bertingkat, dan estimasi reduksi emisi karbon tahunan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) |

---

## Galeri Visualisasi & Hasil Analisis

### 1. Dinamika UHI & Degradasi Vegetasi Kota Payakumbuh
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)

### 2. Evaluasi Potensi PLTS Skala Utilitas Kalimantan 2030
![02_Potensi_PLTS_Kalimantan — Visualisasi #01](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_01.png)
![02_Potensi_PLTS_Kalimantan — Visualisasi #02](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_02.png)

### 3. Pemodelan Presipitasi DAS Cileungsi
![03_Das_Cileungsi — Output Grafik #01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)

### 4. PLTS Terapung Danau Talang
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)

### 5. Analisis Rooftop PV Setiabudi
![05_Setiabudi_Panel — Output Grafik #01](docs/assets/05_setiabudi_panel/05_setiabudi_panel_auto_01.png)

---

<div align="center">
  Dikembangkan oleh <strong>Harun Al Rasyid (<a href="https://github.com/rrdaks23">@rrdaks23</a>)</strong><br>
  Geospatial Data Scientist & Climate Remote Sensing Specialist
</div>
