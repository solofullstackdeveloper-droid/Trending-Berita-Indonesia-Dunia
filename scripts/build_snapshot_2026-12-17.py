import json, sys, itertools
OLD = sys.argv[1]; OUT = sys.argv[2]
old = json.load(open(OLD))

A='antara';D='detik';K='kompas';C='cnbc';KT='kontan';B='bisnis';T='tempo';L='liputan6';CN='cnn';KU='kumparan';KD='katadata';TI='tirto';R='republika';AJ='aljazeera';BL='bloomberg';NK='nikkei'

def a(o,t,u,pop=False): return {"o":o,"t":t,"u":u,"pop":pop}

T_ = []
def topic(id,label,scope,cat,group,focus,entities,summary,arts):
    T_.append(dict(id=id,label=label,scope=scope,cat=cat,group=group,focus=focus,entities=entities,summary=summary,articles=arts))

ANT='https://www.antaranews.com/'
DN='https://news.detik.com/berita/'
DF='https://finance.detik.com/'
LN='https://www.liputan6.com/news/read/'
LB='https://www.liputan6.com/bisnis/read/'
RN='https://news.republika.co.id/berita/'
RE='https://ekonomi.republika.co.id/berita/'
AJN='https://www.aljazeera.com/news/'
KTI='https://investasi.kontan.co.id/news/'
KTN='https://internasional.kontan.co.id/news/'
CM='https://www.cnbcindonesia.com/market/'

# artikel yang membahas dua topik (dipakai di keduanya)
BI_IHSG_1 = a(C,'IHSG Ambruk 1% Usai BI Rate Naik, Ini Penjelasan Analis',CM+'20261216143902-17-794791/ihsg-ambruk-1-usai-bi-rate-naik-ini-penjelasan-analis')
BI_IHSG_2 = a(KU,'IHSG Diprediksi Melemah Jelang Pengumuman Suku Bunga BI Hari Ini','https://kumparan.com/moh-fajri/ihsg-diprediksi-melemah-jelang-pengumuman-suku-bunga-bi-hari-ini-28m0Q57buro')
BI_OIL = a(KT,'BI Naikkan Suku Bunga ke 6,25%, Harga Minyak Jadi Penentu Arah Rupiah',KTI+'bi-naikkan-suku-bunga-ke-625-harga-minyak-jadi-penentu-arah-rupiah')
NB_1 = a(D,'BMKG Wanti-wanti Potensi Banjir di Jabodetabek Saat Nataru, Minta Warga Siaga',DN+'d-8801458/bmkg-wanti-wanti-potensi-banjir-di-jabodetabek-saat-nataru-minta-warga-siaga')
NB_2 = a(L,'Waspada Banjir di Jabodetabek Saat Natal dan Tahun Baru',LN+'8355565/waspada-banjir-di-jabodetabek-saat-natal-dan-tahun-baru')
NB_3 = a(A,'BMKG peringatkan hujan deras di 16 provinsi jelang nataru',ANT+'video/5924636/bmkg-peringatkan-hujan-deras-di-16-provinsi-jelang-nataru')
NB_4 = a(A,'Puan dorong penguatan sistem peringatan dini cuaca saat Nataru',ANT+'berita/5923397/puan-dorong-penguatan-sistem-peringatan-dini-cuaca-saat-nataru',True)

topic('birate','BI naikkan BI-Rate 25 bps ke 6,25%, rupiah menguat','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank Indonesia','BI-Rate','rupiah'],
 'Rapat Dewan Gubernur Bank Indonesia pada 16 Desember menaikkan suku bunga acuan 25 basis poin menjadi 6,25%, kenaikan kedua berturut-turut, untuk menjaga stabilitas rupiah. Rupiah menguat tipis setelah pengumuman, sementara Gubernur BI menjelaskan pertemuan dengan Menkeu dan Dasco menjelang RDG.',
 [a(A,'Rupiah menguat seiring keputusan BI naikkan suku bunga',ANT+'berita/5924009/rupiah-menguat-seiring-keputusan-bi-naikkan-suku-bunga',True),
  a(R,'Bank Indonesia Naikkan Suku Bunga, Rupiah Sukses Menguat',RE+'tq4za7490/bank-indonesia-naikkan-suku-bunga-rupiah-sukses-menguat'),
  a(B,'Breaking! BI Naikkan BI Rate jadi 6,25% di Desember 2026','https://ekonomi.bisnis.com/read/20261216/9/2030066/breaking-bi-naikkan-bi-rate-jadi-625-di-desember-2026'),
  a(TI,'BI Naikkan Suku Bunga Acuan Jadi 6,25% per Desember','https://tirto.id/bi-naikkan-suku-bunga-acuan-jadi-625-per-desember-ieUk'),
  a(KU,'Bank Indonesia Ungkap Alasan Naikkan Suku Bunga Acuan Jadi 6,25%','https://kumparan.com/kumparanbisnis/bank-indonesia-ungkap-alasan-naikkan-suku-bunga-acuan-jadi-6-25-28m9qIsy2Yr'),
  a(CN,'BI Naikkan Suku Bunga Acuan Jadi 6,25 Persen per Desember','https://www.cnnindonesia.com/ekonomi/20261216142235-78-1439562/bi-naikkan-suku-bunga-acuan-jadi-625-persen-per-desember'),
  a(C,'BI Rate Naik Lagi Jadi 6,25%, Ini Ternyata Alasannya!',CM+'20261216142508-17-794786/bi-rate-naik-lagi-jadi-625-ini-ternyata-alasannya'),
  a(C,'Nilai Tukar Rupiah Menguat ke Rp18.380/US$, Usai BI Rate Naik ke 6,25%',CM+'20261216141113-17-794776/nilai-tukar-rupiah-menguat-ke-rp18380-us--usai-bi-rate-naik-ke-625'),
  a(C,'BI Rate Naik: Rupiah Ditutup ke Posisi Rp18.385 per Dolar AS',CM+'20261216150442-17-794799/bi-rate-naik-rupiah-ditutup-ke-posisi-rp18385-per-dolar-as'),
  a(C,'Gubernur BI Buka Suara Soal Rapat Bareng Menkeu & Dasco Jelang RDG',CM+'20261216174116-17-794867/gubernur-bi-buka-suara-soal-rapat-bareng-menkeu-dasco-jelang-rdg'),
  a(C,'Dasco Ungkap Hasil Pertemuan dengan Menkeu-Gubernur BI Jelang RDG','https://www.cnbcindonesia.com/news/20261216062157-4-794560/dasco-ungkap-hasil-pertemuan-dengan-menkeu-gubernur-bi-jelang-rdg'),
  a(C,'Ada Jurus Baru BI Jaga Rupiah, Investor Kakap Pede Transaksi di RI',CM+'20261216170606-17-794862/ada-jurus-baru-bi-jaga-rupiah-investor-kakap-pede-transaksi-di-ri'),
  a(KT,'BI Rate Naik Jadi 6,25%, Rupiah Menguat? Waspadai Efeknya Terhadap Perekonomian','https://nasional.kontan.co.id/news/bi-rate-naik-jadi-625-rupiah-menguat-waspadai-efeknya-terhadap-perekonomian'),
  a(KT,'Rupiah Spot Ditutup Menguat 0,09% ke Rp 18.404 per Dolar AS pada Rabu (16/12)',KTI+'rupiah-spot-ditutup-menguat-009-ke-rp-18404-per-dolar-as-pada-rabu-1612'),
  a(KT,'BI Naikkan Suku Bunga, Rupiah Diproyeksi Menguat ke Rp 18.330 pada Kamis (17/12)','https://nasional.kontan.co.id/news/bi-naikkan-suku-bunga-rupiah-diproyeksi-menguat-ke-rp-18330-pada-kamis-1712'),
  BI_OIL, BI_IHSG_1, BI_IHSG_2,
  a(KD,'Rupiah Dibuka Menguat Tipis 0,02% ke Rp 18.416 per US$ Jelang RDG BI','https://katadata.co.id/finansial/keuangan/6b21fcc3b7804/rupiah-dibuka-menguat-tipis-0-02-ke-rp-18416-per-us-jelang-rdg-bi')])

