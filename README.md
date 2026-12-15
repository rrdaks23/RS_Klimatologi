<div align="center">

# RS_Klimatologi

**Analisis Penginderaan Jauh, Klimatologi, Hidrometeorologi, dan Pemodelan Lingkungan Berbasis Google Earth Engine**

[![Live Climate WebGIS](https://img.shields.io/badge/WebGIS-Live%20Climate%20Portal-brightgreen?style=for-the-badge&logo=leaflet)](https://rrdaks23.github.io/RS_Klimatologi/)

</div>

## 🌐 Arsitektur & Alur Kerja Sistem (Mermaid)

```mermaid
graph LR
    A[Google Earth Engine & Satelit Sensor] --> B[Preprocessing & Cloud Masking]
    B --> C[Analisis Spasial & Temporal Klimatologi]
    C --> D[Pemodelan Machine Learning / Statistik]
    D --> E[WebGIS & Visualisasi Laporan]
```

## 📚 Daftar Modul Klimatologi & Riset Spasial

| No | Nama File & Notebook | Lokasi & Sensor Utama | Ringkasan Laporan | Colab ||
|---|---|---|---|---|
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Payakumbuh <br> `Sentinel-2`, `Landsat 8/9 LST` | Analisis dinamika pulau panas perkotaan (UHI) dan indeks vegetasi (NDVI) dalam rentang tahun 2018 hingga 2026. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | DAS Cileungsi, Bekasi <br> `CHIRPS`, `IMERG`, `ERA5-Land` | Koreksi bias curah hujan satelit menggunakan data pengamatan stasiun lapangan (EQM) dan analisis hidrologi DAS Cileungsi. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| 3 | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Danau Talang, Sumatera Barat <br> `Copernicus DEM`, `JRC GSW`, `ERA5-Land` | Evaluasi potensi penempatan Pembangkit Listrik Tenaga Surya (PLTS) Terapung berdasarkan analisis topografi kaldera dan permukaan air permanen. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

## 🖼️ Galeri Visualisasi Hasil Riset

![01_UHI_Payakumbuh_2018-2026 — Output Grafik #01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![03_Das_Cileungsi — Output Grafik #01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)

---

<div align="center">

**Harun Al Rasyid (@rrdaks23)** — Remote Sensing & WebGIS Developer

</div>
