<div align="center">
  <h1>🛰️ RS_Klimatologi: Remote Sensing & Climate Data Science WebGIS</h1>
  <p><strong>Platform Monitoring Klimatologi, Urban Heat Island, Potensi Energi Terbarukan, dan Hidrometeorologi Berbasis Google Earth Engine & Spatial Machine Learning</strong></p>
  
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/">
      <img src="https://img.shields.io/badge/Live_WebGIS-Interactive_Dashboard-00E676?style=for-the-badge&logo=googleearth&logoColor=white" alt="Live WebGIS" />
    </a>
    <a href="https://github.com/rrdaks23/RS_Klimatologi">
      <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repo" />
    </a>
  </p>
</div>

---

## 📌 Ringkasan Repositori

Repositori **RS_Klimatologi** menyajikan rangkaian modul analisis penginderaan jauh (*Remote Sensing*), klimatologi perkotaan, analisis potensi energi surya (*land-based & floating PV*), serta hidrometeorologi tingkat lanjut. Seluruh komputasi memanfatkan arsitektur *cloud computing* **Google Earth Engine (GEE)**, integrasi data reanalisis atmosfer (ERA5-Land, GPM IMERG, CHIRPS), serta pemodelan pembelajaran mesin spasial (*CatBoost, XGBoost, Random Forest, LSTM*) untuk mendukung pengambilan keputusan tata ruang dan transisi energi bersih.

```mermaid
graph LR
    A[Satelit & Reanalisis<br/>Sentinel-2, Landsat 8/9, GPM, CHIRPS, ERA5] --> B[Google Earth Engine<br/>Preprocessing & Feature Extraction]
    B --> C[Spatial ML & Climate Analytics<br/>CatBoost, EQM Bias Correction, SHAP]
    C --> D[WebGIS Interactive Portal<br/>Rekomendasi Kebijakan & Tekno-Ekonomi]
```

---

## 📚 Daftar Modul & Analisis Riset

| No | Modul & Notebook | Wilayah Kajian | Dataset & Sensor Utama | Ringkasan Temuan & Output | Akses Colab |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **01** | [`01_UHI_Payakumbuh_2018-2026.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Kota Payakumbuh, Sumatera Barat | Sentinel-2 MSI (10m), Landsat 8/9 OLI/TIRS (30m) | Penurunan NDVI dari 0.5775 ke 0.5189 dan kenaikan LST +2.48 °C (31.92°C -> 34.40°C). Korelasi negatif NDVI-LST menguat ($r = -0.5746$). Total degradasi vegetasi 3.024 Ha. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [`02_Potensi_PLTS_Kalimantan.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | Seluruh Pulau Kalimantan (1.941 Titik) | Copernicus DEM, VIIRS Nighttime, WorldCover, ERA5 | Studi kelayakan 10 tapak PLTS 50 Ha (375 MWp total). Algoritma CatBoost ($R^2 = 0.9667$). Rata-rata LCOE USD 0.0524/kWh, NPV USD 88.88 Juta pada target COD 2030. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| **03** | [`03_Das_Cileungsi.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | DAS Cileungsi, Jawa Barat | CHIRPS Daily, GPM IMERG V07, ERA5-Land, BMKG | Kalibrasi dan *bias-correction* presipitasi satelit berbasis *Empirical Quantile Mapping* (EQM) pada 13 grid DAS Cileungsi untuk analisis hidrometeorologi. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [`04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb`](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Danau Talang, Kab. Solok, Sumbar | Copernicus DEM GLO-30, JRC Surface Water, Landsat 8/9 | Evaluasi PLTS Terapung (FPV) mempertimbangkan bayangan kaldera Gunung Talang, efek *water cooling*, tren Mann-Kendall, dan komparasi model Machine Learning/LSTM. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Analisis

### 🏙️ Urban Heat Island Kota Payakumbuh
![Analisis UHI Payakumbuh](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
*Gambar 1: Perbandingan Spasial Kerapatan Vegetasi (NDVI) dan Suhu Permukaan Lahan (LST) Kota Payakumbuh 2018 vs 2026.*  

### ☀️ Potensi PLTS Skala Utilitas Pulau Kalimantan
![Potensi PLTS Kalimantan](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_01.png)
*Gambar 2: Pemodelan Spasial Machine Learning CatBoost & Peta Peringkat 10 Tapak Prioritas PLTS Kalimantan 2030.*  

### 💧 Biass Correction Presipitasi DAS Cileungsi
![DAS Cileungsi Hydrometeorology](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
*Gambar 3: Perbandingan Distribusi Curah Hujan Satelit (CHIRPS & IMERG) Sebelum dan Sesudah EQM Bias Correction.*  

### 🌊 PLTS Terapung (Floating PV) Danau Talang
![PLTS Terapung Danau Talang](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
*Gambar 4: Analisis Bayangan Topografi Kaldera dan Peta Kelayakan Area Terapung Danau Talang.*  

---

## 🛠️ Lisensi & Pengembang

Dikembangkan oleh **Harun Al Rasyid (@rrdaks23)**  
Fokus Riset: *Remote Sensing, Spatial Data Science, Urban Microclimate, & Renewable Energy Planning*  

[![GitHub](https://img.shields.io/badge/GitHub-rrdaks23-181717?style=flat-square&logo=github)](https://github.com/rrdaks23)
