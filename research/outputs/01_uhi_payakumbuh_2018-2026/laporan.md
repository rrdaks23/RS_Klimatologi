# BAB IV. PEMBAHASAN

## 4.1 Dinamika Perubahan Kerapatan Vegetasi dan Suhu Permukaan Tanah (2018–2026)

Hasil pengolahan citra satelit multitemporal melalui *Google Earth Engine* (GEE) pada periode 2018 hingga 2026 menunjukkan adanya tren transformasi lanskap yang signifikan di wilayah studi. Berdasarkan ekstraksi indeks vegetasi *Normalized Difference Vegetation Index* (NDVI) dari citra Sentinel-2 (resolusi spasial 10 meter), rata-rata kerapatan vegetasi mengalami penurunan dari **0,5775** pada tahun 2018 menjadi **0,5189** pada tahun 2026, atau terjadi perubahan rata-rata ($\Delta\text{NDVI}$) sebesar **-0,0587**. 

Secara spasial, dinamika degradasi tutupan vegetasi jauh melampaui upaya pemulihan atau penghijauan. Total luas area yang mengalami degradasi vegetasi signifikan ($\Delta\text{NDVI} < -0,1$) tercatat mencapai **3.024,05 Hektar**, sementara area yang mengalami pemulihan atau peningkatan kerapatan vegetasi ($\Delta\text{NDVI} > 0,1$) hanya seluas **1.453,81 Hektar**. Adapun area yang relatif stabil mencakup luas **3.082,61 Hektar**. Rasio degradasi terhadap pemulihan yang mencapai lebih dari **2:1** ini mengindikasikan laju alih fungsi lahan—umumnya dari ruang terbuka hijau (RTH) atau lahan pertanian menjadi lahan terbangun (*impervious surfaces*)—berlangsung jauh lebih cepat daripada intervensi penghijauan kota.

Sejalan dengan penyusutan tutupan vegetasi tersebut, ekstraksi *Land Surface Temperature* (LST) dari citra Landsat 8/9 (resolusi spasial 30 meter) menunjukkan peningkatan suhu permukaan yang nyata. Rata-rata LST wilayah studi meningkat dari **31,92 °C** pada tahun 2018 menjadi **34,40 °C** pada tahun 2026, yang mencerminkan kenaikan sebesar **+2,48 °C** hanya dalam kurun waktu delapan tahun. Fenomena ini merupakan manifestasi langsung dari intensifikasi *Urban Heat Island* (UHI) di kawasan perkotaan kecil yang sedang berkembang.

| Parameter Klimatologi & Biofisik | Tahun 2018 | Tahun 2026 | Perubahan ($\Delta$) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| **Rata-rata NDVI (Sentinel-2 10m)** | 0,5775 | 0,5189 | -0,0587 | Penurunan kerapatan vegetasi |
| **Rata-rata LST (Landsat 8/9 30m)** | 31,92 °C | 34,40 °C | +2,48 °C | Pemanasan permukaan (UHI) |
| **Koefisien Korelasi Pearson ($r$)** | -0,4527* | -0,5746* | -0,1219 | Hubungan negatif makin kuat |
| **Luas Degradasi Vegetasi ($\Delta < -0,1$)** | — | — | 3.024,05 Ha | 40,00% dari total area teramati |
| **Luas Area Stabil** | — | — | 3.082,61 Ha | 40,77% dari total area teramati |
| **Luas Pemulihan/Penghijauan ($\Delta > 0,1$)** | — | — | 1.453,81 Ha | 19,23% dari total area teramati |

*\*Signifikan secara statistik pada tingkat kepercayaan 95% ($p < 0,05$).*

---

## 4.2 Hubungan Sebab-Akibat Degradasi Vegetasi terhadap Intensifikasi UHI

Uji korelasi spasial Pearson antara NDVI dan LST mengonfirmasi adanya hubungan negatif yang signifikan secara statistik ($p < 0,05$) pada kedua tahun pengamatan. Nilai koefisien korelasi ($r$) bergeser dari **-0,4527** pada tahun 2018 menjadi **-0,5746** pada tahun 2026. Penguatan nilai negatif sebesar **0,1219** ini merupakan temuan krusial dalam klimatologi perkotaan: hal tersebut membuktikan bahwa seiring berkurangnya luas vegetasi, ketergantungan suhu permukaan kota terhadap keberadaan ruang hijau menjadi semakin tinggi. Dengan kata lain, hilangnya setiap unit kerapatan vegetasi pada tahun 2026 memberikan dampak pemanasan yang lebih sensitif dan eksponensial dibandingkan kondisi tahun 2018.

Secara fisika atmosfer dan neraca energi permukaan (*surface energy balance*), mekanisme sebab-akibat antara degradasi seluas 3.024,05 Ha dan kenaikan LST sebesar +2,48 °C dapat dijelaskan melalui tiga proses utama:

