<div align="center">

# RS_Klimatologi: Remote Sensing & Climate Data Science Repository

[![WebGIS Portal](https://img.shields.io/badge/WebGIS-Live%20 Interactive%20Portal-blue?style=for-the-badge&logo=google-earth)](https://rrdaks23.github.io/RS_Klimatologi/)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API%20Enabled-green?style=for-the-badge&logo=google)](https://earthengine.google.com/)
[![Python Data Science](https://img.shields.io/badge/Python-3.10%2B-orange?style=for-the-badge&logo=python)](https://www.python.org/)

<p align="center">
  <b>Platform Analisis Klimatologi Spasial, Hidrometeorologi, Perkotaan, dan Transisi Energi Terbarukan Berbasis Google Earth Engine & Machine Learning</b>
</p>

<a href="https://rrdaks23.github.io/RS_Klimatologi/">
  <img src="https://img.shields.io/badge/Buka_WebGIS_Interactive_Dashboard-007ACC?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live WebGIS" />
</a>

</div>

---

## 📌 Arsitektur Alur Kerja & Metodologi

```mermaid
graph LR
    A[Data Satelit & Reanalisis<br/>Sentinel-2, Landsat 8/9, ERA5-Land, CHIRPS, GPM] --> B[Google Earth Engine<br/>Cloud Computing Platform]
    B --> C[Preprocessing & Ekstraksi Fitur<br/>NDVI, LST, GHI, PVOUT, Topografi]
    C --> D[Spatial Machine Learning & Bias Correction<br/>CatBoost, XGBoost, EQM, SHAP Explainability]
    D --> E[Visualisasi & Pembuatan Keputusan<br/>Interactive WebGIS Dashboard & Reports]
```

---

## 📚 Daftar Modul Riset & Laboratorium Klimatologi

| No | Modul & Notebook | Lokasi & Dataset Sensor | Ringkasan Analisis Utama | Google Colab |
|---|---|---|---|:---:|
| **01** | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumatra Barat**<br/>• Sentinel-2 MSI (10m)<br/>• Landsat 8/9 TIRS (30m) | Evaluasi 8 tahun intensifikasi Urban Heat Island. NDVI turun (-0.0587), LST meningkat (+2.48°C), degradasi vegetasi 3.024 Ha, korelasi Pearson menguat (r = -0.5746). | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [`02_Potensi_PLTS_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan (1.941 Sampel)**<br/>• Sentinel-2 & Copernicus DEM<br/>• VIIRS Nighttime & ERA5-Land | Studi kelayakan tekno-ekonomi PLTS 375 MWp (10 tapak @50Ha). CatBoost Spatial ML (R²=0.9667), LCOE $0.0524/kWh, CAPEX $255M, NPV $88.88M (COD 2030). | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| **03** | [`03_Das_Cileungsi.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **Sub-DAS Cileungsi, Jawa Barat**<br/>• CHIRPS Daily (0.05°)<br/>• GPM IMERG V07 & ERA5-Land | Koreksi bias presipitasi multisumber satelit vs stasiun iklim lapangan menggunakan Empirical Quantile Mapping (EQM) untuk analisis hidrologi DAS. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Solok, Sumatra Barat**<br/>• Copernicus DEM GLO-30<br/>• JRC Water & ERA5-Land | Pemodelan potensi FPV di kaldera vulkanik. Analisis bayangan topografi, dinamika mikroklimat pendinginan danau, serta peramalan deret waktu LSTM. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |
| **05** | [`05_Setiabudi_Panel.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) | **Setiabudi, Jakarta Selatan**<br/>• JAXA AW3D30 / Copernicus DEM<br/>• OSM Buildings & ERA5-Land | Analisis potensi Solar Rooftop perkotaan berdensitas tinggi. Pemodelan tutupan bangunan 3D, geometri sudut surya, dan estimasi daya fotovoltaik atap. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Analisis

<div align="center">
  <img src="docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png" width="48%" alt="Dinamika UHI Payakumbuh" />
  <img src="docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_auto_21.png" width="48%" alt="Model Spatial ML PLTS Kalimantan" />
</div>

---

## 👤 Penulis & Pengembang

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Remote Sensing Specialist, Hydrometeorologist & WebGIS Developer*  
Repository: [`rrdaks23/RS_Klimatologi`](https://github.com/rrdaks23/RS_Klimatologi)