topic('nataru','Persiapan libur Nataru: puncak mudik 24 Desember, WFA ASN, pengamanan, dan diskon tol','id','sosial','umum',[],
 ['Nataru','Polri','BMKG','Kemenhub'],
 'Pemerintah memperkirakan puncak perjalanan Natal dan Tahun Baru pada 24 Desember dengan sekitar 21 juta orang dan menerapkan kerja dari mana saja (WFA) bagi ASN pada 23 Desember dan 4 Januari. Polisi menyiapkan ribuan personel dan sistem penundaan kendaraan ke Merak, Tol Cipali memberi diskon 30%, sementara DPR menyoroti biaya perjalanan dan pembatasan truk.',
 [a(D,'Libur Nataru, Kapolda Metro Bakal Pantau Mobilitas Masyarakat hingga Gereja',DN+'d-8801460/libur-nataru-kapolda-metro-bakal-pantau-mobilitas-masyarakat-hingga-gereja'),
  a(D,'Stok Bapokting di Samosir Dipastikan Aman Selama Nataru',DN+'d-8801479/stok-bapokting-di-samosir-dipastikan-aman-selama-nataru'),
  a(D,'3.267 Aparat Gabungan Amankan Natal dan Tahun Baru di Jakarta',DN+'d-8801184/3-267-aparat-gabungan-amankan-natal-dan-tahun-baru-di-jakarta'),
  a(D,'Pemerintah Terapkan WFA ASN pada 23 Desember 2026 dan 4 Januari 2027',DN+'d-8800640/pemerintah-terapkan-wfa-asn-pada-23-desember-2026-dan-4-januari-2027'),
  NB_1, NB_2, NB_3, NB_4,
  a(A,'Polda Jateng perkuat pengamanan wisata dan jalur mudik Nataru',ANT+'berita/5923448/polda-jateng-perkuat-pengamanan-wisata-dan-jalur-mudik-nataru'),
  a(A,'Wadirut Bulog cek pasar di Kendari pastikan stok beras jelang Nataru',ANT+'berita/5923415/wadirut-bulog-cek-pasar-di-kendari-pastikan-stok-beras-jelang-nataru'),
  a(A,'Pemprov DKI siapkan keamanan hingga layanan kesehatan saat tahun baru',ANT+'berita/5923403/pemprov-dki-siapkan-keamanan-hingga-layanan-kesehatan-saat-tahun-baru',True),
  a(A,'Tol Cipali berlakukan diskon 30 persen saat Nataru',ANT+'berita/5924522/tol-cipali-berlakukan-diskon-30-persen-saat-nataru'),
  a(A,'BI tambah 11,6 persen ketersediaan uang tunai untuk Nataru 2026/2027',ANT+'video/5924489/bi-tambah-116-persen-ketersediaan-uang-tunai-untuk-nataru-2026-2027'),
  a(A,'Menhub: Puncak mudik Nataru pada 24 Desember capai 20,95 juta orang',ANT+'video/5924321/menhub-puncak-mudik-nataru-pada-24-desember-capai-2095-juta-orang'),
  a(L,'Libur Natal dan Tahun Baru, Pemerintah Pastikan Stok BBM Cukup','https://www.liputan6.com/regional/read/8355558/libur-natal-dan-tahun-baru-pemerintah-pastikan-stok-bbm-cukup'),
  a(L,'Menteri PU Yakin Jalan Berlubang Bisa Terus Bertambah Selama Nataru',LB+'8355338/menteri-pu-yakin-jalan-berlubang-bisa-terus-bertambah-selama-nataru'),
  a(L,'Antisipasi Macet Nataru, Korlantas Siapkan Sistem Penundaan Kendaraan ke Merak',LN+'8355360/antisipasi-macet-nataru-korlantas-siapkan-sistem-penundaan-kendaraan-ke-merak'),
  a(L,'WFA ASN dan Karyawan Swasta Saat Nataru, Catat Tanggalnya',LN+'8355341/wfa-asn-dan-karyawan-swasta-saat-nataru-catat-tanggalnya'),
  a(L,'ASN Kerja dari Mana Saja, Pergerakan Puncak Nataru Turun Jutaan',LB+'8355324/asn-kerja-dari-mana-saja-pergerakan-puncak-nataru-turun-jutaan'),
  a(L,'Libur Akhir Tahun, Banyak Jalan Menuju Bali',LB+'8355329/libur-akhir-tahun-banyak-jalan-menuju-bali'),
  a(K,'Ini 5 Kabupaten/Kota yang Jadi Tujuan Terbesar Perjalanan Nataru 2026/2027','https://nasional.kompas.com/read/2026/12/16/18183391/ini-5-kabupaten-kota-yang-jadi-tujuan-terbesar-perjalanan-nataru-2026-2027'),
  a(KT,'Biaya Perjalanan Nataru Membengkak, DPR Soroti Tarif DAMRI dan Refund Tiket Pesawat','https://industri.kontan.co.id/news/biaya-perjalanan-nataru-membengkak-dpr-soroti-tarif-damri-dan-refund-tiket-pesawat'),
  a(KT,'Pembatasan Truk Nataru dan Lebaran Capai 35 Hari, Aprisindo Khawatir Ganggu Ekspor','https://industri.kontan.co.id/news/pembatasan-truk-nataru-dan-lebaran-capai-35-hari-aprisindo-khawatir-ganggu-ekspor'),
  a(TI,'Polda Metro Jaya Kerahkan 3.267 Personel Amankan Nataru','https://tirto.id/polda-metro-jaya-kerahkan-3267-personel-amankan-nataru-ieVe'),
  a(KU,'Jelang Nataru, Puan Minta Pemerintah Pastikan Jalur Mudik hingga Stok Pangan Aman','https://kumparan.com/abid-raihan-1721625947114507039/jelang-nataru-puan-minta-pemerintah-pastikan-jalur-mudik-hingga-stok-pangan-aman-28mF34X2xfC'),
  a(R,'Tips Hemat BBM Saat Mudik Nataru dari Gaya Mengemudi',RE+'tq4rrg423/tips-hemat-bbm-saat-mudik-nataru-dari-gaya-mengemudi')])

topic('banjir','Hujan lebat picu banjir dan longsor di Jabodetabek dan Jawa Barat; BMKG minta warga siaga','id','sosial','umum',[],
 ['BMKG','hujan lebat'],
 'Hujan deras merendam enam RT di Jakarta Selatan hingga 130 cm, menggenangi underpass Stasiun Depok, merendam asrama polisi di Bandung, dan memicu longsor yang menahan KA Pangrango di Cicurug. BMKG memperingatkan hujan lebat di belasan provinsi dan potensi banjir Jabodetabek selama libur Nataru.',
 [a(A,'BPBD DKI catat enam RT di Jakarta Selatan banjir hingga 130 cm',ANT+'berita/5924510/bpbd-dki-catat-enam-rt-di-jakarta-selatan-banjir-hingga-130-cm',True),
  a(A,'Asrama Polisi di Bandung terendam banjir dampak tanggul irigasi jebol',ANT+'foto/5923277/asrama-polisi-di-bandung-terendam-banjir-dampak-tanggul-irigasi-jebol',True),
  a(A,'Hujan deras picu tanah longsor timbun jalur kereta Cicurug-Parungkuda Sukabumi',ANT+'foto/5924216/hujan-deras-picu-tanah-longsor-timbun-jalur-kereta-cicurug-parungkuda-sukabumi'),
  a(D,'KA Pangrango Bogor-Sukabumi Tertahan di Cicurug Imbas Longsor Tutupi Rel',DN+'d-8800925/ka-pangrango-bogor-sukabumi-tertahan-di-cicurug-imbas-longsor-tutupi-rel'),
  a(D,'Underpass Stasiun Depok Sempat Tergenang Usai Hujan Deras, KCI Minta Maaf',DN+'d-8801529/underpass-stasiun-depok-sempat-tergenang-usai-hujan-deras-kci-minta-maaf'),
  a(C,'Hujan Lebat Guyur Sejumlah Wilayah RI Hari Ini, Termasuk Jakarta','https://www.cnbcindonesia.com/tech/20261216081420-37-794587/hujan-lebat-guyur-sejumlah-wilayah-ri-hari-ini-termasuk-jakarta'),
  a(R,'Motor Hanyut Terbawa Banjir Ditemukan di Sungai Cipeujeuh Cimahi','https://rejabar.republika.co.id/berita/tq52gh282/motor-hanyut-terbawa-banjir-ditemukan-di-sungai-cipeujeuh-cimahi'),
  a(R,'100 Petak Kolam Ikan di Waduk Saguling Rusak Diterjang Banjir Bandang, 10 Ton Ikan Mati','https://rejabar.republika.co.id/berita/tq4wxi282/100-petak-kolam-ikan-di-waduk-saguling-rusak-diterjang-banjir-bandang-10-ton-ikan-mati'),
  NB_1, NB_2, NB_3, NB_4])

