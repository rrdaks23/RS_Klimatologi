# STUDI KELAYAKAN PLTS SKALA UTILITAS PULAU KALIMANTAN (TARGET COD 2030)
**Analisis Geospasial Multi-Sensor, Pembelajaran Mesin Spasial, Tipologi K-Means++, dan Simulasi Tekno-Ekonomi**

---

## 1. Ringkasan Eksekutif (*Executive Summary*)

Pulau Kalimantan memegang peran strategis dalam transisi energi nasional menuju *Net Zero Emission* (NZE) serta mendukung keandalan pasokan listrik rendah karbon bagi Ibu Kota Nusantara (IKN) dan kawasan industri strategis di koridor timur, selatan, tengah, hingga barat Kalimantan. Berdasarkan integrasi pemodelan geospasial multi-sensor pada *Google Earth Engine* (GEE) terhadap **1.941 titik sampel valid tersinkronisasi**, studi ini mengonfirmasi bahwa seluruh Pulau Kalimantan memiliki potensi surya yang solid dan kompetitif secara komersial, dengan rata-rata *Global Horizontal Irradiance* (GHI) sebesar **4,622 kWh/m²/hari** dan *Photovoltaic Power Output* (PVOUT) spesifik sebesar **3,778 kWh/kWp/hari**.

Melalui kerangka kerja *Machine Learning* spasial berbasis *5-Fold Spatial Group Cross-Validation*, algoritma **CatBoost** terpilih sebagai model prediktif terbaik dengan akurasi tinggi ($R^2 = 0,9667$, $\text{RMSE} = 1,0942$, $\text{MAE} = 0,6486$). Segmentasi tipologi wilayah menggunakan *K-Means++ Clustering* ($K=4$) berhasil mengisolasi **Klaster 1 (Zona Prioritas Utama: On-Grid & Lahan Terbuka)** sebanyak **209 titik** sebagai lokus investasi paling layak.

Dari klaster tersebut, terseleksi **10 tapak optimal skala utilitas** dengan luas masing-masing **50 Ha** dan kriteria jarak pemisahan geografis minimal $\ge 50\text{ km}$ (aktual: **98,65 km** hingga **902,70 km**) guna memastikan diversifikasi risiko cuaca dan pemerataan jaringan transmisi. Dengan asumsi parameter finansial *Commercial Operation Date* (COD) 2030 ($\text{CAPEX} = \text{USD } 680/\text{kWp}$, $\text{WACC} = 7,5\%$, tarif acuan $= \text{USD } 0,068/\text{kWh}$, dan umur proyek 25 tahun), portofolio ini menghasilkan:

* **Total Kapasitas Terpasang:** **375,00 MWp** ($10 \times 37,5\text{ MWp}$)
* **Total Produksi Energi Tahun ke-1:** **529,44 GWh/tahun**
* **Total Kebutuhan Investasi (CAPEX):** **USD 255,00 Juta**
* **Total Net Present Value (NPV):** **USD 88,88 Juta**
* **Rentang LCOE:** **USD 0,0486 – 0,0547/kWh** (Rata-rata: **USD 0,0524/kWh**)
* **Rata-rata Payback Period:** **7,93 Tahun**

Seluruh 10 tapak prioritas mencatatkan *Levelized Cost of Energy* (LCOE) jauh di bawah tarif acuan USD 0,068/kWh, membuktikan kelayakan finansial yang kuat untuk dimasukkan ke dalam rencana jangka menengah RUPTL PLN maupun skema *Independent Power Producer* (IPP).

---

## 2. Analisis Karakteristik Sumber Daya Surya, Topografi, & Tutupan Lahan Kalimantan

### 2.1 Variasi Spasial Radiasi Surya (GHI & PVOUT)
Hasil sinkronisasi `point_id` pada 1.941 titik sampel di dalam batas poligon presisi penuh `Kalimantan_saja` memperlihatkan distribusi energi surya yang relatif merata namun tetap memiliki diferensiasi lokal yang signifikan:
* **GHI Harian:** Rata-rata **4,622 kWh/m²/hari** (Minimum: **4,279**; Maksimum: **5,201 kWh/m²/hari**).
* **PVOUT Spesifik:** Rata-rata **3,778 kWh/kWp/hari** (Minimum: **3,509**; Maksimum: **4,232 kWh/kWp/hari**).

