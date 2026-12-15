<div align="center">
  <h1>🌤️ RS_Klimatologi 🌊</h1>
  <p><strong>Repository Analisis Klimatologi, Hidrometeorologi, Remote Sensing, dan GEE di Indonesia</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/">
      <img src="https://img.shields.io/badge/🌐_Live-Climate_WebGIS-0070f3?style=for-the-badge&logo=google-maps&logoColor=white" alt="Live Climate WebGIS" />
    </a>
  </p>
</div>

---

## 📌 Alur Kerja Analisis Klimatologi & GEE

```mermaid
graph LR
    A[Data Satelit & Reanalisis<br/>Landsat 8/9, S2, CHIRPS, IMERG, ERA5] --> B[Google Earth Engine<br/>Preprocessing & Cloud Masking]
    B --> C[Analisis Klimatologis<br/>UHI, Presipitasi, Radiasi Surya]
    C --> D[Koreksi Bias & Machine Learning<br/>EQM, RF, SVR, LSTM]
    D --> E[Visualisasi WebGIS Interaktif<br/>Dashboard & Peta Spasial]
```

---

## 📚 Daftar Modul & Analisis Riset

| No | Judul Riset / Modul | Lokasi & Sensor/Dataset | Ringkasan Analisis | Google Colab |
| :---: | :--- | :--- | :--- | :---: |
| **01** | [01_uhi_payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | **Kota Payakumbuh, Sumbar**<br/>`Landsat 8/9 LST`, `Sentinel-2 NDVI` | Analisis komparatif Urban Heat Island (UHI) dan degradasi vegetasi antara tahun 2018 dan 2026 resolusi 10m-30m. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **03** | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | **DAS Cileungsi, Jawa Barat**<br/>`CHIRPS`, `IMERG V07`, `ERA5-Land` | Kalibrasi presipitasi harian dan koreksi bias cuaca ekstrem menggunakan stasiun pengamatan lapangan & metode EQM. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **04** | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | **Danau Talang, Solok, Sumbar**<br/>`Copernicus DEM`, `JRC Water`, `ERA5` | Kajian kelayakan PLTS Terapung, analisis shading bayangan kaldera topografi, dan pemodelan Machine Learning / LSTM. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Hasil Analisis Spasial

### 🏙️ UHI Kota Payakumbuh
![UHI Payakumbuh Graph 1](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)
![UHI Payakumbuh Graph 2](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_02.png)

### 🌧️ Hidrometeorologi DAS Cileungsi
![DAS Cileungsi Graph 1](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)
![DAS Cileungsi Graph 2](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_02.png)

### ☀️ PLTS Terapung Danau Talang
![PLTS Danau Talang Graph 1](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)
![PLTS Danau Talang Graph 2](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_02.png)

---

<div align="center">
  <p>Dikembangkan oleh <strong>Harun Al Rasyid</strong> (<a href="https://github.com/rrdaks23">@rrdaks23</a>)</p>
  <p><em>Remote Sensing, Climatology & WebGIS Solutions</em></p>
</div>