topic('g20','KTT G20 Miami berakhir: Trump-Xi sepakati kerja sama cip, Prabowo berjabat tangan dengan Trump','world','geopolitik','politik',['politik','ekonomi'],
 ['G20','Prabowo','Trump','Xi Jinping'],
 'Di sela hari terakhir KTT G20 Miami, Trump dan Xi Jinping bertemu dan menyatakan kerja sama di bidang semikonduktor serta membahas batasan pengembangan AI; KTT menghasilkan Deklarasi Doral. Prabowo berbincang dan berjabat tangan dengan Trump, berdiskusi dengan pemimpin MIKTA, dan menghadiri sesi ketahanan energi; Trump juga melontarkan klaim soal Greenland.',
 [a(D,'Momen Trump Berbincang dengan Prabowo di Sela KTT G20: We Love You',DN+'d-8801503/momen-trump-berbincang-dengan-prabowo-di-sela-ktt-g20-we-love-you'),
  a(A,'Prabowo dan Trump berjabat tangan di sela KTT G20 Miami',ANT+'berita/5924552/prabowo-dan-trump-berjabat-tangan-di-sela-ktt-g20-miami'),
  a(A,'Presiden hadiri rangkaian KTT G20 hari kedua, bahas ketahanan energi',ANT+'video/5923910/presiden-hadiri-rangkaian-ktt-g20-hari-kedua-bahas-ketahanan-energi'),
  a(A,'Deklarasi Doral hasil pertemuan G20 2026',ANT+'infografik/5923808/deklarasi-doral-hasil-pertemuan-g20-2026'),
  a(A,'Trump bahas batasan pengembangan AI dengan Xi Jinping di KTT G20',ANT+'berita/5923262/trump-bahas-batasan-pengembangan-ai-dengan-xi-jinping-di-ktt-g20',True),
  a(A,'Di G20, X Jinping temui Presiden Brazil, Prancis serta PM Inggris',ANT+'berita/5923289/di-g20-x-jinping-temui-presiden-brazil-prancis-serta-pm-inggris',True),
  a(KU,'Trump dan Xi Jinping Bertemu di Sela G20 Miami, Kesepakatan Semikonduktor AS-China Terjalin','https://kumparan.com/kumparannews/trump-dan-xi-jinping-bertemu-di-sela-g20-miami-kesepakatan-semikonduktor-as-china-terjalin-28mAcbgBZZF'),
  a(CN,'Trump di KTT G20: Greenland Kini Milik Kami','https://www.cnnindonesia.com/internasional/20261216111238-134-1439458/trump-di-ktt-g20-greenland-kini-milik-kami'),
  a(NK,'Trump and Xi pledge chip cooperation at final summit of year, China says','https://asia.nikkei.com/spotlight/trump-xi-summit/trump-and-xi-pledge-chip-cooperation-at-final-summit-of-year-china-says'),
  a(KD,'Prabowo dan Pemimpin MIKTA Bahas Peran Negara Kekuatan Menengah di Sela KTT G20','https://katadata.co.id/berita/internasional/6b21ea5f63739/prabowo-dan-pemimpin-mikta-bahas-peran-negara-kekuatan-menengah-di-sela-ktt-g20')])

topic('papua','Wapres Amran pimpin pemulihan Papua pascakonflik Wamena; perantau dipulangkan','id','politik','politik',['politik'],
 ['Andi Amran Sulaiman','Wamena','Papua'],
 'Wakil Presiden Andi Amran Sulaiman menggelar rapat perdananya di Setwapres sejak pukul 05.00 untuk mempercepat pemulihan Papua pascakonflik Wamena, termasuk anggaran Rp790 miliar untuk infrastruktur dan pengiriman alat pertanian. Ratusan perantau asal Jawa Tengah dipulangkan dari Papua.',
 [a(A,'Wapres Andi Amran Sulaiman pimpin rakor pemulihan pascakonflik Papua',ANT+'foto/5923565/wapres-andi-amran-sulaiman-pimpin-rakor-pemulihan-pascakonflik-papua',True),
  a(A,'Pemerintah siapkan Rp790 miliar untuk perbaikan infrastruktur Wamena',ANT+'berita/5923364/pemerintah-siapkan-rp790-miliar-untuk-perbaikan-infrastruktur-wamena',True),
  a(A,'Kementan kirim alsintan ke Papua, percepat pemulihan pascakonflik',ANT+'video/5924567/kementan-kirim-alsintan-ke-papua-percepat-pemulihan-pascakonflik'),
  a(A,'DIY pastikan anak penyintas insiden Wamena dapat hak pendidikan',ANT+'video/5924045/diy-pastikan-anak-penyintas-insiden-wamena-dapat-hak-pendidikan'),
  a(R,'Wapres Amran Awali Rapat Pukul 05.00, Kumpulkan Pejabat Bahas Papua',RN+'tq4mpe377/wapres-amran-awali-rapat-pukul-0500-kumpulkan-pejabat-bahas-papua'),
  a(R,'Pulangnya Ratusan Perantau Jateng dari Papua','https://rejogja.republika.co.id/berita/tq53sr282/pulangnya-ratusan-perantau-jateng-dari-papua'),
  a(R,'Wapres Amran Bantah Pengungsi di Papua Tercecer','https://republika.co.id/page/shorts/yt-tq4o721945315347/wapres-amran-bantah-pengungsi-di-papua-tercecer'),
  a(B,'Amran Gelar Rapat Perdana di Setwapres, Dimulai Jam 05.00 WIB','https://kabar24.bisnis.com/read/20261216/15/2029961/amran-gelar-rapat-perdana-di-setwapres-dimulai-jam-0500-wib'),
  a(KU,'Foto: Momen Amran Rapat Perdana Pukul 5 Pagi di Istana Wapres','https://kumparan.com/syawal-darisman/foto-momen-amran-rapat-perdana-pukul-5-pagi-di-istana-wapres-28m9DihanGx'),
  a(TI,'230 Warga Jateng Dipulangkan, Pemprov Siapkan Bantuan','https://tirto.id/230-warga-jateng-dipulangkan-pemprov-siapkan-bantuan-ieUH')])

topic('ihsg','IHSG turun empat hari beruntun ke 5.076, tertekan kenaikan BI-Rate','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI'],
 'IHSG ditutup melemah 0,87% ke 5.076 pada 16 Desember, penurunan empat hari berturut-turut, dan sempat ambruk 1% setelah BI mengumumkan kenaikan suku bunga. Saham bank besar seperti TLKM dan BMRI menjadi pemberat utama.',
 [a(KT,'IHSG Ditutup Turun 0,87% ke 5.076 pada Rabu (16/12), ICBP, HRTA, ISAT Top Losers LQ45',KTI+'ihsg-ditutup-turun-087-ke-5076-pada-rabu-1612-icbp-hrta-isat-top-losers-lq45'),
  a(KT,'IHSG Turun 4 Hari Berturut-turut, Cek Saham Net Sell Terbesar Asing, Rabu (16/12)',KTI+'ihsg-turun-4-hari-berturut-turut-cek-saham-net-sell-terbesar-asing-rabu-1612'),
  a(C,'IHSG Ditutup Melemah 0,87% ke Level 5.076,01',CM+'20261216155451-17-794828/ihsg-ditutup-melemah-087-ke-level-507601'),
  a(C,'IHSG Dibuka Melemah 0,28% ke Level 5.106',CM+'20261216085453-17-794611/ihsg-dibuka-melemah-028-ke-level-5106'),
  a(C,'Breaking! IHSG Turun 1%, Ini Penyebabnya',CM+'20261216140232-17-794770/breaking-ihsg-turun-1-ini-penyebabnya'),
  a(B,'Top Laggards IHSG Hari Ini: Saham TLKM & BMRI Puncaki Daftar','https://market.bisnis.com/read/20261216/7/2030221/top-laggards-ihsg-hari-ini-saham-tlkm-bmri-puncaki-daftar'),
  a(B,'Rekomendasi Saham dan Pergerakan IHSG Hari Ini Rabu 16 Desember 2026','https://market.bisnis.com/read/20261216/7/2029918/rekomendasi-saham-dan-pergerakan-ihsg-hari-ini-rabu-16-desember-2026'),
  BI_IHSG_1, BI_IHSG_2])