Selisih antara GHI dan PVOUT mencerminkan faktor derating termal dan lingkungan khas iklim tropis khatulistiwa—di mana suhu ambien tinggi, kelembapan udara, serta tutupan awan konvektif menurunkan efisiensi konversi modul PV dibandingkan kondisi standar (*Standard Test Conditions*/STC). Meskipun demikian, rentang PVOUT 3,509–4,232 kWh/kWp/hari tetap sangat memadai untuk operasi PLTS skala utilitas.

### 2.2 Kendala Topografi dan Aksesibilitas Jaringan
Secara geomorfologis, rata-rata kemiringan lereng (*slope*) Kalimantan tercatat sebesar **7,42°** dengan median **4,00°**, meskipun terdapat area perbukitan curam hingga maksimum **62,00°**. Rendahnya nilai median dibandingkan rata-rata mengindikasikan distribusi yang menceng ke kanan (*right-skewed*), di mana sebagian besar dataran rendah dan pesisir sangat landai dan ideal untuk konstruksi struktur *mounting* PLTS.

Di sisi lain, infrastruktur kelistrikan menjadi faktor pembatas utama di wilayah pedalaman. Jarak proksi ke jaringan listrik (berbasis ambang batas intensitas cahaya malam $\text{VIIRS} > 1,5$) memiliki rata-rata **29,12 km** dan median **16,20 km**. Kondisi ini menjelaskan mengapa **Skor Kelayakan Spasial (0–100)** secara keseluruhan berada pada rata-rata **46,30** dengan standar deviasi **8,28**: tidak semua area beradiasi tinggi layak dibangun PLTS apabila terisolasi dari *substation* atau terhalang tutupan lahan sensitif.

### 2.3 Implikasi Tutupan Lahan terhadap Seleksi Tapak
Dominasi tutupan hutan primer/sekunder dan lahan basah di Kalimantan menuntut pendekatan kehati-hatian lingkungan (*zero deforestation*). Pembangunan PLTS skala utilitas harus diarahkan secara ketat pada lahan non-hutan seperti semak belukar (`shrub_and_scrub`), padang rumput (`grass`), dan lahan terbuka (`bare`). Pemilihan tutupan lahan ini meminimalkan biaya *land clearing*, mencegah hilangnya cadangan karbon ekosistem, serta menghindari permasalahan daya dukung tanah lunak khas lahan gambut/basah.

---

## 3. Evaluasi Metodologi Data Science & Explainable AI

### 3.1 Eliminasi Multikolinearitas (VIF) dan Seleksi Fitur (RFE)
Sebelum pemodelan prediktif, dilakukan audit multikolinearitas menggunakan *Variance Inflation Factor* (VIF) dengan ambang batas ketat $< 10$:
* **Fitur Tereliminasi ($\text{VIF} \ge 10$):** `VH` dan `VV` (band *backscatter* radar Sentinel-1). Kedua variabel polarisasi SAR ini menunjukkan kolinearitas tinggi karena menangkap struktur fisik permukaan dan kelembapan kanopi yang saling tumpang tindih dengan indeks tutupan lahan optik. Eliminasi keduanya menjaga stabilitas estimasi bobot model.
* **Fitur Lolos Audit VIF ($< 10$) [18 fitur]:** `trees`, `Temp_C`, `Elevation_m`, `Dist_Grid_Proxy_m`, `grass`, `shrub_and_scrub`, `flooded_vegetation`, `built`, `bare`, `crops`, `Slope_deg`, `Pop_Density`, `VIIRS_Radiance`, `PVOUT_kWh_kWp_day`, `Precip_mm_month`, `Wind_Speed_ms`, `Dist_Water_m`, `Aspect_deg`.

Selanjutnya, proses *Recursive Feature Elimination* (RFE) mengerucutkan ruang fitur menjadi **12 variabel paling informatif**, yaitu: `trees`, `Temp_C`, `Elevation_m`, `Dist_Grid_Proxy_m`, `grass`, `shrub_and_scrub`, `Slope_deg`, `bare`, `Precip_mm_month`, `VIIRS_Radiance`, `PVOUT_kWh_kWp_day`, dan `Dist_Water_m`. Kombinasi ini memastikan model hanya belajar dari faktor biofisik, klimatologis, topografi, dan infrastruktur yang secara langsung menentukan kelayakan PLTS.

