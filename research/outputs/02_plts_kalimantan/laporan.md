# Studi Kelayakan Geospasial dan Tekno-Ekonomi Pembangunan Pembangkit Listrik Tenaga Surya (PLTS) Skala Utilitas Pulau Kalimantan (Target COD 2030)

**Disusun untuk:** Perencanaan Strategis Sistem Ketenagalistrikan Nasional (RUPTL PLN & Kementerian ESDM)  
**Cakupan Spasial:** Seluruh Wilayah Administrasi Pulau Kalimantan (1.941 Titik Sampel Tersinkronisasi)  
**Horizon Komersial:** *Commercial Operation Date* (COD) 2030  

---

## 1. Ringkasan Eksekutif (*Executive Summary*)

Pulau Kalimantan memegang peranan sentral dalam arsitektur transisi energi nasional Indonesia, baik sebagai pusat pertumbuhan beban industri hilirisasi mineral maupun sebagai penopang suplai energi bersih bagi Ibu Kota Nusantara (IKN). Kajian ini mengintegrasikan pemodelan geospasial resolusi tinggi berbasis *Google Earth Engine* (GEE), pembelajaran mesin spasial (*Spatial Machine Learning*), segmentasi tipologi berbasis *K-Means++*, serta evaluasi finansial berbasis proyeksi biaya tahun 2030 untuk mengidentifikasi lokasi optimal pengembangan Pembangkit Listrik Tenaga Surya (PLTS) skala utilitas seluas $50\text{ Ha}$ per tapak.

Berdasarkan audit terhadap $1.941$ titik sampel valid yang mencakup seluruh daratan Pulau Kalimantan, wilayah ini memiliki potensi iradiasi surya global horizontal (*Global Horizontal Irradiance* / GHI) rata-rata sebesar $4{,}622\text{ kWh/m}^2\text{/hari}$ dan potensi keluaran spesifik fotovoltaik (*Specific Photovoltaic Power Output* / PVOUT) rata-rata sebesar $3{,}778\text{ kWh/kWp/hari}$. Meskipun karakter makro Kalimantan didominasi oleh tutupan kanopi hutan dan ekosistem lahan basah, pemodelan spasial menggunakan algoritma **CatBoost** dengan validasi silang spasial (*5-Fold Spatial Group Cross-Validation*) berhasil memetakan indeks kelayakan lahan secara presisi dengan akurasi $R^2 = 0{,}9667$ ($\text{RMSE} = 1{,}0942$; $\text{MAE} = 0{,}6486$).

Melalui optimasi jarak spasial minimum antar-tapak sebesar $\ge 50\text{ km}$ (dengan realisasi jarak aktual antara $98{,}65\text{ km}$ hingga $902{,}70\text{ km}$), diperoleh **10 Tapak Prioritas Utama** berukuran masing-masing $50\text{ Ha}$ yang seluruhnya berada dalam **Klaster 1 (Zona Prioritas Utama: On-Grid & Lahan Terbuka)**. Sintesis parameter tekno-ekonomi portofolio 10 tapak tersebut pada horizon COD 2030 menunjukkan kelayakan finansial yang sangat kompetitif:

* **Total Kapasitas Terpasang Agregat:** $375{,}00\text{ MWp}$ ($10 \times 37{,}5\text{ MWp}$ per tapak).
* **Total Produksi Energi Listrik Tahun ke-1:** $529{,}44\text{ GWh/tahun}$.
* **Total Kebutuhan Investasi (CAPEX):** $\text{USD } 255{,}00\text{ Juta}$ (asumsi $\text{CAPEX}_{2030} = \text{USD } 680\text{/kWp}$).
* **Total *Net Present Value* (NPV):** $\text{USD } 88{,}88\text{ Juta}$ (pada tingkat diskonto $\text{WACC} = 7{,}5\%$, tarif acuan $\text{USD } 0{,}068\text{/kWh}$, dan umur operasi $25\text{ tahun}$).
* **Biaya Pokok Penyediaan Listrik (*Levelized Cost of Electricity* / LCOE):** Rentang $\text{USD } 0{,}0486 - 0{,}0547\text{/kWh}$ dengan rata-rata portofolio $\text{USD } 0{,}0524\text{/kWh}$—berada di bawah tarif acuan $\text{USD } 0{,}068\text{/kWh}$ serta jauh lebih ekonomis dibandingkan pembangkit berbahan bakar fosil (*diesel/HSD*) yang masih banyak beroperasi di sistem kelistrikan Kalimantan.
* **Rata-rata *Payback Period*:** $7{,}93\text{ tahun}$.

Integrasi portofolio $375{,}00\text{ MWp}$ ini ke dalam sistem interkoneksi Kalimantan tidak hanya mempercepat pencapaian bauran Energi Baru Terbarukan (EBT) dalam RUPTL PLN, tetapi juga menyediakan daya bersih terdistribusi secara geografis untuk meredam variabilitas tutupan awan lokal di sekitar kawasan IKN dan pusat-pusat beban industri Kalimantan Timur, Selatan, Tengah, maupun Barat.

---

## 2. Analisis Karakteristik Sumber Daya Surya, Topografi, & Tutupan Lahan Kalimantan

