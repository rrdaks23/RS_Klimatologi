<div align="center">
  <h1>RS_Klimatologi</h1>
  <p>Repository Analisis Klimatologi Spasial, Hidrometeorologi, dan Potensi Energi Terbarukan Berbasis Google Earth Engine & Python</p>
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/">
      <img src="https://img.shields.io/badge/Live%20Climate%20WebGIS-Interactive%20Map-blue?style=for-the-badge&logo=googlemaps" alt="Live Climate WebGIS" />
    </a>
  </p>
</div>

## 📌 Alur Kerja Pengolahan Data Klimatologi

```mermaid
graph LR
    A[Data Remote Sensing & Reanalisis] --> B[Preprocessing & Filtering GEE]
    B --> C[Ekstraksi Parameter Iklim & Termal]
    C --> D[Analisis Statistik & Machine Learning]
    D --> E[Visualisasi WebGIS & Laporan Spasial]
```

## 📚 Daftar Modul & Analisis Utama

| No | Notebook | Lokasi Kajian & Sensor Data | Ringkasan Analisis | Akses Interactive | 
|---|---|---|---|---|
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Payakumbuh, Sumatra Barat (Sentinel-2, Landsat 8/9 LST) | Analisis dinamika Urban Heat Island (UHI) dan korelasi perubahan tutupan lahan (NDVI) terhadap LST. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [02_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_PLTS_Kalimantan.ipynb) | Pulau Kalimantan (ERA5-Land, GEE) | Evaluasi potensi radiasi surya spasio-temporal untuk pemetaan kelayakan PLTS regional. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_PLTS_Kalimantan.ipynb) |
| 3 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | Sub-DAS Cileungsi, Jawa Barat (CHIRPS, GPM IMERG, Stasiun Lapangan) | Kalibrasi dan koreksi bias (Empirical Quantile Mapping) data curah hujan satelit terhadap data stasiun. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| 4 | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Danau Talang, Sumatra Barat (Copernicus DEM, JRC Water, ERA5-Land) | Simulasi potensi PLTS Terapung (FPV) mempertimbangkan shading topografi kaldera dan prediksi Machine Learning. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

## 🖼️ Galeri Hasil Analisis Spasial

### Dinamika Urban Heat Island Payakumbuh
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![01_UHI_Payakumbuh_2018-2026 — Output Grafik #02](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)

### Koreksi Bias Curah Hujan Sub-DAS Cileungsi
![03_Das_Cileungsi — Output Grafik #01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![03_Das_Cileungsi — Output Grafik #02](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png)

### Estimasi Potensi FPV Danau Talang
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
![04_Analisis_Potensi_PLTS_Terapung_Danau_Talang — Output Grafik #02](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png)

---
<p align="center">Dikembangkan oleh <strong>Harun Al Rasyid (@rrdaks23)</strong> — Remote Sensing, Climatology & WebGIS Specialist</p>
