<div align="center">
  <h1>RS_Klimatologi</h1>
  <p><strong>Portofolio Pemodelan Geospasial, Klimatologi Perkotaan, Hidrometeorologi, & Energetika Surya Berbasis Google Earth Engine & Machine Learning</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/">
      <img src="https://img.shields.io/badge/Live_Climate_WebGIS-Explore_Dashboard-00C853?style=for-the-badge&logo=googleearth&logoColor=white" alt="Live WebGIS"/>
    </a>
    <a href="https://github.com/rrdaks23/RS_Klimatologi">
      <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repo"/>
    </a>
  </p>
</div>

---

## 📌 Ringkasan Repositori

Repositori **RS_Klimatologi** menyajikan rangkaian modul analisis komprehensif yang mengintegrasikan penginderaan jauh kuantitatif (*Remote Sensing*), klimatologi terapan, hidrometeorologi DAS, dan kecerdasan buatan spasial (*Spatial Data Science & Machine Learning*). Pemodelan memanfaatkan infrastruktur *cloud computing* **Google Earth Engine (GEE)**, data observasi satelit multitemporal (Sentinel-2, Landsat 8/9, CHIRPS, GPM IMERG, Copernicus DEM, JRC Water), serta reanalisis atmosferik (ERA5-Land).

```mermaid
graph LR
    A[Data Satelit & Reanalisis<br/>Sentinel-2, Landsat, CHIRPS, GPM, ERA5] --> B[Google Earth Engine<br/>Cloud Computing Engine]
    B --> C[Pemodelan Spatial Machine Learning<br/>CatBoost, Random Forest, LSTM, EQM]
    C --> D[Visualisasi & Analisis Keputusan<br/>UHI, PLTS, Hidrologi DAS, Floating PV]
    D --> E[WebGIS Interactive Platform<br/>rrdaks23.github.io/RS_Klimatologi]
```

---

## 📑 Daftar Modul & Analisis Riset

| No | Modul & Notebook | Lokasi & Dataset Sensor | Ringkasan Analisis Utama | Akses Colab |
| :---: | :--- | :--- | :--- | :---: |
| **01** | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumbar**<br/>Sentinel-2 (10m), Landsat 8/9 (30m LST) | Analisis dinamika vegetasi ($\\Delta\\text{NDVI}$) dan kenaikan suhu permukaan ($+2{,}48\^\circ\\text{C}$) akibat UHI dari 2018 hingga 2026. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **02** | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | **Pulau Kalimantan**<br/>GHI, PVOUT, VIIRS, CatBoost ML | Pemodelan kelayakan geospasial & tekno-ekonomi 10 tapak PLTS 50 Ha (375 MWp) target COD 2030 ($R^2 = 0{,}9667$, LCOE $\\text{USD } 0{,}0524/\\text{kWh}$). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| **03** | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **Sub-DAS Cileungsi, Jabar**<br/>CHIRPS, GPM IMERG, Stasiun Lapangan | Interkalibrasi & koreksi bias kuantil empiris (EQM) produk presipitasi satelit terhadap jaringan penakar hujan lapangan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Sumbar**<br/>JRC Water, DEM 30m, ERA5-Land, LSTM | Studi potensi PLTS Terapung (*Floating PV*) pada danau kaldera vulkanik dengan penanganan efektivitas *cooling effect* dan bayangan topografi. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Hasil Visualisasi Spasial

### Dinamika UHI Kota Payakumbuh (2018–2026)
![Output Grafik 01](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
*Perbandingan spasial perubahan indeks vegetasi (NDVI) dan kenaikan Land Surface Temperature (LST) Kota Payakumbuh.*

### Pemodelan Kesesuaian Lahan PLTS Kalimantan 2030
![Visualisasi PLTS Kalimantan 01](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_01.png)
*Peta zonasi kelayakan lahan PLTS skala utilitas Pulau Kalimantan berbasis algoritma Machine Learning CatBoost.*

---

## 👤 Penulis & Lisensi

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Remote Sensing, Climatology, Hydrometeorology & WebGIS Developer*  

Dikembangkan untuk keterbukaan sains dan pengembangan infrastruktur berkelanjutan berbasis bukti spasial.