Evaluasi kelayakan makro dilakukan menggunakan poligon batas administrasi penuh Pulau Kalimantan (`Kalimantan_saja`) tanpa simplifikasi geometri untuk menjaga akurasi batas pesisir dan kontur wilayah. Sinkronisasi *inner-merge* berdasarkan pengenal unik `point_id` menghasilkan $1.941$ titik pengamatan yang merepresentasikan keragaman fisik, klimatologis, dan infrastruktur di seluruh pulau.

| Variabel Spasial | Rata-rata (*Mean*) | Median | Minimum | Maksimum | Simpangan Baku (*Std*) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GHI Harian** ($\text{kWh/m}^2\text{/hari}$) | $4{,}622$ | — | $4{,}279$ | $5{,}201$ | — |
| **PVOUT Spesifik** ($\text{kWh/kWp/hari}$) | $3{,}778$ | — | $3{,}509$ | $4{,}232$ | — |
| **Kemiringan Lereng / *Slope*** ($^\circ$) | $7{,}42$ | $4{,}00$ | — | $62{,}00$ | — |
| **Jarak Proksi Jaringan ($\text{VIIRS} > 1{,}5$)** ($\text{km}$) | $29{,}12$ | $16{,}20$ | — | — | — |
| **Skor Kelayakan Spasial** ($0 - 100$) | $46{,}30$ | — | — | — | $8{,}28$ |

### 2.1. Dinamika Iradiasi Surya dan Efisiensi Konversi Fotovoltaik
Secara klimatologis, variasi spasial GHI di Kalimantan berkisar antara $4{,}279$ hingga $5{,}201\text{ kWh/m}^2\text{/hari}$ (rata-rata $4{,}622\text{ kWh/m}^2\text{/hari}$), yang terkonversi menjadi produksi spesifik (PVOUT) sebesar $3{,}509$ hingga $4{,}232\text{ kWh/kWp/hari}$ (rata-rata $3{,}778\text{ kWh/kWp/hari}$). Rasio konversi PVOUT terhadap GHI yang berada di kisaran $\approx 81{,}7\%$ mencerminkan dampak temperatur ambien ekuatorial dan kelembapan udara terhadap penurunan efisiensi termal modul surya (*temperature derating*), serta efek curah hujan bulanan (`Precip_mm_month`) terhadap tutupan awan konvektif. Wilayah pesisir tenggara dan timur (seperti sebagian Kalimantan Selatan dan Kalimantan Timur) cenderung mencatatkan nilai PVOUT di atas $3{,}85\text{ kWh/kWp/hari}$ dibandingkan bagian interior pegunungan tengah yang mengalami efek orografis pembentukan awan.

### 2.2. Kendala Topografi, Tutupan Hutan, dan Aksesibilitas Infrastruktur
Analisis distribusi topografi memperlihatkan asimetri (*right-skewed distribution*): nilai rata-rata kemiringan lereng adalah $7{,}42^\circ$, jauh lebih tinggi dibandingkan nilai mediannya sebesar $4{,}00^\circ$, dengan kemiringan maksimum mencapai $62{,}00^\circ$. Hal ini menegaskan bahwa sebagian besar dataran rendah dan pesisir Kalimantan sebenarnya memiliki morfologi landai ($< 4^\circ$) yang ideal untuk instalasi struktur penopang modul surya (*fixed-tilt mounting*) tanpa memerlukan pekerjaan *cut-and-fill* masif, sedangkan nilai rata-rata tertarik ke atas oleh punggungan Pegunungan Muller-Schwaner dan Meratus.

Namun, tantangan utama pembangunan PLTS skala utilitas ($50\text{ Ha}$) di Kalimantan bukanlah ketersediaan radiasi matahari maupun kemiringan lahan, melainkan **kombinasi tutupan vegetasi rapat dan keterpencilan infrastruktur jaringan**:
1. **Konflik Tata Ruang dan Ekologi:** Dominasi tutupan kanopi pohon (`trees`) serta vegetasi tergenang/lahan basah (`flooded_vegetation`) menciptakan hambatan ganda. Pembukaan kawasan berhutan bertentangan dengan komitmen *Nationally Determined Contribution* (NDC) dan kebijakan *zero-deforestation*, sementara konstruksi di atas lahan gambut atau rawa tergenang menuntut rekayasa pondasi tiang pancang dalam (*deep piling*) yang melambungkan biaya sipil. Oleh karena itu, skema pemilihan tapak diarahkan secara ketat ke lahan non-hutan terdegradasi seperti semak belukar (`shrub_and_scrub`), padang rumput (`grass`), dan lahan terbuka (`bare`).
2. **Kesenjangan Akses Transmisi:** Menggunakan proksi pencahayaan malam hari ($\text{VIIRS} > 1{,}5$) sebagai indikator koridor jaringan listrik dan pusat beban, jarak rata-rata titik sampel ke proksi jaringan mencapai $29{,}12\text{ km}$ dengan median $16{,}20\text{ km}$. Pembangunan jalur transmisi tegangan tinggi ($150\text{ kV}$) baru sejauh puluhan kilometer akan membebani CAPEX proyek secara drastis, sehingga kelayakan komersial *on-grid* sangat terkonsentrasi di sepanjang sabuk pesisir dan koridor jalan lintas provinsi.
3. **Interaksi Faktor Pembatas pada Skor Kelayakan:** Kombinasi faktor fisik dan infrastruktur tersebut tercermin pada distribusi skor kelayakan spasial yang memiliki rata-rata $46{,}30$ dan simpangan baku $8{,}28$, menunjukkan bahwa mayoritas daratan Kalimantan berada pada kelas kelayakan moderat hingga rendah, dan hanya sebagian kecil wilayah yang memenuhi seluruh kriteria optimal secara simultan.