topic('kowani','Dugaan penyekapan Yenny Wahid di Gedung Kowani; dualisme kepengurusan memanas','id','sosial','politik',['politik'],
 ['Yenny Wahid','Kowani'],
 'Polisi mengusut dugaan penyekapan Yenny Wahid dan rekan di Gedung Kowani dan menjaga kantor organisasi itu; kubu Nannie Hadi membantah menyekap tetapi mengakui sempat menggembok kantor. Peristiwa ini berakar pada dualisme kepengurusan Kowani.',
 [a(CN,'Kantor KOWANI Dijaga Polisi Pasca Penyekapan Yenny Wahid','https://www.cnnindonesia.com/nasional/20261216111321-12-1439459/kantor-kowani-dijaga-polisi-pasca-penyekapan-yenny-wahid'),
  a(R,'Polisi Usut Dugaan Penyekapan Terhadap Yenny Wahid Dkk di Gedung Kowani',RN+'tq4k6x409/polisi-usut-dugaan-penyekapan-terhadap-yenny-wahid-dkk-di-gedung-kowani'),
  a(R,'KOWANI Tegaskan Komitmen Jaga Persatuan dan Marwah Organisasi Perempuan Indonesia',RN+'tq4hmy522/kowani-tegaskan-komitmen-jaga-persatuan-dan-marwah-organisasi-perempuan-indonesia'),
  a(TI,'Menilik Akar Kisruh Dualisme Kowani: Yenny Wahid vs Nannie Hadi','https://tirto.id/menilik-akar-kisruh-dualisme-kowani-yenny-wahid-vs-nannie-hadi-ieUj'),
  a(KU,'Kubu Nannie Bantah Sekap Yenny Wahid, Akui Sempat Gembok Kantor Kowani','https://kumparan.com/mirsan-simamora/kubu-nannie-bantah-sekap-yenny-wahid-akui-sempat-gembok-kantor-kowani-28m7rOkCcbx')])

topic('persija','Gol telat Victor Dethan bawa Persija kalahkan Madura United dan kembali ke puncak Super League','id','olahraga','umum',[],
 ['Persija'],
 'Persija Jakarta menang atas Madura United lewat gol telat Victor Dethan dan menggeser Dewa United dari puncak klasemen Super League.',
 [a(R,'Gol Telat Victor Dethan Antar Persija Kembali ke Puncak Klasemen Super League',RN+'tq4yoc348/gol-telat-victor-dethan-antar-persija-kembali-ke-puncak-klasemen-super-league'),
  a(TI,'Gol Telat Dethan Bawa Persija ke Puncak Klasemen Geser Dewa','https://tirto.id/hasil-persija-vs-madura-united-update-klasemen-super-league-2026-ieRU'),
  a(A,'Persija Jakarta menang atas Madura United',ANT+'foto/5924576/persija-jakarta-menang-atas-madura-united'),
  a(D,'Dewa United Puncaki Klasemen Super League, Hari Ini Persija Vs Madura United!','https://sport.detik.com/sepakbola/liga-indonesia/d-8800132/dewa-united-puncaki-klasemen-super-league-hari-ini-persija-vs-madura-united')])

topic('makar','Kasus makar Listyo Sigit: profil dan peran tiga perwira tersangka baru, isu keracunan MBG ikut disidik','id','hukum','politik',['politik'],
 ['Listyo Sigit','Bareskrim','Polri','MBG'],
 'Media mengupas profil dan modus tiga perwira polisi yang menjadi tersangka baru kasus dugaan makar, yang disebut bertugas mengintai ring 1 Istana. Penyidik juga memasukkan kasus keracunan MBG sebagai bahan penyidikan.',
 [a(T,'Tuduhan Meluas Tiga Tersangka Baru Makar Listyo Sigit','https://www.tempo.co/hukum/tiga-tersangka-baru-makar-listyo-sigit-2310345'),
  a(KD,'Profil Tiga Perwira Polisi Tersangka Baru Kasus Makar','https://katadata.co.id/berita/nasional/6b222f4928696/profil-tiga-perwira-polisi-tersangka-baru-kasus-makar'),
  a(KD,'Modus Tiga Perwira Tersangka Baru Kasus Makar Bertugas Intai Ring 1 Istana','https://katadata.co.id/berita/nasional/6b2219d64c4b3/modus-tiga-perwira-tersangka-baru-kasus-makar-bertugas-intai-ring-1-istana'),
  a(CN,'Keracunan MBG Masuk Bahan Penyidikan Kasus Makar ke Prabowo','https://www.cnnindonesia.com/nasional/20261216113103-12-1439466/keracunan-mbg-masuk-bahan-penyidikan-kasus-makar-ke-prabowo')])

topic('bgn','Sidang perdana korupsi pengadaan motor listrik BGN: kolonel TNI didakwa rugikan negara Rp863 miliar','id','hukum','umum',[],
 ['BGN','MBG','TNI'],
 'Sidang perdana kasus korupsi pengadaan motor listrik untuk program MBG di Badan Gizi Nasional digelar secara koneksitas karena melibatkan seorang kolonel TNI. Eks Sekretaris Deputi BGN dan Kolonel Budi Utomo didakwa merugikan negara Rp863 miliar.',
 [a(A,'Ada kolonel TNI, sidang kasus korupsi motor di BGN digelar koneksitas',ANT+'berita/5923418/ada-kolonel-tni-sidang-kasus-korupsi-motor-di-bgn-digelar-koneksitas'),
  a(A,'Eks Sekretaris Deputi BGN jalani sidang perdana kasus korupsi motor',ANT+'berita/5923409/eks-sekretaris-deputi-bgn-jalani-sidang-perdana-kasus-korupsi-motor'),
  a(A,'Eks Sekretaris Deputi BGN didakwa rugikan negara Rp863 miliar',ANT+'berita/5924585/eks-sekretaris-deputi-bgn-didakwa-rugikan-negara-rp863-miliar'),
  a(A,'Para terdakwa kasus korupsi proyek pengadaan motor listrik di BGN jalani sidang dakwaan',ANT+'foto/5923706/para-terdakwa-kasus-korupsi-proyek-pengadaan-motor-listrik-di-bgn-jalani-sidang-dakwaan'),
  a(R,'Satu Kolonel TNI Mulai Disidang di Kasus Korupsi Motor Listrik MBG, Sidang Secara Koneksitas',RN+'tq4igb409/satu-kolonel-tni-mulai-disidang-di-kasus-korupsi-motor-listrik-mbg-sidang-secara-koneksitas'),
  a(R,'Kolonel Budi Utomo Didakwa Rugikan Negara Rp 863 Miliar Terkait Pengadaan Motor Listrik',RN+'tq55cy487/kolonel-budi-utomo-didakwa-rugikan-negara-rp-863-miliar-terkait-pengadaan-motor-listrik'),
  a(T,'Sidang Perdana Korupsi Pengadaan Motor Listrik MBG','https://www.tempo.co/hukum/sidang-perdana-korupsi-pengadaan-motor-listrik-mbg-2310432')])

topic('minyak','Harga minyak rebound dari level terendah empat bulan, Brent ke US$83,58','world','energi','energi',['energi','ekonomi'],
 ['Brent','minyak mentah'],
 'Harga minyak sempat jatuh ke level terendah empat bulan karena kekhawatiran surplus pasokan, lalu berbalik naik pada 16 Desember seiring turunnya stok minyak AS dan serangan terhadap kapal tanker. Pergerakan minyak juga disebut menjadi penentu arah rupiah setelah kenaikan BI-Rate.',
 [a(KT,'Harga Minyak Dunia Menguat Rabu (16/12), Brent ke US$ 83,58 per Barel',KTN+'harga-minyak-dunia-menguat-rabu-1612-brent-ke-us-8358-per-barel'),
  a(KT,'Harga Minyak Dunia Rebound dari Level Terendah Empat Bulan, Ini Pemicunya',KTN+'harga-minyak-dunia-rebound-dari-level-terendah-empat-bulan-ini-pemicunya'),
  a(KT,'Harga Minyak Naik 3%, Dipicu Penurunan Stok Minyak AS dan Serangan Kapal Tanker',KTN+'harga-minyak-naik-3-dipicu-penurunan-stok-minyak-as-dan-serangan-kapal-tanker'),
  BI_OIL,
  a(C,'Harga Minyak Anjlok Terendah 4 Bulan, Ancaman Surplus Bikin Was-Was','https://www.cnbcindonesia.com/research/20261216100010-128-794630/harga-minyak-anjlok-terendah-4-bulan-ancaman-surplus-bikin-was-was'),
  a(KD,'Harga Minyak Brent Dekati US$ 83 per Barel, Terendah dalam 4 Bulan','https://katadata.co.id/berita/energi/6b2204c34788c/harga-minyak-brent-dekati-us-83-per-barel-terendah-dalam-4-bulan')])

