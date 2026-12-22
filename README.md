<div align="center">

# RS_Klimatologi
### Repository Analisis Penginderaan Jauh Klimatologi, Hidrometeorologi & Energi Terbarukan

[![WebGIS](https://img.shields.io/badge/Live-Climate%20WebGIS-00c853?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/RS_Klimatologi/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![GEE](https://img.shields.io/badge/Google%20Earth%20Engine-Enabled-24B47E?style=for-the-badge&logo=google)](https://earthengine.google.com/)

</div>

---

## 📌 Gambaran Umum Arsitektur Alur Kerja

```mermaid
graph LR
    A[Data Satelit: Landsat, Sentinel-2, CHIRPS, GPM, ERA5-Land] --> B(Google Earth Engine / Cloud API)
    B --> C{Pemrosesan & Pemodelan}
    C -->|UHI & Termal LST| D[Dinamika Perkotaan Payakumbuh]
    C -->|Radiasi & Machine Learning| E[Potensi PLTS Regional Kalimantan]
    C -->|Bias Correction EQM| F[Hidrometeorologi DAS Cileungsi]
    C -->|Microclimate & Topo-Solar| G[PLTS Terapung Danau Talang]
    D & E & F & G --> H[Dashboard Interaktif WebGIS Leaflet]
```

Repository ini memuat kumpulan modul komputasi spasial berbasis *Google Earth Engine* (GEE), kecerdasan buatan, dan sains hidrometeorologi terapan untuk memecahkan tantangan perubahan iklim, mitigasi panas perkotaan, kalibrasi hidrologi, serta transisi energi baru terbarukan di Indonesia.

---

## 📚 Katalog Proyek & Notebook

| No | Judul & File Notebook | Wilayah & Sensor | Ringkasan Kajian | Akses Google Colab |
| :---: | :--- | :--- | :--- | :---: |
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumatera Barat**<br>`Landsat 8/9`, `Sentinel-2`, `GEE` | Kenaikan suhu permukaan (LST) sebesar +2,48 °C diiringi degradasi vegetasi 3.024 Ha, memperkuat fenomena UHI perkotaan. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan**<br>`ERA5-Land`, `Copernicus DEM`, `XGBoost/LightGBM` | Pemodelan spasial radiasi matahari global dan pemetaan zona prospektif PLTS skala daratan regional di 3.000 titik observasi. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| 3 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **DAS Cileungsi, Jawa Barat**<br>`CHIRPS`, `GPM IMERG`, `ERA5-Land`, `Stasiun Lapangan` | Evaluasi koreksi bias presipitasi satelit resolusi tinggi menggunakan Empirical Quantile Mapping untuk input SWAT. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| 4 | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Kab. Solok**<br>`JRC Water`, `Copernicus 30m`, `ERA5-Land`, `LSTM` | Analisis tekno-klimatologis PLTS terapung (FPV) kaldera vulkanik dengan pemodelan pendinginan air dan pembayangan topografi. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Analisis

### 1. Dinamika UHI & Kerapatan Vegetasi Payakumbuh
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
*Gambar 1: Korelasi spasial bivariat NDVI vs LST serta distribusi spasial pulau panas Payakumbuh.*

### 2. Pemodelan Potensi PLTS Kalimantan
![02_Potensi_PLTS_Kalimantan — Output Grafik #01](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_auto_01.png)
*Gambar 2: Sebaran fluks radiasi surya permukaan dan performa model machine learning di Kalimantan.*

### 3. Koreksi Bias Presipitasi DAS Cileungsi
![03_Das_Cileungsi — Output Grafik #01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
*Gambar 3: Perbandingan kurva distribusi kumulatif (CDF) presipitasi satelit sebelum dan sesudah koreksi bias.*

### 4. Kajian Tekno-Klimatologis FPV Danau Talang
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
*Gambar 4: Analisis ketersediaan radiasi matahari, profil termal permukaan air, dan proyeksi daya fotovoltaik.*

---

## 👨‍💻 Kontributor & Lisensi

Dikembangkan secara independen oleh **Harun Al Rasyid ([@rrdaks23](https://github.com/rrdaks23))** sebagai bagian dari portofolio riset komputasi geospasial, remote sensing, dan klimatologi kuantitatif.

Lisensi: **MIT License** — Terbuka untuk riset akademis, pengembangan tata ruang, dan aplikasi kebencanaan.