---

## 3. Evaluasi Metodologi Data Science & *Explainable AI*

Untuk menghindari bias subjektif dalam pembobotan spasial tradisional (*Multi-Criteria Decision Analysis* konvensional), kajian ini menerapkan alur pemodelan pembelajaran mesin spasial yang diaudit secara statistik dan diinterpretasikan secara kausal.

### 3.1. Audit Multikolinearitas (VIF) dan Seleksi Fitur Rekursif (RFE)
Dari total $20$ kandidat prediktor geospasial yang diekstraksi dari berbagai sensor satelit, tahap pertama melakukan uji *Variance Inflation Factor* (VIF) dengan ambang batas $\text{VIF} < 10$ untuk mencegah distorsi varians parameter dan instabilitas interpretasi fitur:
* **Fitur Tereliminasi ($\text{VIF} \ge 10$) [2 fitur]:** Kanal hamburan balik radar *Synthetic Aperture Radar* (SAR) polarisasi vertikal-horizontal (`VH`) dan vertikal-vertikal (`VV`). Kedua variabel ini memiliki korelasi linier yang sangat tinggi satu sama lain serta redundan dengan informasi struktur biomassa kanopi dan kelembapan permukaan yang telah terwakili oleh proporsi tutupan pohon (`trees`) dan vegetasi tergenang (`flooded_vegetation`).
* **Fitur Lolos Audit VIF ($< 10$) [18 fitur]:** `trees`, `Temp_C`, `Elevation_m`, `Dist_Grid_Proxy_m`, `grass`, `shrub_and_scrub`, `flooded_vegetation`, `built`, `bare`, `crops`, `Slope_deg`, `Pop_Density`, `VIIRS_Radiance`, `PVOUT_kWh_kWp_day`, `Precip_mm_month`, `Wind_Speed_ms`, `Dist_Water_m`, dan `Aspect_deg`.

Selanjutnya, ke-18 fitur ortogonal tersebut disaring menggunakan metode *Recursive Feature Elimination* (RFE) untuk mengisolasi **12 fitur paling determinan** terhadap varians skor kelayakan PLTS, yakni:
1. **Faktor Tutupan Lahan & Ekologi:** `trees`, `shrub_and_scrub`, `grass`, `bare`.
2. **Faktor Infrastruktur & Sosial-Ekonomi:** `Dist_Grid_Proxy_m`, `VIIRS_Radiance`.
3. **Faktor Klimatologi & Energi:** `PVOUT_kWh_kWp_day`, `Temp_C`, `Precip_mm_month`.
4. **Faktor Topografi & Hidrologi:** `Slope_deg`, `Elevation_m`, `Dist_Water_m`.