topic('iran','Iran perintahkan militer terobos blokade laut AS; kapal tanker tenggelam di lepas Djibouti','world','geopolitik','politik',['politik','energi'],
 ['Iran','IRGC'],
 'Dewan Keamanan Nasional Iran memerintahkan militer, termasuk IRGC, mulai menerobos blokade maritim AS dan mengancam menyerang armada AS. Perang meluas dengan kapal tanker yang tenggelam di lepas Djibouti dan serangan ke pembangkit listrik di Arab Saudi.',
 [a(A,'Dewan Keamanan Iran: Militer terima perintah terobos blokade AS',ANT+'berita/5923307/dewan-keamanan-iran-militer-terima-perintah-terobos-blokade-as',True),
  a(R,'IRGC Diperintah Mulai Dobrak Blokade Maritim, Armada AS akan Dirudal',RN+'tq4em2409/irgc-diperintah-mulai-dobrak-blokade-maritim-armada-as-akan-dirudal'),
  a(AJ,'Iran war live: Tanker hit, sinks off Djibouti; Saudi power plant struck',AJN+'liveblog/2026/12/16/iran-war-live-tehran-moves-to-break-the-blockade-as-orders-go-out')])

topic('silva','Kasus pembunuhan Silva: MA tunjuk PN Surabaya, tim Hotman ingin sidang tetap di Malang','id','hukum','umum',[],
 ['Silva','Hotman Paris'],
 'Mahkamah Agung menunjuk PN Surabaya untuk menyidangkan empat tersangka kasus pembunuhan Silva, sementara tim kuasa hukum keluarga yang dipimpin Hotman Paris ingin sidang tetap di PN Malang dan meminta Kejagung mengkaji ulang penerapan UU Sistem Peradilan Pidana Anak.',
 [a(B,'MA Tunjuk PN Surabaya Gelar Sidang 4 Tersangka Kasus Silva, Begini Skema Hukumnya','https://surabaya.bisnis.com/read/20261216/531/2030172/ma-tunjuk-pn-surabaya-gelar-sidang-4-tersangka-kasus-silva-begini-skema-hukumnya'),
  a(L,'Hotman Minta Kejagung Kaji Ulang Penerapan UU SPPA di Kasus Silva',LN+'8355458/hotman-minta-kejagung-kaji-ulang-penerapan-uu-sppa-di-kasus-silva'),
  a(CN,'Tim Hotman Ingin Sidang Kasus Silva Tetap di PN Malang, Bukan Surabaya','https://www.cnnindonesia.com/nasional/20261216200937-12-1439740/tim-hotman-ingin-sidang-kasus-silva-tetap-di-pn-malang-bukan-surabaya')])

topic('dagangas','RI teken amandemen perjanjian dagang (ART) dengan AS di tengah ancaman tarif','world','ekonomi','ekonomi',['ekonomi','politik'],
 ['Amerika Serikat','perjanjian dagang'],
 'Indonesia menandatangani amandemen perjanjian dagang resiprokal dengan Amerika Serikat setelah AS mengusulkan tarif hingga 18%, sekaligus mengklaim komitmen investasi US$3,4 miliar.',
 [a(D,'Hadapi Ancaman Tarif AS, RI Teken Amendemen Perjanjian Dagang',DF+'berita-ekonomi-bisnis/d-8800070/hadapi-ancaman-tarif-as-ri-teken-amendemen-perjanjian-dagang'),
  a(B,'RI Teken Amandemen Perjanjian Dagang dengan AS usai Tarif Diusulkan Tertinggi 18%','https://ekonomi.bisnis.com/read/20261216/12/2029988/ri-teken-amandemen-perjanjian-dagang-dengan-as-usai-tarif-diusulkan-tertinggi-18'),
  a(R,'Pemerintah Amandemen ART dengan AS dan Raih Investasi 3,4 Miliar Dolar AS',RE+'tq57cr370/pemerintah-amandemen-art-dengan-as-dan-raih-investasi-34-miliar-dolar-as')])

topic('cpnshut','Seleksi 70 ribu CPNS Kemenhut: Raja Juli janji bebas titipan','id','politik','politik',['politik'],
 ['Raja Juli Antoni','Kemenhut'],
 'Menteri Kehutanan Raja Juli Antoni memastikan seleksi sekitar 70 ribu CPNS kehutanan, termasuk penambahan polisi hutan, berlangsung transparan dan tanpa titipan, meski mengaku banyak menerima permintaan "titip anak".',
 [a(A,'Menhut: Penambahan polhut untuk penuhi standar dunia pengawasan hutan',ANT+'berita/5923583/menhut-penambahan-polhut-untuk-penuhi-standar-dunia-pengawasan-hutan',True),
  a(A,'Menhut pastikan seleksi 70 ribu CPNS Kemenhut berlangsung transparan',ANT+'berita/5924528/menhut-pastikan-seleksi-70-ribu-cpns-kemenhut-berlangsung-transparan'),
  a(R,"Pembukaan CPNS Kemenhut, Raja Juli: Saya Banyak di WA, Minta Tolong 'Titip Anak Saya'",RN+'tq56nf377/pembukaan-cpns-kemenhut-raja-juli-saya-banyak-di-wa-minta-tolong-titip-anak-saya'),
  a(R,'Menhut Pastikan Rekrutmen 70 Ribu CPNS Kehutanan Bebas Titipan',RN+'tq4o36451/menhut-pastikan-rekrutmen-70-ribu-cpns-kehutanan-bebas-titipan'),
  a(K,'Seleksi 70.000 CPNS Kemenhut, Raja Juli: Tak Ada Titip-titipan!','https://nasional.kompas.com/read/2026/12/16/19443671/seleksi-70000-cpns-kemenhut-raja-juli-tak-ada-titip-titipan')])

topic('lembang','Siswa SMP di Lembang serang teman dengan pisau sambil siaran langsung, dikeluarkan dari sekolah','id','sosial','umum',[],
 ['Bandung Barat','SMPIT Ibnu Khaldun'],
 'Seorang siswa kelas IX SMPIT Ibnu Khaldun di Lembang, Bandung Barat, menyerang tiga temannya dengan pisau sambil menyiarkan langsung; polisi menyebut ia meniru aksi di Amerika, dan sekolah mengeluarkannya.',
 [a(R,'Polisi: Serangan Remaja Bandung Barat Tiru Aksi di Amerika','https://rejabar.republika.co.id/berita/tq4vgu393/polisi-serangan-remaja-bandung-barat-tiru-aksi-di-amerika'),
  a(R,'Siswa SMPIT Ibnu Khaldun yang Serang Teman-temannya Dikeluarkan dari Sekolah','https://rejabar.republika.co.id/berita/tq4wf5282/siswa-smpit-ibnu-khaldun-yang-serang-temantemannya-dikeluarkan-dari-sekolah'),
  a(A,'SMPIT Ibnu Khaldun keluarkan siswa Kelas IX pelaku penyerangan 3 teman',ANT+'berita/5924813/smpit-ibnu-khaldun-keluarkan-siswa-kelas-ix-pelaku-penyerangan-3-teman'),
  a(KU,'Kronologi Siswa SMP di Lembang Serang Teman-temannya Pakai Pisau Sambil Live','https://kumparan.com/kumparannews/kronologi-siswa-smp-di-lembang-serang-teman-temannya-pakai-pisau-sambil-live-28m966cvDfr')])

topic('persib','Jelang Persib vs JDT di ASEAN Club Championship','world','olahraga','umum',[],
 ['Persib','JDT'],
 'Persib Bandung bersiap menjamu Johor Darul Takzim di ASEAN Club Championship; pelatih Persib menilai Liga Indonesia lebih berat daripada liga Malaysia.',
 [a(CN,'Head to Head Persib vs JDT Jelang Duel di ASEAN Club Championship','https://www.cnnindonesia.com/olahraga/20261216111225-142-1439457/head-to-head-persib-vs-jdt-jelang-duel-di-asean-club-championship'),
  a(R,'Jelang Hadapi JDT, Pelatih Persib Sebut Liga Indonesia Lebih Berat dari Malaysia','https://skor.id/posts/798261/jelang-hadapi-jdt-pelatih-persib-sebut-liga-indonesia-lebih-berat-dari-malaysia'),
  a(R,'Link Live Streaming Persib vs JDT di ASEAN Club Championship 2026-2027','https://skor.id/posts/798316/link-live-streaming-persib-vs-jdt-di-asean-club-championship-2026-2027'),
  a(K,'Pelatih Persib Bandingkan Liga Malaysia dan Liga Indonesia Jelang Laga Kontra JDT','https://bola.kompas.com/read/2026/12/16/17222348/pelatih-persib-bandingkan-liga-malaysia-dan-liga-indonesia-jelang-laga-kontra')])

