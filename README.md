<div align="center">
  <h1>RS_Klimatologi</h1>
  <p><strong>Repositori Analisis Penginderaan Jauh, Klimatologi Spasial, dan Hidrometeorologi Berbasis Google Earth Engine & Python</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/">
      <img src="https://img.shields.io/badge/WebGIS-Live_Dashboard-brightgreen?style=for-the-badge&logo=googlemaps" alt="Live WebGIS" />
    </a>
  </p>
</div>

## 📌 Deskripsi Repositori
**RS_Klimatologi** adalah koleksi modul analisis spasio-temporal klimatologi, iklim mikro, hidrometeorologi, dan energi terbarukan berbasis *Remote Sensing* dan *Cloud Computing* (Google Earth Engine, Machine Learning, dan Deep Learning). Modul-modul ini mengolah data produk satelit seperti Landsat 8/9, Sentinel-2, ERA5-Land, CHIRPS, GPM IMERG, dan Copernicus DEM.

```mermaid
graph LR
    A[Data Satelit & Reanalisis<br/>Landsat/Sentinel/ERA5/CHIRPS] --> B[Google Earth Engine & Python Processing]
    B --> C[Analisis Spasio-Temporal & ML/DL Models]
    C --> D[Visualisasi WebGIS & Laporan Otomatis]
```

## 📂 Daftar Modul & Notebook

| No | Notebook / Modul | Lokasi & Sensor | Ringkasan Analisis | Akses Colab |
|---|---|---|---|---|
| 1 | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumbar**<br/>Landsat 8/9 LST, Sentinel-2 NDVI | Pemetaan perubahan suhu permukaan tanah (LST) dan keterkaitannya dengan indeks kerapatan vegetasi (NDVI) untuk deteksi fenomena Urban Heat Island (UHI). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| 2 | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan**<br/>ERA5-Land, MODIS, GPM | Evaluasi kesesuaian lahan dan potensi radiasi surya skala regional menggunakan algoritma Machine Learning (XGBoost, LightGBM, CatBoost) berbasis 3.000 titik sampel. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| 3 | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **DAS Cileungsi, Jawa Barat**<br/>CHIRPS, GPM IMERG, ERA5-Land | Evaluasi presisi curah hujan satelit berbanding data observasi stasiun lapangan serta kalkulasi koreksi bias hidrologi berbasis titik grid DAS. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| 4 | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Solok, Sumbar**<br/>Copernicus DEM, JRC Water, ERA5-Land | Pemodelan kelayakan Floating PV (FPV) memperhitungkan tutupan air permanen, bayangan topografi gunung api, dan prediksi deret waktu radiasi surya berbasis LSTM/SVR. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

## 🖼️ Galeri Hasil Analisis

### 01. Urban Heat Island Payakumbuh
![UHI Payakumbuh 01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![UHI Payakumbuh 02](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)

### 02. Potensi PLTS Kalimantan
![Potensi PLTS Kalimantan 01](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_auto_01.png)
![Potensi PLTS Kalimantan 02](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_auto_02.png)

### 03. Hidrometeorologi DAS Cileungsi
![DAS Cileungsi 01](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![DAS Cileungsi 02](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png)

### 04. PLTS Terapung Danau Talang
![PLTS Danau Talang 01](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
![PLTS Danau Talang 02](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png)

---
**Pengembang & Peneliti:** Harun Al Rasyid ([@rrdaks23](https://github.com/rrdaks23))
