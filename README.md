<div align="center">

# RS_Klimatologi
### Portofolio Sains Penginderaan Jauh, Pemodelan Klimatologi Terapan, & Analisis Spasial Komputasional

[![Live WebGIS](https://img.shields.io/badge/Live%20Climate%20WebGIS-Akses%20Platform-0ea5e9?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/RS_Klimatologi/)
[![GEE](https://img.shields.io/badge/Google%20Earth%20Engine-Python%20API-34A853?style=for-the-badge&logo=google&logoColor=white)](https://earthengine.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

<p align="center">
  Repositori riset komprehensif yang mengintegrasikan penginderaan jauh satelit multispektral, reanalisis iklim global, algoritma machine learning spasial, dan pemodelan tekno-ekonomi spasial untuk menjawab tantangan krisis iklim, transisi energi bersih, mitigasi bencana hidrometeorologi, dan perencanaan tata ruang berkelanjutan di Indonesia.
</p>

</div>

---

## 🗺️ Arsitektur Pemrosesan Data & Alur Analisis

```mermaid
graph LR
    subgraph Data_Acquisition["1. Multi-Sensor Data Ingestion"]
        S2["Sentinel-2 MSI (10m)"]
        L8["Landsat 8/9 TIRS (30m)"]
        DEM["Copernicus DEM & JAXA DSM"]
        ERA5["ECMWF ERA5-Land Reanalysis"]
        PRECIP["CHIRPS & GPM IMERG V07"]
        GHI["Global Solar Atlas & VIIRS"]
    end

    subgraph Processing["2. Cloud Infrastructure & Geo-AI"]
        GEE["Google Earth Engine Server-Side"]
        ML["Spatial ML: CatBoost, XGB, LSTM"]
        BC["Empirical Quantile Mapping (EQM)"]
        SEB["Surface Energy & Solar Modeling"]
    end

    subgraph Outputs["3. Strategic Insights & Delivery"]
        UHI["Urban Microclimate & UHI"]
        PLTS["Utility & Rooftop Solar Potential"]
        HYDRO["Watershed Rainfall Bias Correction"]
        WEBGIS["Interactive Leaflet/Folium WebGIS"]
    end

    Data_Acquisition --> Processing
    Processing --> Outputs
```

---

## 📚 Katalog Modul Analisis Klimatologi & Energi Terbarukan

| No | Modul Notebook | Wilayah Kajian & Sensor/Dataset | Ringkasan Analisis & Temuan Utama | Buka di Google Colab |
| :---: | :--- | :--- | :--- | :---: |
| **01** | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumatera Barat**<br>• Sentinel-2 MSI (10m)<br>• Landsat 8/9 TIRS (30m) | Evaluasi degradasi kanopi vegetasi seluas 3.024,05 Ha (ΔNDVI < -0,1) dan peningkatan LST rata-rata +2,48 °C (31,92 °C ke 34,40 °C). Korelasi Pearson menguat dari r = -0,4527 ke -0,5746, menegaskan ketergantungan kenyamanan termal kota terhadap kanopi RTH. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan (1.941 Sampel)**<br>• Sentinel-1 SAR (VV/VH)<br>• Copernicus GLO-30 DEM<br>• VIIRS Radiance & ERA5-Land<br>• Global Solar Atlas (GHI, PVOUT) | Pemodelan geospasial kelayakan PLTS utilitas (50 Ha/tapak) dengan CatBoost (R² = 0,9667) dan K-Means++. Menghasilkan 10 tapak prioritas berkapasitas 375 MWp dengan rata-rata LCOE USD 0,0524/kWh, NPV USD 88,88 Juta, dan payback period 7,93 tahun. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| **03** | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **DAS Cileungsi, Jawa Barat**<br>• CHIRPS Daily (0,05°)<br>• NASA GPM IMERG V07 (0,1°)<br>• ECMWF ERA5-Land Daily Aggr<br>• Stasiun In-Situ Lapangan | Harmonisasi dan koreksi bias statistik (Empirical Quantile Mapping - EQM) presipitasi satelit harian multi-grid hulu-hilir DAS Cileungsi periode 2019–2025. Mengeliminasi underestimasi hujan ekstrem pemicu banjir kilat di kawasan hilir Bekasi. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Solok, Sumbar**<br>• JRC Global Surface Water<br>• Copernicus DEM GLO-30 & SRTM<br>• ERA5-Land Reanalysis<br>• Deep Learning LSTM / SVR | Kajian tekno-limnologi PLTS Terapung (FPV) kaldera vulkanik. Memperhitungkan efek bayangan orografis lereng (hillshade 3 waktu), dinamika kestabilan muka air permanen (GSW ≥ 80%), serta peredaman termal air danau terhadap efisiensi sel fotovoltaik. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |
| **05** | [05_Setiabudi_Panel.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) | **Kecamatan Setiabudi, Jakarta Selatan**<br>• JAXA AW3D30 / DSM Urban<br>• OpenStreetMap 3D Footprints<br>• ERA5-Land Solar Radiation<br>• Sky View Factor (SVF) | Estimasi kapasitas terpasang solar rooftop di kawasan CBD berkerapatan tinggi. Mengisolasi atap efektif terhadap efek saling membayangi gedung bertingkat (*shading losses*), mengkalkulasi yield energi tahunan, serta potensi dekarbonisasi emisi perkotaan. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/05_Setiabudi_Panel.ipynb) |

---

## 🖼️ Dokumentasi Visual & Temuan Grafis Terpilih

### 1. Dinamika UHI & Hubungan Termal-Vegetasi Kota Payakumbuh
![Analisis Spasial UHI Payakumbuh](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
*Gambar 1.1: Pola sebaran perubahan kerapatan vegetasi (ΔNDVI) dan perubahan suhu permukaan tanah (ΔLST) di Kota Payakumbuh (2018–2026).* 

![Matriks Korelasi Termal](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)
*Gambar 1.2: Diagram pencar korelasi Pearson antara indeks kerapatan tajuk vegetasi (NDVI) dan respons termal permukaan (LST).* 

### 2. Evaluasi Potensi PLTS Skala Utilitas Kalimantan
![Kandidat Tapak PLTS Kalimantan](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_01.png)
*Gambar 2.1: Pemetaan skor kelayakan spasial 1.941 titik sampel di Pulau Kalimantan menggunakan model ensemble CatBoost.* 

![Distribusi Fitur dan Klasterisasi](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_02.png)
*Gambar 2.2: Segmentasi tipologi wilayah K-Means++ serta analisis dispersi spasial 10 tapak prioritas utilitas 50 Ha.* 

### 3. Pemodelan Presipitasi & Hidrometeorologi DAS Cileungsi
![Koreksi Bias Presipitasi DAS Cileungsi](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
*Gambar 3.1: Kurva distribusi kumulatif dan komparasi presipitasi satelit sebelum dan sesudah koreksi bias Empirical Quantile Mapping.* 

### 4. Studi PLTS Terapung Danau Talang & Rooftop Setiabudi
![Analisis Potensi FPV Danau Talang](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
*Gambar 4.1: Analisis morfometri badan air permanen Danau Talang dan model insolasi surya terkoreksi hillshade topografi.* 

![Analisis Rooftop Solar Setiabudi](docs/assets/05_setiabudi_panel/05_setiabudi_panel_auto_01.png)
*Gambar 4.2: Pemodelan foot print bangunan 3D dan simulasi radiasi atap efektif bebas bayangan di koridor Setiabudi.* 

---

## 💻 Panduan Menjalankan Notebook (Quickstart)

1. **Kloning Repositori:**
   ```bash
   git clone https://github.com/rrdaks23/RS_Klimatologi.git
   cd RS_Klimatologi
   ```
2. **Setup Lingkungan Virtual & Dependensi:**
   ```bash
   python -m venv env
   source env/bin/activate  # Untuk Windows: env\Scripts\activate
   pip install earthengine-api geemap geopandas rasterio catboost xgboost lightgbm shap folium
   ```
3. **Inisialisasi Autentikasi Google Earth Engine:**
   ```bash
   earthengine authenticate
   ```
4. **Eksekusi:** Buka berkas `.ipynb` menggunakan Jupyter Lab, VS Code, atau langsung jalankan melalui badge **Google Colab** yang tertera pada tabel modul di atas.

---

## 👤 Peneliti & Pengembang

**Harun Al Rasyid**  
GitHub: [@rrdaks23](https://github.com/rrdaks23)  
Keahlian: *Remote Sensing, Applied Climatology, Hydrometeorological Modeling, Spatial Machine Learning, & Cloud-based WebGIS Development.*