topic('pekalongan','KPK usut Bupati Pekalongan Fadia Arafiq: geledah PUPR, periksa legislator','id','hukum','umum',[],
 ['KPK','Fadia Arafiq'],
 'KPK menggeledah rumah dan kantor Dinas PUPR Pekalongan serta memeriksa empat anggota DPRD terkait dugaan pemerasan dan pencucian uang oleh Bupati Fadia Arafiq, termasuk soal aliran dana ke partai.',
 [a(D,'KPK Geledah Rumah-Kantor Dinas PUPR Pekalongan Terkait Kasus TPPU Fadia Arafiq',DN+'d-8801519/kpk-geledah-rumah-kantor-dinas-pupr-pekalongan-terkait-kasus-tppu-fadia-arafiq'),
  a(D,'KPK Duga Bupati Fadia Arafiq Peras Developer Perumahan Ratusan Juta',DN+'d-8801491/kpk-duga-bupati-fadia-arafiq-peras-developer-perumahan-ratusan-juta'),
  a(D,'Periksa 4 Legislator Pekalongan, KPK Usut Aliran Uang ke Bupati Fadia Arafiq',DN+'d-8801488/periksa-4-legislator-pekalongan-kpk-usut-aliran-uang-ke-bupati-fadia-arafiq'),
  a(K,'Diperiksa KPK, Anggota DPRD Kabupaten Pekalongan Golkar Mengaku Ditanya soal Dugaan Aliran Dana Fadia ke Partai','https://regional.kompas.com/read/2026/12/16/205659678/diperiksa-kpk-anggota-dprd-kabupaten-pekalongan-golkar-mengaku-ditanya-soal')])

topic('emas','Bea Cukai Soekarno-Hatta bongkar penyelundupan emas, kurir diupah Rp5 juta','id','hukum','umum',[],
 ['Bea Cukai','Soekarno-Hatta'],
 'Bea Cukai Soekarno-Hatta mengungkap penyelundupan emas yang disembunyikan dalam bingkai musik dengan kurir yang diupah Rp5 juta; sepanjang tahun tercatat 77 kasus senilai Rp291 miliar digagalkan.',
 [a(A,'Kurir penyelundupan emas di Bandara Soetta diupah Rp5 juta',ANT+'berita/5924114/kurir-penyelundupan-emas-di-bandara-soetta-diupah-rp5-juta',True),
  a(A,'BC Soetta ungkap penyelundupan emas dalam music frame',ANT+'berita/5924048/bc-soetta-ungkap-penyelundupan-emas-dalam-music-frame',True),
  a(K,'Bea Cukai Soekarno-Hatta Gagalkan 77 Kasus Penyelundupan Emas Senilai Rp 291 Miliar','https://megapolitan.kompas.com/read/2026/12/16/23165241/bea-cukai-soekarno-hatta-gagalkan-77-kasus-penyelundupan-emas-senilai-rp')])

topic('ijazah','Ijazah Jokowi: MA tolak kasasi UGM, Rismon ungkap awal tudingan hingga berdamai','id','hukum','politik',['politik'],
 ['Jokowi','UGM'],
 'Mahkamah Agung menolak kasasi UGM terkait keterbukaan informasi ijazah Joko Widodo. Di persidangan, Rismon mengakui hasil penelitiannya berubah dan menceritakan awal tudingan hingga berdamai, sementara teman kuliah Jokowi menunjukkan foto wisuda bersama.',
 [a(A,'MA tolak kasasi UGM terkait keterbukaan informasi ijazah Jokowi',ANT+'berita/5923079/ma-tolak-kasasi-ugm-terkait-keterbukaan-informasi-ijazah-jokowi',True),
  a(K,'Rismon Ungkap Awal Mula Tuding Ijazah Jokowi Palsu hingga Akhirnya Berdamai','https://megapolitan.kompas.com/read/2026/12/16/17412921/rismon-ungkap-awal-mula-tuding-ijazah-jokowi-palsu-hingga-akhirnya'),
  a(K,'Rismon Akui Hasil Penelitian Berubah, Sebut Wajah Jokowi dengan Foto Ijazah Cocok 58 Persen','https://megapolitan.kompas.com/read/2026/12/16/16382531/rismon-akui-hasil-penelitian-berubah-sebut-wajah-jokowi-dengan-foto'),
  a(K,'"Ini Kawan Kami Joko Widodo", Teman Kuliah Tunjukkan Foto Wisuda Bareng Jokowi di Depan Hakim','https://megapolitan.kompas.com/read/2026/12/16/14290361/ini-kawan-kami-joko-widodo-teman-kuliah-tunjukkan-foto-wisuda-bareng')])

topic('ukraina','Perang Rusia-Ukraina: serangan mematikan di tengah pertukaran tahanan, 46 WNI gabung militer asing','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina'],
 'Rusia melancarkan serangan mematikan ke Ukraina saat pertukaran tahanan terbesar dalam perang masih berlangsung, dan Zelenskyy menawarkan diri mundur demi mengakhiri perang. Kemlu mengungkap 46 WNI bergabung dengan militer asing dalam perang tersebut.',
 [a(AJ,'Russia hits Ukraine with deadly attacks as biggest prisoner swap continues',AJN+'2026/12/16/russia-hits-ukraine-with-deadly-attacks-as-biggest-prisoner-swap-under-way'),
  a(AJ,'Zelenskyy offers to step down: What will it take to end Russia-Ukraine war?',AJN+'2026/12/16/zelenskyy-offers-to-step-down-what-will-it-take-to-end-russia-ukraine-war'),
  a(C,'Kemlu Ungkap 46 WNI Gabung Militer Asing di Perang Rusia-Ukraina','https://www.cnbcindonesia.com/news/20261216203508-4-794911/kemlu-ungkap-46-wni-gabung-militer-asing-di-perang-rusia-ukraina')])

topic('esports','Kejuaraan Dunia IESF WEC 2026 di Banten: timnas esports penuhi target hari pertama','id','olahraga','umum',[],
 ['IESF WEC 2026','timnas esports'],
 'Banten menjadi tuan rumah Kejuaraan Dunia Esports IESF 2026 yang diikuti 95 negara, dan timnas esports Indonesia memenuhi target pada hari pertama.',
 [a(A,'Timnas esports Indonesia penuhi target pada hari pertama IESF WEC 2026',ANT+'berita/5923007/timnas-esports-indonesia-penuhi-target-pada-hari-pertama-iesf-wec-2026',True),
  a(A,'Kejuaraan dunia esport 2026',ANT+'foto/5924030/kejuaraan-dunia-esport-2026'),
  a(L,'Banten Jadi Tuan Rumah IESF World Esports Championship 2026 bagi 95 Negara','https://www.liputan6.com/tekno/read/8355164/banten-jadi-tuan-rumah-iesf-world-esports-championship-2026-bagi-95-negara')])

topic('mkcapres','MK tolak gugatan diskualifikasi kemenangan Prabowo-Gibran di Pilpres 2024','id','hukum','politik',['politik'],
 ['Mahkamah Konstitusi','Prabowo'],
 'Mahkamah Konstitusi menyatakan permohonan yang mempersoalkan keabsahan pasangan capres-cawapres Pilpres 2024 tidak dapat diterima.',
 [a(A,'MK nyatakan permohonan keabsahan Capres 2024 tidak dapat diterima',ANT+'berita/5924447/mk-nyatakan-permohonan-keabsahan-capres-2024-tidak-dapat-diterima'),
  a(R,'MK Tolak Gugatan Diskualifikasi Kemenangan Prabowo-Gibran pada Pilpres 2024',RN+'tq4ug6484/mk-tolak-gugatan-diskualifikasi-kemenangan-prabowogibran-pada-pilpres-2024')])

topic('ieucepa','Persiapan IEU-CEPA: RI siap standardisasi, bidik ekspor ke Eropa US$25,39 miliar','world','ekonomi','ekonomi',['ekonomi'],
 ['IEU-CEPA','Uni Eropa'],
 'Menjelang berlakunya perjanjian dagang Indonesia-Uni Eropa (IEU-CEPA), pemerintah menyatakan siap memenuhi standardisasi dan menargetkan ekspor ke Eropa US$25,39 miliar pada 2027.',
 [a(A,'Indonesia pastikan siap penuhi standardisasi jelang IEU-CEPA',ANT+'berita/5923457/indonesia-pastikan-siap-penuhi-standardisasi-jelang-ieu-cepa'),
  a(B,'IEU-CEPA Bidik Ekspor RI ke Eropa US$25,39 Miliar pada 2027','https://ekonomi.bisnis.com/read/20261216/12/2030077/ieu-cepa-bidik-ekspor-ri-ke-eropa-us2539-miliar-pada-2027')])