### 3.2. Rigoritas *Spatial Cross-Validation* dan Komparasi 6 Algoritma ML
Data geospasial memiliki sifat autokorelasi spasial (*Tobler's First Law of Geography*), di mana titik yang berdekatan secara geografis cenderung memiliki karakteristik lingkungan yang mirip. Penggunaan pembagian data acak standar (*random train-test split*) akan menyebabkan kebocoran informasi spasial (*spatial data leakage*) dan menghasilkan estimasi akurasi yang terlampau optimistis. Untuk mengatasinya, evaluasi ke-6 model dilakukan menggunakan skema **5-Fold Spatial Group Cross-Validation**, yang memaksa model diuji pada blok wilayah geografis yang terpisah sepenuhnya dari data latih.

| Peringkat | Algoritma Model | $R^2$ *Mean* | $\text{RMSE}$ *Mean* | $\text{MAE}$ *Mean* | Evaluasi Performa Spasial |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1** | **CatBoost** | **$0{,}966700$** | **$1{,}094203$** | **$0{,}648597$** | **Terpilih (Generalisasi spasial tertinggi & eror terendah)** |
| **2** | Gradient Boosting | $0{,}962521$ | $1{,}188395$ | $0{,}786281$ | Sangat kompetitif, namun $\text{MAE}$ $21{,}2\%$ lebih tinggi dari CatBoost |
| **3** | LightGBM | $0{,}938180$ | $1{,}535328$ | $0{,}953478$ | Cenderung mengalami *overfitting* pada blok spasial berdensitas rendah |
| **4** | Extra Trees | $0{,}917739$ | $1{,}752126$ | $1{,}153361$ | Varians prediksi meningkat pada batas transisi tutupan lahan |
| **5** | XGBoost | $0{,}911719$ | $1{,}804536$ | $1{,}144040$ | Sensitif terhadap ketidakseimbangan distribusi fitur ekstrem |
| **6** | Random Forest | $0{,}884432$ | $2{,}128412$ | $1{,}437658$ | *Underfitting* pada interaksi non-linier jarak jaringan dan lereng |

**CatBoost** terpilih sebagai model utama dengan $R^2 = 0{,}966700$, $\text{RMSE} = 1{,}094203$, dan $\text{MAE} = 0{,}648597$. Keunggulan struktur *oblivious decision trees* (pohon keputusan simetris) pada CatBoost memungkinkan model menangkap interaksi fitur tingkat tinggi secara seragam di seluruh simpul pada kedalaman yang sama, sehingga sangat tangguh (*robust*) dalam mengekstrapolasi pola kelayakan lahan lintas wilayah administrasi Kalimantan tanpa terjebak pada *noise* lokal.

### 3.3. Mekanisme Kausalitas Fitur Berbasis SHAP (*SHapley Additive exPlanations*)
Penerapan kerangka *Explainable AI* melalui analisis nilai SHAP membongkar kontribusi marjinal dari ke-12 fitur terpilih terhadap prediksi skor kelayakan:
* **Efek Penalti Non-Linier Tutupan Pohon (`trees`) dan Lereng (`Slope_deg`):** Nilai SHAP menunjukkan hubungan negatif yang tajam begitu proporsi `trees` melampaui ambang batas area terbuka atau saat `Slope_deg` meningkat di atas $5^\circ - 8^\circ$. Hal ini membuktikan bahwa model secara otomatis memberikan penalti berat pada kawasan berhutan dan berbukit curam, meskipun kawasan tersebut memiliki potensi radiasi matahari yang cukup baik.
* **Ambang Batas Interkoneksi (`Dist_Grid_Proxy_m` & `VIIRS_Radiance`):** Jarak ke proksi jaringan memberikan kontribusi SHAP positif yang kuat pada radius $< 12\text{ km}$, lalu menurun drastis secara asimtotik seiring bertambahnya jarak, yang selaras dengan hukum keekonomian biaya konstruksi saluran transmisi dan rugi-rugi daya (*line losses*).
* **Pengungkit Kinerja Energi (`PVOUT_kWh_kWp_day`):** Di antara tapak-tapak yang sudah memenuhi syarat lahan datar dan dekat jaringan, `PVOUT_kWh_kWp_day` berperan sebagai pembeda utama (*tie-breaker*) yang mendorong skor kelayakan menembus angka $> 62$ hingga $> 84$, karena secara langsung menentukan kapasitas faktor (*capacity factor*) dan pendapatan penjualan listrik tahunan.
* **Keseimbangan Hidrologi (`Dist_Water_m` & `Precip_mm_month`):** Jarak terhadap badan air (`Dist_Water_m`) menunjukkan pola optimal moderat—cukup dekat untuk ketersediaan air pembersihan panel surya (*soiling mitigation*) dan akses logistik sungai, namun menjaga jarak aman dari zona sempadan sungai serta dataran banjir musiman.

---

## 4. Interpretasi Segmentasi Tipologi Wilayah (*K-Means++*)

Untuk menerjemahkan skor prediksi CatBoost menjadi strategi perencanaan infrastruktur yang operasional, dilakukan pengelompokan tipologi wilayah menggunakan algoritma **K-Means++ ($K = 4$)** terhadap seluruh $1.941$ titik sampel.

| Klaster & Tipologi Zona | Jumlah Titik | Proporsi Wilayah | Rata-rata PVOUT ($\text{kWh/kWp/hari}$) | Rata-rata *Slope* ($^\circ$) | Fraksi `trees` | Fraksi `shrub_and_scrub` | Jarak Proksi Jaringan ($\text{m}$) | Jarak Badan Air ($\text{m}$) | Skor Prediksi Rata-rata |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Klaster 1: Zona Prioritas Utama (On-Grid & Lahan Terbuka)** | $209$ | $10{,}77\%$ | $3{,}831$ | $2{,}612$ | $0{,}285$ | $0{,}125$ | $10.480{,}775$ | $1.936{,}147$ | **$55{,}025$** |
| **Klaster 2: Zona Potensi Surya Tinggi (Semi-Terpencil)** | $858$ | $44{,}20\%$ | $3{,}834$ | $3{,}445$ | $0{,}674$ | $0{,}042$ | $12.770{,}956$ | $2.118{,}691$ | **$50{,}306$** |
| **Klaster 3: Zona Moderat (Kendala Lereng / Akses Jaringan)** | $514$ | $26{,}48\%$ | $3{,}729$ | $8{,}644$ | $0{,}688$ | $0{,}041$ | $26.842{,}123$ | $5.962{,}775$ | **$44{,}705$** |
| **Klaster 4: Zona Terbatas (Hutan Lebat / Lahan Basah)** | $360$ | $18{,}55\%$ | $3{,}685$ | $17{,}914$ | $0{,}685$ | $0{,}041$ | $82.177{,}238$ | $4.200{,}099$ | **$33{,}981$** |

### Implikasi Strategis Tiap Tipologi Zona:
1. **Klaster 1 — Zona Prioritas Utama (*On-Grid* & Lahan Terbuka) [$209$ titik | $10{,}77\%$]:**  
   Merupakan zona paling siap bangun (*shovel-ready*) untuk pengembangan PLTS skala utilitas skema *Independent Power Producer* (IPP) terhubung ke jaringan PLN (*on-grid*). Klaster ini memiliki skor prediksi tertinggi ($55{,}025$), topografi sangat landai ($2{,}612^\circ$), fraksi tutupan pohon terendah ($0{,}285$), dominasi semak belukar tertinggi ($0{,}125$), serta jarak rata-rata ke proksi jaringan hanya $10{,}48\text{ km}$. Seluruh 10 tapak prioritas $50\text{ Ha}$ yang direkomendasikan dalam studi ini berasal dari klaster ini.
2. **Klaster 2 — Zona Potensi Surya Tinggi (Semi-Terpencil) [$858$ titik | $44{,}20\%$]:**  
   Mencakup porsi terluas di Kalimantan dan uniknya memiliki rata-rata PVOUT tertinggi ($3{,}834\text{ kWh/kWp/hari}$) dengan kemiringan lereng yang masih sangat landai ($3{,}445^\circ$) serta jarak jaringan moderat ($12{,}77\text{ km}$). Namun, tingginya fraksi tutupan pohon ($0{,}674$) menjadi pembatas utama untuk ekspansi utilitas terbuka secara masif. Strategi optimal pada Klaster 2 adalah **pemanfaatan lahan terganggu eksisting** (seperti lahan bekas tambang batu bara/*void* & *disposal area*, perkebunan sawit *replanting*, atau kawasan industri) untuk skema ***Captive Power* / *Microgrid* Industri** (smelter bauksit/nikel/alumina, industri pengolahan kayu, dan fasilitas pengolahan kelapa sawit) guna menggantikan pembangkit batu bara *captive* dan genset diesel tanpa membuka tutupan hutan primer.
3. **Klaster 3 — Zona Moderat (Kendala Lereng / Akses Jaringan) [$514$ titik | $26{,}48\%$]:**  
   Ditandai dengan meningkatnya kemiringan lereng menjadi rata-rata $8{,}644^\circ$, penurunan PVOUT ke $3{,}729\text{ kWh/kWp/hari}$, dan menjauhnya jarak proksi jaringan hingga $26{,}84\text{ km}$. Pengembangan skala utilitas besar di klaster ini tidak ekonomis secara *on-grid* karena tingginya biaya perataan lahan dan pembangunan jaringan transmisi. Klaster ini lebih tepat diarahkan untuk program elektrifikasi perdesaan berbasis **PLTS Komunal *Off-Grid* / *Hybrid* PLTD** skala kecil ($50\text{ kWp} - 500\text{ kWp}$) bagi desa-desa tertinggal di wilayah perbatasan maupun pedalaman.
4. **Klaster 4 — Zona Terbatas (Hutan Lebat / Lahan Basah) [$360$ titik | $18{,}55\%$]:**  
   Memiliki skor terendah ($33{,}981$) akibat kombinasi kemiringan lereng curam ($17{,}914^\circ$), PVOUT terendah ($3{,}685\text{ kWh/kWp/hari}$), dan keterisolasian ekstrem dari jaringan listrik ($82{,}18\text{ km}$). Wilayah ini harus ditetapkan sebagai **zona eksklusi (*no-go zone*)** bagi proyek infrastruktur energi skala besar dan dipertahankan fungsinya sebagai kawasan konservasi keanekaragaman hayati, penyimpan karbon, serta perlindungan daerah aliran sungai (DAS).

---

## 5. Audit Lokasi, Geoteknik, & Keekonomian 10 Tapak Prioritas ($50\text{ Ha}$)

Dari $209$ titik pada Klaster 1, diterapkan algoritma seleksi spasial berbasis peringkat skor kelayakan dengan kendala jarak pemisah minimum antar-tapak $\ge 50\text{ km}$ dan luasan standar $50\text{ Ha}$ per tapak (kapasitas desain $37{,}5\text{ MWp}$ per tapak dengan rasio pemanfaatan lahan $\approx 1{,}33\text{ Ha/MWp}$). Pemisahan geografis ini menghasilkan jarak antar-tapak aktual mulai dari **$98{,}65\text{ km}$** hingga **$902{,}70\text{ km}$**, sehingga secara teknis memberikan manfaat *geographic smoothing* (perataan fluktuasi daya akibat pergerakan awan lokal) pada sistem interkoneksi Kalimantan.

Simulasi tekno-ekonomi menggunakan parameter referensi proyeksi COD 2030:
* **Kapasitas Terpasang per Tapak:** $37{,}5\text{ MWp}$ (Total Portofolio $= 375{,}00\text{ MWp}$).
* **CAPEX 2030:** $\text{USD } 680\text{/kWp}$ ($\text{USD } 25{,}50\text{ Juta}$ per tapak; Total Portofolio $= \text{USD } 255{,}00\text{ Juta}$).
* **Parameter Finansial:** $\text{WACC} = 7{,}5\%$, Tarif Acuan Pembelian Tenaga Listrik $= \text{USD } 0{,}068\text{/kWh}$, Umur Ekonomis Proyek $= 25\text{ tahun}$.

| Peringkat & Kode Tapak | Bujur (*Lon*) | Lintang (*Lat*) | PVOUT ($\text{kWh/kWp/hari}$) | *Slope* ($^\circ$) | Skor Prediksi | LCOE ($\text{USD/kWh}$) | NPV ($\text{Juta USD}$) | *Payback Period* (Tahun) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. `TAPAK_01_50HA`** | $116{,}461268$ | $-2{,}402650$ | $4{,}169106$ | $2$ | $84{,}558207$ | **$0{,}048583$** | **$11{,}895918$** | **$7{,}290099$** |
| **2. `TAPAK_02_50HA`** | $117{,}686052$ | $1{,}037138$ | $3{,}746968$ | $2$ | $68{,}787664$ | $0{,}054056$ | $7{,}677729$ | $8{,}212585$ |
| **3. `TAPAK_03_50HA`** | $115{,}841897$ | $-3{,}544885$ | $3{,}919036$ | $1$ | $66{,}319528$ | $0{,}051683$ | $9{,}397105$ | $7{,}809766$ |
| **4. `TAPAK_04_50HA`** | $116{,}074184$ | $-0{,}107956$ | $3{,}871692$ | $1$ | $66{,}030871$ | $0{,}052315$ | $8{,}924029$ | $7{,}916605$ |
| **5. `TAPAK_05_50HA`** | $115{,}559540$ | $-0{,}830598$ | $3{,}762660$ | $2$ | $63{,}445737$ | $0{,}053831$ | $7{,}834524$ | $8{,}174137$ |
| **6. `TAPAK_06_50HA`** | $110{,}111352$ | $-1{,}885932$ | $3{,}882654$ | $0$ | $63{,}287533$ | $0{,}052167$ | $9{,}033558$ | $7{,}891610$ |
| **7. `TAPAK_07_50HA`** | $114{,}813882$ | $-2{,}373181$ | $3{,}882243$ | $1$ | $63{,}173335$ | $0{,}052172$ | $9{,}029451$ | $7{,}892544$ |
| **8. `TAPAK_08_50HA`** | $112{,}943998$ | $-1{,}586732$ | $3{,}893282$ | $3$ | $63{,}158328$ | $0{,}052024$ | $9{,}139757$ | $7{,}867525$ |
| **9. `TAPAK_09_50HA`** | $112{,}811143$ | $-2{,}600740$ | $3{,}848549$ | $1$ | $63{,}027147$ | $0{,}052629$ | $8{,}692773$ | $7{,}969902$ |
| **10. `TAPAK_10_50HA`** | $116{,}640855$ | $-0{,}875194$ | $3{,}704205$ | $7$ | $62{,}758625$ | $0{,}054680$ | $7{,}250415$ | $8{,}319227$ |
| **TOTAL / RATA-RATA** | — | — | **$3{,}868040$** | **$2{,}0$** | **$66{,}454697$** | **$0{,}052414$** | **$88{,}875259$** | **$7{,}934400$** |

### Evaluasi Komparatif Kinerja Spasial, Geoteknik, dan Finansial:
1. **Aset Unggulan Utama (`TAPAK_01_50HA`):**  
   Terletak pada koordinat $116{,}461268^\circ\text{ BT}, -2{,}402650^\circ\text{ LS}$ (koridor tenggara Kalimantan/perbatasan Kalimantan Selatan–Timur), tapak ini mencatatkan anomali positif luar biasa dengan skor kelayakan $84{,}558207$ (terpaut $> 15{,}7$ poin di atas peringkat kedua). Dengan $\text{PVOUT} = 4{,}169106\text{ kWh/kWp/hari}$ dan kemiringan lereng hanya $2^\circ$, `TAPAK_01_50HA` menghasilkan LCOE terendah sebesar $\text{USD } 0{,}048583\text{/kWh}$, NPV tertinggi $\text{USD } 11{,}895918\text{ Juta}$, dan pengembalian modal tercepat dalam $7{,}290099\text{ tahun}$. Tapak ini direkomendasikan sebagai proyek percontohan (*flagship project*) tahap pertama.
2. **Kelompok Kinerja Finansial Tingkat Kedua (`TAPAK_03_50HA`, `TAPAK_08_50HA`, `TAPAK_06_50HA`, `TAPAK_07_50HA`, `TAPAK_04_50HA`, dan `TAPAK_09_50HA`):**  
   Menarik untuk dicermati bahwa urutan skor kelayakan spasial tidak selalu identik secara linier dengan urutan peringkat LCOE/NPV, karena skor kelayakan spasial turut memperhitungkan faktor kedekatan infrastruktur dan kondisi lahan, sedangkan LCOE murni dikendalikan oleh rasio biaya terhadap produksi energi (PVOUT). Sebagai contoh:
   * `TAPAK_03_50HA` ($115{,}841897^\circ\text{ BT}, -3{,}544885^\circ\text{ LS}$) memiliki peringkat NPV tertinggi kedua ($\text{USD } 9{,}397105\text{ Juta}$; $\text{LCOE} = \text{USD } 0{,}051683\text{/kWh}$; $\text{Payback} = 7{,}809766\text{ tahun}$) berkat PVOUT tinggi sebesar $3{,}919036\text{ kWh/kWp/hari}$ dan lereng sangat datar ($1^\circ$).
   * `TAPAK_08_50HA` ($112{,}943998^\circ\text{ BT}, -1{,}586732^\circ\text{ LS}$) menempati peringkat finansial ketiga ($\text{NPV} = \text{USD } 9{,}139757\text{ Juta}$; $\text{LCOE} = \text{USD } 0{,}052024\text{/kWh}$) dengan $\text{PVOUT} = 3{,}893282\text{ kWh/kWp/hari}$, meskipun berada di urutan ke-8 secara skor spasial karena jarak proksi jaringan yang sedikit lebih jauh.
   * `TAPAK_06_50HA` ($110{,}111352^\circ\text{ BT}, -1{,}885932^\circ\text{ LS}$, Kalimantan Barat) menawarkan kondisi geoteknik terbaik dengan kemiringan lereng **$0^\circ$** (datar sempurna) dan $\text{PVOUT} = 3{,}882654\text{ kWh/kWp/hari}$, menghasilkan $\text{NPV} = \text{USD } 9{,}033558\text{ Juta}$ dan $\text{LCOE} = \text{USD } 0{,}052167\text{/kWh}$. Kondisi ini meminimalkan biaya pekerjaan tanah (*earthworks*) dan risiko erosi permukaan.
   * `TAPAK_07_50HA` ($114{,}813882^\circ\text{ BT}, -2{,}373181^\circ\text{ LS}$), `TAPAK_04_50HA` ($116{,}074184^\circ\text{ BT}, -0{,}107956^\circ\text{ LS}$—berada sangat strategis di dekat koridor pusat beban Kalimantan Timur/IKN), dan `TAPAK_09_50HA` ($112{,}811143^\circ\text{ BT}, -2{,}600740^\circ\text{ LS}$) seluruhnya menunjukkan metrik finansial yang sangat solid dengan rentang LCOE $\text{USD } 0{,}052172 - 0{,}052629\text{/kWh}$, NPV $\text{USD } 8{,}692773 - 9{,}029451\text{ Juta}$, dan *Payback Period* di bawah $8\text{ tahun}$ ($7{,}89 - 7{,}97\text{ tahun}$).
3. **Tapak dengan Sensitivitas Topografi dan Iradiasi (`TAPAK_05_50HA`, `TAPAK_02_50HA`, dan `TAPAK_10_50HA`):**  
   * `TAPAK_05_50HA` ($115{,}559540^\circ\text{ BT}, -0{,}830598^\circ\text{ LS}$) dan `TAPAK_02_50HA` ($117{,}686052^\circ\text{ BT}, 1{,}037138^\circ\text{ LS}$) memiliki PVOUT di kisaran $3{,}747 - 3{,}763\text{ kWh/kWp/hari}$, sehingga LCOE meningkat menjadi $\text{USD } 0{,}053831 - 0{,}054056\text{/kWh}$ dan NPV berada di kisaran $\text{USD } 7{,}68 - 7{,}83\text{ Juta}$. Khusus `TAPAK_02_50HA` yang terletak di bagian utara Kalimantan Timur, nilai strategisnya terletak pada penguatan keandalan tegangan (*voltage support*) ujung utara jaringan interkoneksi Kalimantan yang selama ini bergantung pada pembangkit termal lokal.
   * `TAPAK_10_50HA` ($116{,}640855^\circ\text{ BT}, -0{,}875194^\circ\text{ LS}$) merupakan satu-satunya tapak terpilih yang memiliki kemiringan lereng mencapai **$7^\circ$** dengan PVOUT terendah di antara ke-10 kandidat ($3{,}704205\text{ kWh/kWp/hari}$), menghasilkan LCOE tertinggi sebesar $\text{USD } 0{,}054680\text{/kWh}$, NPV terendah $\text{USD } 7{,}250415\text{ Juta}$, dan *Payback Period* $8{,}319227\text{ tahun}$. Secara rekayasa sipil, kemiringan $7^\circ$ memerlukan desain struktur meja surya (*racking*) bertingkat atau tiang pancang dengan panjang bervariasi serta saluran drainase kontur untuk mencegah gerusan air hujan.

---

## 6. Analisis Risiko, Sensitivitas CAPEX 2030, & Rekomendasi Kebijakan Implementasi

### 6.1. Sensitivitas Biaya Investasi (CAPEX 2030) dan Integrasi Sistem Penyimpanan Energi (BESS)
Proyeksi biaya investasi dasar sebesar $\text{USD } 680\text{/kWp}$ pada tahun 2030 mencerminkan skenario *PV-only* skala utilitas seiring berlanjutnya kurva pembelajaran (*learning curve*) global modul fotovoltaik dan inverter. Namun, terdapat dua faktor sensitivitas utama yang wajib dimitigasi dalam struktur kontrak *Power Purchase Agreement* (PPA):
1. **Eskalasi Biaya Logistik EPC dan Pondasi Khusus:** Kondisi geoteknik lokal di Kalimantan (seperti tanah lempung lunak atau lapisan pirit/asam sulfat potensial di dataran aluvial pesisir) dapat meningkatkan biaya pekerjaan sipil dan pengiriman material. Secara proporsional terhadap struktur LCOE pada tingkat diskonto $7{,}5\%$, setiap kenaikan CAPEX sebesar $10\%$ (menjadi $\text{USD } 748\text{/kWp}$) akan menaikkan rata-rata LCOE portofolio dari $\text{USD } 0{,}0524\text{/kWh}$ ke kisaran $\approx \text{USD } 0{,}057\text{/kWh}$. Meski demikian, angka tersebut masih memberikan margin keuntungan yang sehat di bawah tarif acuan $\text{USD } 0{,}068\text{/kWh}$.
2. **Kebutuhan *Battery Energy Storage System* (BESS) untuk Stabilitas Frekuensi:** Pada sistem interkoneksi Kalimantan yang memiliki inersia rotasi lebih kecil dibandingkan sistem Jawa-Bali, penetrasi PLTS sebesar $375{,}00\text{ MWp}$ memerlukan peredaman fluktuasi daya (*ramp-rate control*). Penambahan BESS berkapasitas $20\% - 25\%$ dari kapasitas terpasang ($\approx 7{,}5 - 9{,}4\text{ MW}$ per tapak) untuk layanan *frequency regulation* dan pergeseran beban puncak malam (*peak shaving*) diperkirakan menambah CAPEX sekitar $\text{USD } 120 - 180\text{/kWp}$, yang akan menggeser LCOE ke rentang $\text{USD } 0{,}061 - 0{,}066\text{/kWh}$. Oleh karena itu, skema pengadaan BESS sebaiknya dipisahkan sebagai layanan sistem (*ancillary services*) terpusat pada gardu induk utama PLN atau didukung oleh skema pembiayaan lunak (*concessional green finance* / *Just Energy Transition Partnership*).

### 6.2. Mitigasi Risiko Tata Ruang, Lingkungan, dan Penyambungan Jaringan
* **Risiko Tumpang Tindih Perizinan Lahan:** Meskipun ke-10 tapak terseleksi berada pada tutupan lahan non-hutan (Klaster 1), perlu dilakukan verifikasi tumpang tindih dengan Wilayah Izin Usaha Pertambangan (WIUP), Hak Guna Usaha (HGU) perkebunan, serta peta indikatif penghentian pemberian izin baru (PIPPIB) sebelum penetapan lokasi definitif.
* **Keterbatasan Kapasitas Evakuasi Daya (*Grid Hosting Capacity*):** Proksi jaringan berbasis VIIRS mengindikasikan keberadaan koridor beban dan infrastruktur, namun tidak menjamin ketersediaan kapasitas trafo pada Gardu Induk (GI) $150\text{ kV}$ terdekat. Pembangunan saluran transmisi penghubung (*dedicated transmission line*) yang melebihi $15\text{ km}$ berpotensi menekan NPV tapak-tapak marjinal seperti `TAPAK_02_50HA` dan `TAPAK_10_50HA`.

### 6.3. Peta Jalan Tindak Lanjut (*Action Plan*) Menuju COD 2030
Untuk merealisasikan portofolio $375{,}00\text{ MWp}$ tepat waktu pada tahun 2030, direkomendasikan tahapan implementasi berikut:
1. **Tahap I — Validasi Tapak dan Studi Kelayakan Rinci (2026–2027):**  
   Memprioritaskan `TAPAK_01_50HA`, `TAPAK_03_50HA`, `TAPAK_04_50HA` (koridor IKN), dan `TAPAK_06_50HA` untuk pelaksanaan survei lapangan (*ground-truthing*) yang meliputi: (a) pemetaan topografi fotogrametri UAV/LiDAR resolusi sentimeter, (b) penyelidikan geoteknik (*cone penetration test* / sondir dan *boring test*) guna memastikan daya dukung tanah dan tingkat korosivitas terhadap tiang pancang baja galvanis, serta (c) pemasangan stasiun pengukur iradiasi darat (*pyranometer*) selama minimal 12 bulan untuk mengkalibrasi data satelit PVOUT.
2. **Tahap II — Studi Penyambungan Jaringan (*Grid Impact Study*) dan Integrasi RUPTL (2027–2028):**  
   Melakukan simulasi aliran daya (*load flow*), hubung singkat (*short-circuit*), dan stabilitas transien bersama PT PLN (Persero) UIP3B Kalimantan untuk menentukan titik sambung GI $150\text{ kV}$ optimal serta spesifikasi *grid-forming inverter* yang diperlukan.
3. **Tahap III — Penyiapan Lahan, AMDAL, dan Tender IPP Terbundling (2028–2029):**  
   Mengamankan status hak atas tanah dan persetujuan lingkungan (AMDAL/UKL-UPL), serta menyelenggarakan lelang pengadaan IPP secara terbundling (misalnya paket $2 \times 37{,}5\text{ MWp} = 75\text{ MWp}$) guna mencapai skala ekonomi pengadaan modul dan biaya interkoneksi yang lebih efisien sebelum memasuki fase konstruksi menuju COD 2030.