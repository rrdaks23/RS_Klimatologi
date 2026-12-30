<div align="center">
  <h1>RS_Klimatologi</h1>
  <p><strong>Portofolio Riset Penginderaan Jauh, Klimatologi Perkotaan, Hidrometeorologi, dan Energi Terbarukan Berbasis Google Earth Engine & Machine Learning Spasial</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/RS_Klimatologi/" target="_blank">
      <img src="https://img.shields.io/badge/Live_Climate_WebGIS-Interactive_Dashboard-00C853?style=for-the-badge&logo=googleearth&logoColor=white" alt="Live Climate WebGIS" />
    </a>
  </p>
</div>

---

## 📌 Gambaran Umum Repository

Repository **RS_Klimatologi** berisi kumpulan notebook analitis, algoritma komputasi awan berbasis **Google Earth Engine (GEE)**, serta pemodelan *Spatial Data Science* / *Machine Learning* untuk berbagai studi kasus klimatologi dan hidro-orografi di Indonesia. Analisis mencakup deteksi *Urban Heat Island* (UHI), pemetaan kelayakan PLTS skala utilitas berbasis pembelajaran mesin, analisis koreksi bias hidrometeorologi Sub-DAS, hingga studi kelayakan spasial PLTS Terapung (*Floating Solar PV*).

```mermaid
graph LR
    A[Satelit Earth Observation<br/>Sentinel-2, Landsat 8/9, CHIRPS, GPM] --> B[Google Earth Engine<br/>Cloud Preprocessing & Masking]
    B --> C[Spatial Machine Learning<br/>CatBoost, Random Forest, SHAP]
    C --> D[Analisis Tekno-Ekonomi & Mikroklimat<br/>LCOE, NPV, Koreksi Bias EQM]
    D --> E[WebGIS Interactive Dashboard<br/>Github Pages & Leaflet]
```

---

## 📚 Daftar Modul & Analisis Riset

| No | Notebook & Repository Link | Lokasi Kajian & Sensor/Dataset | Ringkasan Analisis & Temuan Utama | Eksekusi Direct | 
| :---: | :--- | :--- | :--- | :---: |
| **1** | [01_UHI_Payakumbuh_2018-2026.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) | Kota Payakumbuh<br/>`Sentinel-2 MSI (10m)`, `Landsat 8/9 OLI/TIRS (30m)` | Penurunan NDVI (-0,0587) dan kenaikan LST (+2,48 °C). Degradasi vegetasi mencapai 3.024,05 Ha dengan korelasi negatif LST-NDVI memuat r = -0,5746. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb) |
| **2** | [02_Potensi_PLTS_Kalimantan.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) | Pulau Kalimantan<br/>`Global Solar Atlas`, `Copernicus DEM`, `VIIRS` | Pemodelan CatBoost 5-Fold Spatial CV ($R^2=0,9667$). Berhasil mengidentifikasi 10 tapak PLTS 50 Ha (375 MWp) dengan rata-rata LCOE USD 0,0524/kWh. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb) |
| **3** | [03_Das_Cileungsi.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) | Sub-DAS Cileungsi<br/>`CHIRPS Daily`, `GPM IMERG V07`, `Stasiun BMKG` | Koreksi bias presipitasi harian satelit berbasis Empirical Quantile Mapping (EQM) untuk pemodelan debit limpasan permukaan DAS. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb) |
| **4** | [04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb](https://github.com/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) | Danau Talang, Solok<br/>`JRC Global Surface Water`, `Copernicus DEM 30m` | Evaluasi kelayakan PLTS Terapung (FPV) memperhitungkan tutupan air permanen (>=80%), tutupan bayangan topografi kaldera, dan prediksi efisiensi termal. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Riset

### 1. Dinamika UHI & Tutupan Lahan Kota Payakumbuh
![Analisis UHI Payakumbuh](docs/assets/01_uhi_payakumbuh_2018-2026/01_uhi_payakumbuh_2018-2026_auto_01.png)

### 2. Pemetaan Potensi PLTS Skala Utilitas Kalimantan 2030
![Peta Master PLTS Kalimantan](docs/assets/02_potensi_plts_kalimantan/02_potensi_plts_kalimantan_01.png)

### 3. Pemodelan Koreksi Bias Presipitasi DAS Cileungsi
![Analisis DAS Cileungsi](docs/assets/03_das_cileungsi/03_das_cileungsi_auto_01.png)

### 4. Studi Kelayakan PLTS Terapung Danau Talang
![PLTS Terapung Danau Talang](docs/assets/04_analisis_potensi_plts_terapung_danau_talang/04_analisis_potensi_plts_terapung_danau_talang_auto_01.png)

---

## 👤 Peneliti & Pengembang

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Remote Sensing, Climatology & WebGIS Specialist*