1. **Penurunan Pendinginan Evapotranspiratif (*Evaporative Cooling*):** Vegetasi berfungsi sebagai penyerap energi radiasi matahari untuk proses penguapan air melalui stomata daun (transpirasi) dan permukaan tanah (evaporasi). Hilangnya vegetasi mengubah proporsi fluks panas laten (*latent heat flux*, $Q_E$) menjadi fluks panas sensibel (*sensible heat flux*, $Q_H$), sehingga energi matahari langsung memanaskan udara dan permukaan di sekitarnya.
2. **Perubahan Sifat Termal dan Albedo Permukaan:** Lahan yang terdegradasi umumnya dikonversi menjadi material kedap air seperti aspal, beton, dan atap logam. Material perkotaan ini memiliki kapasitas panas (*thermal capacity*) dan konduktivitas termal yang tinggi, sehingga mampu menyerap radiasi matahari pada siang hari secara masif dan melepaskannya kembali sebagai radiasi gelombang panjang (*longwave radiation*) secara lambat hingga malam hari.
3. **Hilangnya Efek Naungan (*Shading Effect*):** Penurunan tajuk pohon menyebabkan radiasi gelombang pendek (*shortwave radiation*) langsung menghantam permukaan tanah tanpa intersepsi kanopi, mempercepat laju pemanasan mikroklimat lokal di zona-zona yang mengalami $\Delta\text{NDVI} < -0,1$.

---

## 4.3 Implikasi Lingkungan dan Risiko Perkotaan

Kenaikan suhu permukaan rata-rata sebesar +2,48 °C hingga menyentuh angka 34,40 °C membawa sejumlah implikasi lingkungan dan sosial-ekonomi yang perlu diwaspadai oleh pemangku kepentingan di wilayah studi:

* **Penurunan Kenyamanan Termal dan Kesehatan Publik:** Suhu permukaan yang tinggi berkorelasi dengan meningkatnya stres panas (*heat stress*) bagi warga kota, terutama kelompok rentan seperti lansia dan anak-anak, serta meningkatkan risiko penyakit kardiovaskular dan pernapasan akibat buruknya sirkulasi udara lokal.
* **Peningkatan Beban Energi Perkotaan:** Fenomena UHI memicu peningkatan konsumsi listrik untuk pendinginan ruangan (*air conditioning*). Aktivitas ini menciptakan umpan balik positif (*positive feedback loop*), di mana panas buangan antropogenik dari mesin pendingin justru semakin memperparah suhu lingkungan mikro di luar ruangan.
* **Gangguan Siklus Hidrologi Lokal:** Konversi 3.024,05 Ha vegetasi tidak hanya menghilangkan fungsi pendingin kota, tetapi juga menurunkan daya serap tanah terhadap air hujan. Akibatnya, potensi limpasan permukaan (*surface runoff*) meningkat tajam, yang pada gilirannya memperbesar risiko banjir genangan saat curah hujan ekstrem.

---

## 4.4 Rekomendasi Mitigasi Tata Ruang bagi Pemerintah Daerah

Berdasarkan bukti empiris dari penginderaan jauh dan analisis korelasi spasial periode 2018–2026, berikut adalah rekomendasi strategis berbasis tata ruang yang dapat diadopsi oleh pemerintah daerah setempat:

1. **Moratorium dan Pengendalian Ketat Alih Fungsi Lahan di Zona Kritis:** Pemerintah daerah perlu memprioritaskan evaluasi Rencana Tata Ruang Wilayah (RTRW) dan Rencana Detail Tata Ruang (RDTR) dengan menetapkan zonasi perlindungan ketat (*zoning protection*) pada area hijau stabil seluas 3.082,61 Ha serta menghentikan sementara izin konversi lahan pada kawasan yang berbatasan langsung dengan titik panas (*hotspot* LST).
2. **Restorasi Vegetasi Terarah pada Area Degradasi ($\Delta\text{NDVI} < -0,1$):** Program penghijauan kota harus difokuskan secara presisi pada 3.024,05 Ha area yang teridentifikasi mengalami degradasi. Penanaman disarankan menggunakan pohon berkanopi lebar dan berdaya transpirasi tinggi (seperti trembesi, mahoni, atau tabebuya) di koridor jalan utama dan kawasan padat bangunan untuk memulihkan efek naungan dan pendinginan evapotranspiratif.
3. **Integrasi Infrastruktur Hijau-Biru (*Green-Blue Infrastructure*):** Pada kawasan terbangun yang memiliki keterbatasan lahan untuk penambahan RTH konvensional, pemerintah daerah dapat menerapkan insentif bagi pengembang maupun warga untuk mengadopsi *green roof* (atap hijau), *vertical garden* (taman vertikal), serta penggunaan *cool pavement* (perkerasan ber-albedo tinggi) guna memantulkan radiasi matahari berlebih.
4. **Sistem Pemantauan Mikroklimat Berbasis *Cloud Computing*:** Mengingat efektivitas *Google Earth Engine* dalam memetakan dinamika NDVI dan LST secara cepat dan akurat, dinas terkait (seperti Bappeda dan DLH) disarankan membangun sistem pemantauan (*dashboard* spasial) tahunan sebagai instrumen *monitoring* dan evaluasi capaian RTH minimal 30% sesuai amanat undang-undang penataan ruang.