### 3.2 Komparasi 6 Model Machine Learning (*5-Fold Spatial Group CV*)
Untuk mencegah bias autokorelasi spasial dan kebocoran data (*spatial data leakage*), evaluasi seluruh algoritma dilakukan menggunakan **5-Fold Spatial Group Cross-Validation**. Hasil pengujian komparatif disajikan pada tabel berikut:

| Peringkat | Model Machine Learning | $R^2$ Mean | RMSE Mean | MAE Mean |
| :---: | :--- | :---: | :---: | :---: |
| **1** | **CatBoost** | **0,966700** | **1,094203** | **0,648597** |
| 2 | Gradient Boosting | 0,962521 | 1,188395 | 0,786281 |
| 3 | LightGBM | 0,938180 | 1,535328 | 0,953478 |
| 4 | Extra Trees | 0,917739 | 1,752126 | 1,153361 |
| 5 | XGBoost | 0,911719 | 1,804536 | 1,144040 |
| 6 | Random Forest | 0,884432 | 2,128412 | 1,437658 |

**CatBoost** unggul mutlak di seluruh metrik evaluasi ($R^2 = 0,9667$, $\text{RMSE} = 1,0942$, $\text{MAE} = 0,6486$). Keunggulan CatBoost pada data geospasial tabular Kalimantan berasal dari struktur *oblivious trees* (pohon simetris) yang secara inheren tahan terhadap *overfitting* ketika menghadapi variasi lanskap heterogen, serta mekanisme *ordered boosting* yang meminimalisasi bias prediksi pada batas antar-wilayah.

### 3.3 Mekanisme Interpretabilitas Fitur (*Explainable AI / SHAP*)
Berdasarkan 12 fitur terpilih RFE, struktur keputusan model CatBoost bekerja secara selaras dengan prinsip rekayasa PLTS:
* **Pendorong Positif Utama:** Nilai `PVOUT_kWh_kWp_day` yang tinggi, tingginya radiansi `VIIRS_Radiance` (proksi pusat beban), serta ketersediaan tutupan `bare` dan `shrub_and_scrub` secara konsisten meningkatkan skor kelayakan spasial.
* **Faktor Penalti Utama:** Peningkatan `Dist_Grid_Proxy_m` (biaya saluran transmisi), curamnya `Slope_deg` (biaya *cut-and-fill* dan kompleksitas pondasi), tingginya proporsi `trees` (risiko deforestasi dan *shading*), serta `Temp_C` dan `Precip_mm_month` yang ekstrem memberikan kontribusi negatif terhadap skor akhir.

---

## 4. Interpretasi Segmentasi Tipologi Wilayah (*K-Means++ Clustering*, $K=4$)

Penerapan algoritma *K-Means++* menghasilkan empat tipologi zona dengan karakteristik fisik dan strategi pengembangan infrastruktur yang berbeda secara tegas:

| Tipologi Zona | PVOUT (kWh/kWp/hari) | Lereng (°) | Proporsi Pohon | Semak/Belukar | Jarak Grid (m) | Jarak Air (m) | Skor Prediksi | Jumlah Titik |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Klaster 1:** Zona Prioritas Utama (On-Grid & Lahan Terbuka) | 3,831 | 2,612 | 0,285 | 0,125 | 10.480,775 | 1.936,147 | **55,025** | **209** |
| **Klaster 2:** Zona Potensi Surya Tinggi (Semi-Terpencil) | 3,834 | 3,445 | 0,674 | 0,042 | 12.770,956 | 2.118,691 | 50,306 | 858 |
| **Klaster 3:** Zona Moderat (Kendala Lereng / Akses Jaringan) | 3,729 | 8,644 | 0,688 | 0,041 | 26.842,123 | 5.962,775 | 44,705 | 514 |
| **Klaster 4:** Zona Terbatas (Hutan Lebat / Lahan Basah) | 3,685 | 17,914 | 0,685 | 0,041 | 82.177,238 | 4.200,099 | 33,981 | 360 |