topic('ojk','OJK jatuhkan sanksi manipulasi saham LUCY, RONY, dan POLL','id','ekonomi','ekonomi',['ekonomi'],
 ['OJK'],
 'OJK menjatuhkan sanksi atas manipulasi saham LUCY, RONY, dan POLL, termasuk mencabut izin wakil perantara pedagang efek dan denda Rp1,16 miliar.',
 [a(A,'OJK jatuhkan sanksi terkait manipulasi saham LUCY, RONY, dan POLL',ANT+'berita/5923460/ojk-jatuhkan-sanksi-terkait-manipulasi-saham-lucy-rony-dan-poll'),
  a(B,'OJK Cabut Izin Wakil Broker dan Denda Rp1,16 Miliar dari Kasus LUCY, RONY, POLL','https://market.bisnis.com/read/20261216/7/2029986/ojk-cabut-izin-wakil-broker-dan-denda-rp116-miliar-dari-kasus-lucy-rony-poll')])

topic('kartukredit','BI perpanjang kebijakan pembayaran minimum kartu kredit dan tarif SKNBI hingga Juni 2027','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank Indonesia'],
 'Bank Indonesia memperpanjang kebijakan batas minimum pembayaran kartu kredit dan tarif SKNBI Rp2.900 hingga 30 Juni 2027.',
 [a(R,'BI Perpanjang Kebijakan Batas Minimum Kartu Kredit dan Tarif SKNBI Rp 2.900 hingga 30 Juni 2027',RE+'tq4y4p370/bi-perpanjang-kebijakan-batas-minimum-kartu-kredit-dan-tarif-sknbi-rp-2900-hingga-30-juni-2027'),
  a(TI,'BI Perpanjang Kebijakan Bayar Kartu Kredit hingga 30 Juni 2027','https://tirto.id/bi-perpanjang-kebijakan-bayar-kartu-kredit-hingga-30-juni-2027-ieUB')])

topic('antam','Harga emas Antam naik Rp12.000 menjadi Rp2,483 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam'],
 'Harga emas batangan Antam naik Rp12.000 menjadi Rp2.483.000 per gram pada 16 Desember.',
 [a(TI,'Harga Emas Antam 16 Des 2026: Naik Rp12.000 Jadi Rp2.483.000','https://tirto.id/harga-emas-antam-16-des-2026-naik-rp12000-jadi-rp2483000-ieTq'),
  a(CN,'Harga Emas Antam Naik Rp12 Ribu Jadi Rp2,483 Juta per Gram Hari Ini','https://www.cnnindonesia.com/ekonomi/20261216090746-92-1439409/harga-emas-antam-naik-rp12-ribu-jadi-rp2483-juta-per-gram-hari-ini')])

topic('bcmalaysia','Bea Cukai dan Kastam Malaysia perluas pengawasan barang ilegal lintas batas','id','hukum','umum',[],
 ['Bea Cukai','Malaysia'],
 'Bea Cukai Indonesia dan Kastam Diraja Malaysia memperkuat kerja sama pengawasan barang ilegal di perbatasan dalam pertemuan bilateral ke-22.',
 [a(K,'Bea Cukai Indonesia dan Kastam Malaysia Perluas Pengawasan Barang Ilegal','https://nasional.kompas.com/read/2026/12/16/17411681/bea-cukai-indonesia-dan-kastam-malaysia-perluas-pengawasan-barang-ilegal'),
  a(R,'Bea Cukai dan JKDM Perkuat Kerja Sama Pengawasan Lintas Batas dalam Pertemuan Bilateral ke-22','https://republika.co.id/berita//tq4wfx490/bea-cukai-dan-jkdm-perkuat-kerja-sama-pengawasan-lintas-batas-dalam-pertemuan-bilateral-ke-22')])

topic('buronan','Buronan narkoba Malaysia yang kabur ke Indonesia ditangkap di Tarakan dan diserahkan','id','hukum','umum',[],
 ['Polri','Malaysia'],
 'Polri menangkap buronan kasus narkoba asal Malaysia di Tarakan dan menyerahkannya kepada otoritas Malaysia.',
 [a(L,'Polri Serahkan Buronan Narkoba Malaysia yang Kabur ke Indonesia',LN+'8355356/polri-serahkan-buronan-narkoba-malaysia-yang-kabur-ke-indonesia'),
  a(R,'Jejak Buronan Narkoba Malaysia Berakhir di Tarakan','https://visual.republika.co.id/berita/tq4uqt375/jejak-buronan-narkoba-malaysia-berakhir-di-tarakan')])

topic('spanyol','Mantan Mendagri Spanyol divonis 12 tahun penjara karena korupsi','world','hukum','umum',[],
 ['Spanyol'],
 'Pengadilan Spanyol menjatuhkan vonis 12 tahun penjara kepada mantan menteri dalam negeri dalam perkara korupsi.',
 [a(AJ,'Former Spanish interior minister sentenced to 12 years in corruption case',AJN+'2026/12/16/former-spanish-interior-minister-sentenced-to-12-years-in-corruption-case'),
  a(C,'Mantan Menteri Dalam Negeri Ini Divonis 12 Tahun terkait Korupsi','https://www.cnbcindonesia.com/news/20261216204257-4-794912/mantan-menteri-dalam-negeri-ini-divonis-12-tahun-terkait-korupsi')])

topic('psg','PSG pertahankan Piala Interkontinental usai kalahkan Mamelodi Sundowns 2-0','world','olahraga','umum',[],
 ['PSG'],
 'Paris Saint-Germain mengalahkan Mamelodi Sundowns 2-0 di final dan mempertahankan gelar Piala Interkontinental.',
 [a(A,'Bungkam Sundowns 2-0, PSG pertahankan gelar Piala Interkontinental',ANT+'berita/5924849/bungkam-sundowns-2-0-psg-pertahankan-gelar-piala-interkontinental'),
  a(R,'Final Piala Interkontinental 2026: Luis Enrique Hormati Mamelodi Sundowns, PSG Diminta Fokus',RN+'tq4y21348/final-piala-interkontinental-2026-luis-enrique-hormati-mamelodi-sundowns-psg-diminta-fokus')])

topic('avengers','Avengers: Doomsday tayang, bioskop buka pukul 06.00 meski skor kritikus rendah','world','hiburan','umum',[],
 ['Avengers: Doomsday'],
 'Film Avengers: Doomsday mulai tayang di bioskop Indonesia dengan jadwal sejak pukul 06.00, di tengah ulasan beragam dan skor Rotten Tomatoes terendah untuk film Avengers.',
 [a(K,'Pukul 06.00 Bisa Nonton Avengers: Doomsday, Catat Daftar Bioskopnya','https://entertainment.kompas.com/read/2026/12/16/173328266/pukul-0600-bisa-nonton-avengers-doomsday-catat-daftar-bioskopnya'),
  a(R,"Ulasan Avengers: Doomsday: Megah, Padat, dan 'Manjakan' Penggemar Lama Marvel",'https://ameera.republika.co.id/berita/tq4tha425/ulasan-avengers-doomsday-megah-padat-dan-manjakan-penggemar-lama-marvel'),
  a(R,'Avengers: Doomsday Jadi Film Avengers dengan Skor Terendah di Rotten Tomatoes','https://ameera.republika.co.id/berita/tq4q5d425/avengers-doomsday-jadi-film-avengers-dengan-skor-terendah-di-rotten-tomatoes')])

radar = [
 {"o":"Kontan","t":"Bahlil Pastikan Proyek Blok Masela Segera Masuk Tahap Konstruksi Utama","u":"https://industri.kontan.co.id/news/bahlil-pastikan-proyek-blok-masela-segera-masuk-tahap-konstruksi-utama"},
 {"o":"Kontan","t":"Kendaraan Listrik Melonjak, Pembangunan SPKLU Baru Capai 61,1% dari Target","u":"https://industri.kontan.co.id/news/kendaraan-listrik-melonjak-pembangunan-spklu-baru-capai-611-dari-target"},
 {"o":"Republika","t":"Hilirisasi Batu Bara Diperluas, Pemerintah Siapkan Insentif untuk Tekan Ketergantungan Impor Energi","u":"https://ekonomi.republika.co.id/berita/tq4wzi490/hilirisasi-batu-bara-diperluas-pemerintah-siapkan-insentif-untuk-tekan-ketergantungan-impor-energi"},
 {"o":"Republika","t":"Industri Sawit Dorong Hilirisasi Pangan dan Energi","u":"https://ekonomi.republika.co.id/berita/tq50rs416/industri-sawit-dorong-hilirisasi-pangan-dan-energi"},
 {"o":"Kompas","t":"Cek Harga BBM Hari Ini 16 Desember 2026 di SPBU Pertamina Se-Indonesia","u":"https://money.kompas.com/read/2026/12/16/090300726/cek-harga-bbm-hari-ini-16-desember-2026-di-spbu-pertamina-se-indonesia"},
 {"o":"Bloomberg","t":"Fire Erupts at LyondellBasell Petrochemical Complex in Channelview","u":"https://www.bloomberg.com/news/articles/2026-12-16/fire-erupts-at-lyondellbasell-chemical-plant-in-texas"},
 {"o":"Nikkei Asia","t":"South Korea's HD Hyundai Electric bets $85mn on US AI power boom","u":"https://asia.nikkei.com/business/energy/south-korea-s-hd-hyundai-electric-bets-85mn-on-us-ai-power-boom"},
]