* **Klaster 1 (209 titik — Strategi *On-Grid Utility Scale*):** Merupakan kandidat terbaik untuk pengembangan cepat (*quick wins*) hingga COD 2030. Memiliki lereng paling landai (rata-rata **2,612°**), proporsi pohon terendah (**0,285**), tutupan semak tertinggi (**0,125**), dan jarak terdekat ke jaringan listrik (**10,48 km**). Skema interkoneksi yang direkomendasikan adalah penyambungan langsung ke gardu induk 150 kV/70 kV PLN (*on-grid*).
* **Klaster 2 (858 titik — Strategi *Captive Power / Hybrid Microgrid*):** Mencatat rata-rata PVOUT tertinggi (**3,834 kWh/kWp/hari**) dan lereng yang masih ramah (**3,445°**), namun terkendala tingginya proporsi pohon (**0,674**). Zona ini sangat cocok dikembangkan secara selektif pada kantong-kantong non-hutan sebagai pembangkit *captive* atau *solar-BESS hybrid* untuk menggantikan generator diesel di kawasan tambang, perkebunan, atau industri pengolahan.
* **Klaster 3 (514 titik — Strategi *Off-Grid Komunal / Cadangan Jangka Panjang*):** Menghadapi kombinasi lereng agak curam (**8,644°**), jarak jaringan menengah (**26,84 km**), dan tutupan pohon tinggi (**0,688**). Kelayakan ekonominya saat ini terbatas untuk skala utilitas besar tanpa subsidi transmisi.
* **Klaster 4 (360 titik — Zona Konservasi / *Exclusion Zone*):** Dicirikan oleh lereng curam (**17,914°**), keterisolasian ekstrem dari jaringan (**82,18 km**), dan tutupan hutan lebat (**0,685**). Zona ini harus dikecualikan dari rencana pembangunan PLTS skala besar demi menjaga fungsi ekologis Kalimantan.

---

## 5. Audit Lokasi, Geoteknik, & Keekonomian 10 Tapak Prioritas (50 Ha)

Seluruh 10 tapak terpilih berasal dari **Klaster 1** dengan luas seragam **50 Ha** (kapasitas **37,5 MWp/tapak**). Sebaran geografis tapak terbentang luas dengan jarak antar-tapak aktual antara **98,65 km** hingga **902,70 km**, sehingga memberikan diversifikasi cuaca yang sangat baik bagi kestabilan frekuensi sistem interkoneksi Kalimantan.

| Kode Tapak | Lon | Lat | PVOUT (kWh/kWp/h) | Slope (°) | Skor Prediksi | LCOE (USD/kWh) | NPV (Juta USD) | Payback (Tahun) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **TAPAK_01_50HA** | 116,461268 | -2,402650 | **4,169106** | 2 | **84,558207** | **0,048583** | **11,895918** | **7,290099** |
| **TAPAK_02_50HA** | 117,686052 | 1,037138 | 3,746968 | 2 | 68,787664 | 0,054056 | 7,677729 | 8,212585 |
| **TAPAK_03_50HA** | 115,841897 | -3,544885 | 3,919036 | 1 | 66,319528 | 0,051683 | 9,397105 | 7,809766 |
| **TAPAK_04_50HA** | 116,074184 | -0,107956 | 3,871692 | 1 | 66,030871 | 0,052315 | 8,924029 | 7,916605 |
| **TAPAK_05_50HA** | 115,559540 | -0,830598 | 3,762660 | 2 | 63,445737 | 0,053831 | 7,834524 | 8,174137 |
| **TAPAK_06_50HA** | 110,111352 | -1,885932 | 3,882654 | **0** | 63,287533 | 0,052167 | 9,033558 | 7,891610 |
| **TAPAK_07_50HA** | 114,813882 | -2,373181 | 3,882243 | 1 | 63,173335 | 0,052172 | 9,029451 | 7,892544 |
| **TAPAK_08_50HA** | 112,943998 | -1,586732 | 3,893282 | 3 | 63,158328 | 0,052024 | 9,139757 | 7,867525 |
| **TAPAK_09_50HA** | 112,811143 | -2,600740 | 3,848549 | 1 | 63,027147 | 0,052629 | 8,692773 | 7,969902 |
| **TAPAK_10_50HA** | 116,640855 | -0,875194 | 3,704205 | 7 | 62,758625 | 0,054680 | 7,250415 | 8,319227 |