# ---- compute ----
outlets = old['outlets']
vias = {
 'antara':('Halaman Terkini (salinan 16 Des 12.42 WIB) termasuk bagian Terpopuler di sisi kanan, ditambah halaman Terpopuler (salinan sekitar 16 Des malam); hanya artikel bernomor 16 Des yang dipakai', True, False),
 'detik':('Indeks detikNews dibaca langsung (17 Des dini hari, 20 judul) + indeks detikFinance (salinan 16 Des 08.13 WIB, hanya judul 16 Des) + pencarian khusus situs per tanggal 16 Des; halaman Terpopuler hanya tersedia salinan 15 Des sehingga tidak dihitung', False, False),
 'kompas':('Pencarian khusus situs per tanggal 16 Des (tanpa kata kunci topik); hanya URL bertanggal 2026/12/16', False, False),
 'cnbc':('Indeks dibaca langsung (judul 16 Des 07.22–21.15 WIB) + pencarian khusus situs per tanggal 16 Des', False, False),
 'kontan':('Pencarian khusus situs per tanggal 16 Des (tanpa kata kunci topik)', False, False),
 'bisnis':('Pencarian khusus situs per tanggal 16 Des (tanpa kata kunci topik); URL bertanggal 20261216', False, False),
 'tempo':('Pencarian khusus situs per tanggal 16 Des (tanpa kata kunci topik); tanggal artikel tidak tercantum di URL', False, False),
 'liputan6':('Halaman indeks hanya tersedia salinan 15 Des (di luar jendela); diganti pencarian khusus situs per tanggal 16 Des', False, False),
 'cnn':('Indeks dibaca langsung (salinan 16 Des 12.12 WIB; 2 judul bertanggal 14–15 Des dibuang) + pencarian khusus situs per tanggal 16 Des', False, False),
 'kumparan':('Halaman Trending gagal dibaca (hanya kerangka situs, tanpa judul); diganti pencarian khusus situs per tanggal 16 Des', False, False),
 'katadata':('Halaman indeks hanya tersedia salinan 16 Des 05.48 WIB berisi judul 15 Des (di luar jendela) dan daftar Terpopuler tanpa tanggal sehingga tidak dihitung; diganti pencarian khusus situs per tanggal 16 Des', False, False),
 'tirto':('Pencarian khusus situs per tanggal 16 Des (tanpa kata kunci topik)', False, False),
 'republika':('Beranda dibaca langsung (salinan 16 Des 21.56 WIB) termasuk daftar Terpopuler (7 judul); judul skor.id di beranda Republika dihitung sebagai Republika', True, False),
 'aljazeera':('Halaman News dibaca langsung (salinan 16 Des 10.34 WIB; judul bertanggal 15 Des dibuang) + pencarian khusus situs per tanggal 16 Des', False, False),
 'bloomberg':('Halaman Asia gagal dibaca langsung; diganti pencarian khusus situs per tanggal 16 Des (URL bertanggal 2026-12-16)', False, False),
 'nikkei':('Pencarian khusus situs per tanggal 16 Des; judul tanpa tanggal di URL, dipakai hanya bila isinya jelas peristiwa 16 Des', False, False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
}
for k,(via,pop,failed) in vias.items():
    o = outlets[k]; o['via']=via; o['popular']=pop
    if failed: o['failed']=True
    else: o.pop('failed',None)
name = {k:v['name'] for k,v in outlets.items()}
popularLists = ['Antara','Republika']
nPop = len(popularLists)

for t in T_:
    os_ = sorted({a['o'] for a in t['articles']})
    t['nOutlets']=len(os_); t['nArticles']=len(t['articles'])
    t['nPopular']=len({a['o'] for a in t['articles'] if a['pop']})
    t['outletList']=sorted(name[o] for o in os_)
    assert t['nOutlets']>=2, t['id']
    assert len({a['u'] for a in t['articles']})==len(t['articles']), t['id']
mo = max(t['nOutlets'] for t in T_); ma = max(t['nArticles'] for t in T_)
for t in T_:
    s=t['nOutlets']/mo; v=t['nArticles']/ma; p=t['nPopular']/nPop
    tot=0.60*s+0.25*v+0.15*p
    t['score']={"sebaran":round(s,3),"volume":round(v,3),"populer":round(p,3),"total":round(tot,3)}
    t['w']=round(1+9*tot,1)
T_.sort(key=lambda t:(-t['score']['total'],t['id']))
nodes=[{k:t[k] for k in ['id','label','scope','cat','group','focus','entities','summary','nOutlets','nArticles','nPopular','outletList','articles','score','w']} for t in T_]

links=[]; pairs=set()
for x,y in itertools.combinations(T_,2):
    ux={a['u'] for a in x['articles']}; uy={a['u'] for a in y['articles']}
    n=len(ux&uy)
    if n:
        links.append([x['id'],y['id'],min(3,1+n),f'{n} artikel membahas keduanya','co']); pairs.add(frozenset((x['id'],y['id'])))
for x,y in itertools.combinations(T_,2):
    if frozenset((x['id'],y['id'])) in pairs: continue
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia',)]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={a['u'] for t in T_ for a in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.404","unit":"/US$","change":"+0,09%","dir":"up","note":"Penutupan Rabu 16 Des, menguat setelah BI menaikkan suku bunga (Kontan); CNBC Indonesia mencatat penutupan di Rp18.385","src":"https://investasi.kontan.co.id/news/rupiah-spot-ditutup-menguat-009-ke-rp-18404-per-dolar-as-pada-rabu-1612"},
 {"label":"IHSG","value":"5.076,01","unit":"","change":"−0,87%","dir":"down","note":"Penutupan Rabu 16 Des, turun empat hari berturut-turut dan sempat ambruk 1% setelah pengumuman BI-Rate (CNBC Indonesia, Kontan)","src":"https://www.cnbcindonesia.com/market/20261216155451-17-794828/ihsg-ditutup-melemah-087-ke-level-507601"},
 {"label":"Brent","value":"US$83,58","unit":"/barel","change":"+0,5%","dir":"up","note":"Posisi Rabu 16 Des, rebound dari level terendah empat bulan (US$83,17 pada 15 Des) karena turunnya stok minyak AS (Kontan); perubahan dihitung terhadap penutupan 15 Des","src":"https://internasional.kontan.co.id/news/harga-minyak-dunia-menguat-rabu-1612-brent-ke-us-8358-per-barel"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"RDG BI 16 Des menaikkan BI-Rate 25 bps dari 6,00%, kenaikan kedua berturut-turut setelah November (Bisnis Indonesia, CNBC Indonesia, Tirto)","src":"https://ekonomi.bisnis.com/read/20261216/9/2030066/breaking-bi-naikkan-bi-rate-jadi-625-di-desember-2026"},
]
# judul dibaca: Antara 48+45+10(cari), Detik 20+20+20(terpopuler basi)+10(cari), CNBC 10+10, Liputan6 24(basi)+10, CNN 10+10, Kumparan 0+10,
# Katadata 25(basi)+10, Republika 93, Al Jazeera 19+10, Bloomberg 10, Nikkei 10, Kompas 10+10, Kontan 10, Bisnis 10, Tempo 10, Tirto 10
headlinesRead = 103+70+20+34+20+10+35+93+29+10+10+20+10+10+10+10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-17T06:15:00+07:00",
 "updatedLabel":"Kamis, 17 Desember 2026 · 06.15 WIB",
 "window":"Jendela berita: 16 Des 2026 00.00 – 17 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-16T00:00:00+07:00","end":"2026-12-17T05:30:00+07:00","researched":"17 Desember 2026, 05.23–06.15 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik, dibagi 2 daftar yang berhasil dibaca dan masih dalam jendela hari ini: Antara, Republika). Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 16 media yang dibaca dengan cara yang sama setiap hari, bukan dari topik yang dipilih lebih dulu. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