### Evaluasi Komparatif & Geoteknik Tapak:
1. **Performa Finansial Terbaik (`TAPAK_01_50HA`):** Menjadi kandidat unggulan absolut dengan PVOUT **4,169106 kWh/kWp/hari**, skor kelayakan **84,558207**, LCOE terendah (**USD 0,048583/kWh**), NPV tertinggi (**USD 11,895918 Juta**), dan pengembalian modal tercepat (**7,290099 tahun**). Kemiringan lereng hanya **2°** sangat menekan biaya pekerjaan tanah (*civil works*).
2. **Keunggulan Topografi Datar (`TAPAK_06_50HA`, `TAPAK_03_50HA`, `TAPAK_04_50HA`, `TAPAK_07_50HA`, `TAPAK_09_50HA`):** Kelompok tapak ini memiliki kemiringan lereng **0° hingga 1°**. `TAPAK_06_50HA` di sisi barat Kalimantan bahkan memiliki lereng **0°** dengan LCOE **USD 0,052167/kWh**, ideal untuk penggunaan sistem *mounting* standar tanpa kebutuhan perataan lahan berlebih.
3. **Catatan Rekayasa Sipil (`TAPAK_10_50HA`):** Meskipun tetap menguntungkan secara finansial ($\text{NPV} = \text{USD } 7,250415\text{ Juta}$, $\text{LCOE} = \text{USD } 0,054680/\text{kWh}$), tapak ini memiliki kemiringan lereng paling curam di antara 10 kandidat (**7°**). Diperlukan desain pondasi *pile driving* yang disesuaikan dengan kontur lereng serta sistem drainase permukaan untuk mencegah erosi tanah saat curah hujan tinggi.

---

## 6. Analisis Risiko, Sensitivitas CAPEX 2030, & Rekomendasi Kebijakan Implementasi

### 6.1 Sensitivitas Keekonomian terhadap Fluktuasi EPC & BESS
Proyeksi finansial saat ini bertumpu pada asumsi biaya modal ($\text{CAPEX}$) tahun 2030 sebesar **USD 680/kWp** dan $\text{WACC}$ **7,5%**. Dua variabel risiko utama yang perlu dikelola adalah:
* **Eskalasi Biaya EPC & Nilai Tukar:** Setiap kenaikan biaya konstruksi/logistik di Kalimantan atau perubahan kurs dapat mendorong LCOE naik mendekati tarif acuan USD 0,068/kWh. Oleh karena itu, pengadaan skala portofolio (375,00 MWp secara agregat) direkomendasikan untuk mengamankan diskon harga modul PV dan inverter melalui kontrak *bulk procurement*.
* **Integrasi Sistem Penyimpanan Energi (BESS):** Nilai LCOE USD 0,0486–0,0547/kWh merepresentasikan konfigurasi *solar-only* yang disalurkan langsung ke jaringan (*grid-following*). Apabila PLN mewajibkan tambahan *Battery Energy Storage System* (BESS) untuk mitigasi intermitensi (*ramp-rate control* atau *peak shifting*), maka skema tarif PPA (*Power Purchase Agreement*) perlu direvisi secara proporsional di atas USD 0,068/kWh agar *bankability* proyek tetap terjaga.

### 6.2 Peta Jalan Implementasi & Survei Lapangan
Sebelum memasuki tahap *Financial Close* dan konstruksi menuju COD 2030, berikut adalah tahapan teknis wajib pada 10 tapak prioritas (dimulai dari `TAPAK_01_50HA`, `TAPAK_03_50HA`, dan `TAPAK_04_50HA`):
1. **Survei Topografi Detail & Drainase:** Pemetaan kontur menggunakan *LiDAR/Drone* resolusi tinggi (skala 1:1.000) khususnya untuk memvalidasi kemiringan lereng **7°** pada `TAPAK_10_50HA` dan merancang saluran drainase pengendali limpasan permukaan.
2. **Penyelidikan Geoteknik (*Soil Investigation* / Sondir):** Pelaksanaan uji sondir (*Cone Penetration Test*) dan uji tarik tiang (*pull-out test*) guna memastikan kedalaman pondasi yang aman dan mengantisipasi lapisan tanah lunak atau muka air tanah dangkal di dekat badan air.
3. **Studi Penyambungan Jaringan (*Grid Interconnection Study* PLN):** Analisis aliran daya (*load flow*), arus hubung singkat (*short circuit*), dan stabilitas tegangan bersama PLN untuk memverifikasi kapasitas tampung gardu induk terdekat (rata-rata jarak Klaster 1 sekitar 10,48 km) serta memastikan tidak terjadi *curtailment* produksi energi.
4. **Verifikasi Legalitas Lahan & Tata Ruang:** Memastikan status *Clean and Clear* pada poligon 50 Ha masing-masing tapak agar bebas dari tumpang tindih kawasan hutan lindung, izin usaha pertambangan (IUP), maupun hak guna usaha (HGU).
