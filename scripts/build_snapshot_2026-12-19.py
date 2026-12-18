import json, sys, itertools
OLD = sys.argv[1]; OUT = sys.argv[2]
old = json.load(open(OLD))

A='antara';D='detik';K='kompas';C='cnbc';KT='kontan';B='bisnis';T='tempo';L='liputan6';CN='cnn';KU='kumparan';KD='katadata';TI='tirto';R='republika';AJ='aljazeera';BL='bloomberg';NK='nikkei'

def a(o,t,u,pop=False): return {"o":o,"t":t,"u":u,"pop":pop}
T_ = []
def topic(id,label,scope,cat,group,focus,entities,summary,arts):
    T_.append(dict(id=id,label=label,scope=scope,cat=cat,group=group,focus=focus,entities=entities,summary=summary,articles=arts))

ANT='https://www.antaranews.com/berita/'
CNI='https://www.cnnindonesia.com/'
CNB='https://www.cnbcindonesia.com/'
KDA='https://katadata.co.id/'
TIR='https://tirto.id/'
TMP='https://www.tempo.co/'
KUM='https://kumparan.com/'
L6='https://www.liputan6.com/'
KOM='https://nasional.kompas.com/read/2026/12/18/'
KOMM='https://money.kompas.com/read/2026/12/18/'
RN='https://news.republika.co.id/berita/'

# artikel yang membahas dua topik
POPULER_KU = a(KU,'Populer: Bahlil Jamin BBM Tak Naik sampai 31 Desember; Target 19 Juta Wisman',KUM+'tim-kumparan/populer-bahlil-jamin-bbm-tak-naik-sampai-31-desember-target-19-juta-wisman-28mzIsnGi48')

topic('nataru','Arus libur Nataru dimulai: posko angkutan dibuka, pergerakan 127,78 juta orang diprediksi','id','sosial','umum',[],
 ['Kemenhub','Nataru'],
 'Menteri Perhubungan membuka posko pusat angkutan Natal dan Tahun Baru sementara pergerakan masyarakat diprediksi mencapai 127,78 juta orang. Polisi, pengelola tol, pelabuhan, dan bandara menyiapkan buffer zone, pengaturan kendaraan, serta posko terpadu.',
 [a(R,'Menhub Buka Posko Pusat Angkutan Nataru, Ini Arahannya','https://ekonomi.republika.co.id/berita/tq8k5j490/menhub-buka-posko-pusat-angkutan-nataru-ini-arahannya'),
  a(K,'Buka Posko Nataru, Menhub Tegaskan Jangan Korbankan Keselamatan','https://otomotif.kompas.com/read/2026/12/18/163100315/buka-posko-nataru-menhub-tegaskan-jangan-korbankan-keselamatan'),
  a(TI,'Pergerakan Masyarakat saat Nataru Diprediksi 127,78 Juta Orang',TIR+'pergerakan-masyarakat-saat-nataru-diprediksi-12778-juta-orang-ieZd'),
  a(TI,'Jaga Kualitas Layanan Komunikasi saat Nataru, Komdigi Buka Posko',TIR+'jaga-kualitas-layanan-komunikasi-saat-nataru-komdigi-buka-posko-ieZy'),
  a(A,'Posko Nasional Kemkomdigi kawal ketangguhan telekomunikasi selama liburan','https://megapolitan.antaranews.com/berita/570392/posko-nasional-kemkomdigi-kawal-ketangguhan-telekomunikasi-selama-liburan'),
  a(A,'Bandara Internasional Juwata Tarakan mulai buka Posko Terpadu Nataru',ANT+'5927918/bandara-internasional-juwata-tarakan-mulai-buka-posko-terpadu-nataru'),
  a(A,'Wamenpar tinjau kesiapan fasilitas Setu Babakan jelang liburan',ANT+'5928071/wamenpar-tinjau-kesiapan-fasilitas-setu-babakan-jelang-liburan'),
  a(D,'Amankan Nataru 2026, Kapolda Jatim Harap Kecelakaan dan Kriminalitas Turun','https://news.detik.com/berita/d-8803572/amankan-nataru-2026-kapolda-jatim-harap-kecelakaan-dan-kriminalitas-turun'),
  a(R,'1,5 Juta Kendaraan Diprediksi Lintasi Tol Cipali, Waspadai Puncak Arus Mudik dan Balik','https://rejabar.republika.co.id/berita/tq8teh282/15-juta-kendaraan-diprediksi-lintasi-tol-cipali-waspadai-puncak-arus-mudik-dan-balik'),
  a(R,'Langkah Polisi Antisipasi Parkir Liar dan Getok Parkir di Kawasan Wisata Lembang Saat Nataru','https://rejabar.republika.co.id/berita/tq8uem282/langkah-polisi-antisipasi-parkir-liar-dan-getok-parkir-di-kawasan-wisata-lembang-saat-nataru'),
  a(R,'Geliat Mudik Natal Mulai Terlihat di Pelabuhan Manado','https://visual.republika.co.id/berita/tq8vpf375/geliat-mudik-natal-mulai-terlihat-di-pelabuhan-manado'),
  a(L,'Skema Pengaturan Kendaraan ke Pelabuhan Merak Saat Musim Liburan',L6+'regional/read/8356803/skema-pengaturan-kendaraan-ke-pelabuhan-merak-saat-musim-liburan'),
  a(L,'Antisipasi Kemacetan, Polisi Siapkan 13 Buffer Zone Menuju Ketapang',L6+'news/read/8356303/antisipasi-kemacetan-polisi-siapkan-13-buffer-zone-menuju-ketapang'),
  a(B,'Perjalanan Libur Nataru Warga Jabar Diproyeksi Anjlok 44%','https://bandung.bisnis.com/read/20261218/549/2030079/perjalanan-libur-nataru-warga-jabar-diproyeksi-anjlok-44'),
  a(KU,'Foto: Tol Yogyakarta-Bawen Seksi 6 Dibuka Gratis Selama Libur Nataru 2026',KUM+'dzaki-fadilah-1769404930948412040/foto-tol-yogyakarta-bawen-seksi-6-dibuka-gratis-selama-libur-nataru-2026-28n0xnB27lj'),
  a(KU,'Andre Rosiade Pastikan BIM Siap Hadapi Nataru, Puji Hasil Renovasi Terminal Lebih Bagus dari Soetta',KUM+'tim-kumparan/andre-rosiade-pastikan-bim-siap-hadapi-nataru-puji-hasil-renovasi-terminal-lebih-bagus-dari-soetta-28mwwSO6F9k'),
  a(C,'BMKG Ingatkan Siaga Cuaca Ekstrem Saat Nataru, Pengusaha Bilang Begini',CNB+'news/20261218151358-4-795429/bmkg-ingatkan-siaga-cuaca-ekstrem-saat-nataru-pengusaha-bilang-begini'),
  a(T,'Konsumsi Bensin Natal dan Tahun Baru Bakal Naik 4 Persen',TMP+'ekonomi/konsumsi-bensin-natal-dan-tahun-baru-bakal-naik-4-persen-2310890')])

topic('ihsg','IHSG melonjak 2,57% ke 5.191 dan putus tren turun lima hari','id','ekonomi','ekonomi',['ekonomi'],
 ['Bursa Efek Indonesia','IHSG'],
 'IHSG berbalik naik 2,57% ke level 5.191 pada Jumat setelah sepekan melemah, didorong lonjakan saham bank besar seperti BBCA dan BBRI, meski asing masih mencatat jual bersih sekitar Rp315 miliar.',
 [a(KT,'IHSG Melonjak 2,57% ke 5.191, Cek Saham yang Banyak Diborong Asing di Akhir Pekan','https://investasi.kontan.co.id/news/ihsg-melonak-257-ke-5191-cek-saham-yang-banyak-diborong-asing-di-akhir-pekan'),
  a(KT,'IHSG Menguat 2,57%, Ini Proyeksi dan Rekomendasi Saham Pekan Depan','https://investasi.kontan.co.id/news/ihsg-menguat-257-ini-proyeksi-dan-rekomendasi-saham-pekan-depan'),
  a(KT,'Asing Net Sell Rp 315 M Saat IHSG Hijau, Cek Saham yang Banyak Dijual, Jumat (18/12)','https://investasi.kontan.co.id/news/asing-net-sell-rp-315-m-saat-ihsg-hijau-cek-saham-yang-banyak-dijual-jumat-1812'),
  a(B,'IHSG Dibuka Menguat, Saham Big Caps BBCA & BMRI Cs Kompak Hijau','https://market.bisnis.com/read/20261218/7/2030637/ihsg-dibuka-menguat-saham-big-caps-bbca-bmri-cs-kompak-hijau'),
  a(B,'IHSG Rentan Turun di Bawah Level 5.000, Cek Saham ANTM–DEWA','https://market.bisnis.com/read/20261218/7/2030618/ihsg-rentan-turun-di-bawah-level-5000-cek-saham-antm-dewa'),
  a(B,'IHSG Ditutup Menguat ke 5.114, Saham BBCA dan BBRI Melonjak Lebih dari 6%','https://market.bisnis.com/read/20261218/7/2030740/ihsg-ditutup-menguat-ke-5114-saham-bbca-dan-bbri-melonjak-lebih-dari-6'),
  a(KD,'Usai Sepekan Melemah, IHSG Naik 2,57% (Jumat, 18 Desember 2026)','https://databoks.katadata.co.id/pasar/statistik/6b24fe02168d3/usai-sepekan-melemah-ihsg-naik-257-jumat-18-desember-2026'),
  a(CN,'IHSG Meroket 2,57 Persen ke Level 5.191 Akhir Pekan Ini',CNI+'ekonomi/20261218163424-92-1440570/ihsg-meroket-257-persen-ke-level-5191-akhir-pekan-ini'),
  a(C,'IHSG Ditutup Menguat 2,57% ke Level 5.191',CNB+'market/20261218162102-17-795456/ihsg-ditutup-menguat-257-ke-level-5191'),
  a(D,'IHSG Lompat 2% Siang Ini','https://finance.detik.com/bursa-dan-valas/d-8803552/ihsg-lompat-2-siang-ini'),
  a(L,'IHSG Hari Ini Melompat 1% ke 5.112, Saham FILM Melonjak 18,18%',L6+'bisnis/read/8356349/ihsg-hari-ini-melompat-1-ke-5112-saham-film-melonjak-1818'),
  a(L,'IHSG Sesi Pertama Melonjak 2% ke 5.167, Analis Ungkap Pemicunya',L6+'bisnis/read/8356481/ihsg-sesi-pertama-melonjak-2-ke-5167-analis-ungkap-pemicunya'),
  a(K,'Transaksi Saham Seret, Dana Asing Kabur Rp 132,9 Triliun, Bagaimana Nasib IHSG 2027?',KOMM+'094558726/transaksi-saham-seret-dana-asing-kabur-rp-1329-triliun-bagaimana-nasib-ihsg')])

topic('enji','Pemilik showroom tewas tertembak di rumah Enji, putra eks Kapolri','id','hukum','umum',[],
 ['Enji Baskoro','Polda Metro Jaya'],
 'Seorang pemilik showroom mobil ditemukan tewas tertembak di rumah Henry Baskoro Hendarso alias Enji, putra mantan Kapolri, di Depok. Polisi memeriksa enam saksi dan Puslabfor menemukan proyektil sekitar 20 meter dari TKP, sementara ayah korban meragukan dugaan bunuh diri.',
 [a(K,'Kronologi Bos Showroom Tewas di Rumah Enji Anak Eks Kapolri Bambang Hendarso','https://megapolitan.kompas.com/read/2026/12/18/17131291/kronologi-bos-showroom-tewas-di-rumah-enji-anak-eks-kapolri-bambang'),
  a(L,'Pemilik Showroom Tewas di Rumah Enji, Ayah Tak Yakin Anaknya Tembak Diri Sendiri','https://liputan6.com/news/read/8356818/pemilik-showroom-tewas-di-rumah-enji-ayah-tak-yakin-anaknya-tembak-diri-sendiri'),
  a(KU,'Foto: Olah TKP Kasus Penembakan Pengusaha Showroom di Rumah Enji, Depok',KUM+'magang-foto/foto-olah-tkp-kasus-penembakan-pengusaha-showroom-di-rumah-enji-depok-28mwlQ2gbrz'),
  a(KD,'Pria Tewas di Rumah Putra Eks Kapolri, Polisi Periksa Enam Saksi',KDA+'berita/nasional/6b252d520c684/pria-tewas-di-rumah-putra-eks-kapolri-polisi-periksa-enam-saksi'),
  a(CN,'Puslabfor Temukan Proyektil 20 Meter dari Lokasi TKP di Rumah Enji',CNI+'nasional/20261218195951-12-1440671/puslabfor-temukan-proyektil-20-meter-dari-lokasi-tkp-di-rumah-enji'),
  a(CN,'Polisi Ungkap Kronologi Kematian Bos Showroom di Rumah Enji Baskoro',CNI+'nasional/20261218155113-12-1440544/polisi-ungkap-kronologi-kematian-bos-showroom-di-rumah-enji-baskoro'),
  a(T,'Pemilik Showroom Mobil Tewas di Rumah Anak Eks Pejabat Polri',TMP+'hukum/pemilik-showroom-mobil-tewas-di-rumah-anak-eks-pejabat-polri-2310862'),
  a(TI,'Profil Henry Baskoro Hendarso Alias Enji & Rekam Jejaknya',TIR+'profil-henry-baskoro-hendarso-alias-enji-rekam-jejaknya-ieZu')])

topic('emas','Harga emas Antam naik Rp15.000 menjadi Rp2,473 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam'],
 'Harga emas batangan Antam naik Rp15.000 menjadi Rp2.473.000 per gram setelah sehari sebelumnya anjlok, sementara harga emas dunia bergerak di bawah bayang-bayang ekspektasi kenaikan bunga The Fed.',
 [a(K,'Harga Emas Antam Hari Ini 18 Desember 2026 Naik Rp 15.000, Ini Rinciannya',KOMM+'130354226/harga-emas-antam-hari-ini-18-desember-2026-naik-rp-15000-ini-rinciannya'),
  a(K,'Update Harga Emas Hari Ini di Pegadaian, Galeri 24 dan UBS Naik',KOMM+'152321526/update-harga-emas-hari-ini-di-pegadaian-galeri-24-dan-ubs-naik'),
  a(TI,'Kemarin Anjlok, Harga Emas Antam Hari Ini Naik Jadi Rp2.473.000',TIR+'kemarin-anjlok-harga-emas-antam-hari-ini-naik-jadi-rp2473000-ieXU'),
  a(CN,'Harga Emas Antam Naik Rp15 Ribu Jadi Rp2,473 Juta per Gram Hari Ini',CNI+'ekonomi/20261218093139-92-1440326/harga-emas-antam-naik-rp15-ribu-jadi-rp2473-juta-per-gram-hari-ini'),
  a(KD,'Harga Emas Antam Hari Ini 18 Desember 2026 Naik Rp 15.000 Jadi Rp 2.473.000',KDA+'finansial/keuangan/6b24f14c12d95/harga-emas-antam-hari-ini-18-desember-2026-naik-rp-15000-jadi-rp-2473000'),
  a(C,'Harga Emas Dunia Bangkit, Tapi Pesta Bisa Bubar Gara-Gara The Fed',CNB+'research/20261218062530-128-795232/harga-emas-dunia-bangkit-tapi-pesta-bisa-bubar-gara-gara-the-fed'),
  a(C,'Harga Jual Emas Antam Logam Mulia Hari Ini Melonjak, Jadi Berapa?',CNB+'research/20261218084844-128-795266/harga-jual-emas-antam-logam-mulia-hari-ini-melonjak-jadi-berapa'),
  a(C,'Harga Emas Galeri 24, UBS, Antam & Antam Retro Hari Ini Turun Semua',CNB+'research/20261218070927-128-795238/harga-emas-galeri-24-ubs-antam-antam-retro-hari-ini-turun-semua'),
  a(L,'Harga Emas Antam 18 Desember 2026 Melambung Rp 15.000, Cek Rincian di Sini',L6+'bisnis/read/8356319/harga-emas-antam-18-desember-2026-melambung-rp-15000-cek-rincian-di-sini'),
  a(L,'Intip Harga Emas 24 Karat Hari Ini di Antam, Pegadaian hingga Hartadinata',L6+'bisnis/read/8356580/intip-harga-emas-24-karat-hari-ini-di-antam-pegadaian-hingga-hartadinata'),
  a(KT,'Harga Emas Spot Makin Memudar Setelah Ekspektasi Kenaikan Lagi Bunga The Fed Menguat','https://internasional.kontan.co.id/news/harga-emas-spot-makin-memudar-setelah-ekspektasi-kenaikan-lagi-bunga-the-fed-menguat')])

topic('rupiah','Rupiah menguat ke Rp18.413 per dolar AS di akhir pekan','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank Indonesia','rupiah'],
 'Rupiah spot menguat 0,19% ke Rp18.413 per dolar AS pada Jumat seiring melemahnya indeks dolar. Pemerintah, lewat Wamenko Dradjad Wibowo, meminta masyarakat tidak mempercayai ramalan rupiah akan menembus Rp25.000.',
 [a(KT,'Rupiah Spot Menguat 0,19% ke Rp 18.413 per Dolar AS pada Jumat (18/12)','https://investasi.kontan.co.id/news/rupiah-spot-menguat-019-ke-rp-18413-per-dolar-as-pada-jumat-1812'),
  a(CN,'Rupiah Gagah ke Rp18.413 per Dolar AS Akhir Pekan Ini',CNI+'ekonomi/20261218154428-78-1440539/rupiah-gagah-ke-rp18413-per-dolar-as-akhir-pekan-ini'),
  a(CN,'Wamenko Dradjad Minta Warga Tak Telan Ramalan Rupiah Bakal Rp25 Ribu',CNI+'ekonomi/20261218170641-532-1440591/wamenko-dradjad-minta-warga-tak-telan-ramalan-rupiah-bakal-rp25-ribu'),
  a(C,'Rupiah Dibuka ke Level Rp18.435 per Dolar AS',CNB+'market/20261218090550-17-795285/rupiah-dibuka-ke-level-rp18435-per-dolar-as'),
  a(C,'Rupiah Sore Ini Menguat 0,14% ke Rp18.395 per Dolar AS',CNB+'market/20261218150508-17-795425/rupiah-sore-ini-menguat-014-ke-rp18395-per-dolar-as'),
  a(L,'Indeks Dolar AS Tertekan, Rupiah Menguat ke 18.413',L6+'bisnis/read/8356783/indeks-dolar-as-tertekan-rupiah-menguat-ke-18413'),
  a(TI,'Kurs Rupiah Hari Ini Dibuka Menguat Rp18.239 per Dolar AS',TIR+'kurs-rupiah-hari-ini-18-desember-2026-dibuka-menguat-rp18239-per-dolar-as-ieXX')])

topic('bbm','Bahlil jamin harga BBM subsidi tak naik hingga 31 Desember, 2027 "dipikir lagi"','id','energi','energi',['energi','ekonomi','politik'],
 ['Bahlil Lahadalia','Kementerian ESDM','Pertamina'],
 'Menteri ESDM Bahlil Lahadalia memastikan harga BBM subsidi tidak naik sampai 31 Desember 2026, namun menyebut kebijakan untuk 2027 akan dipertimbangkan lagi karena beban subsidi energi naik hingga 100 persen.',
 [a(K,'Bahlil Buka Suara soal Isu Kenaikan Harga BBM Subsidi Tahun Depan','https://money.kompas.com/read/2026/12/18/160205126/bahlil-buka-suara-soal-isu-kenaikan-harga-bbm-subsidi-tahun-depan'),
  a(KU,'Bahlil Jamin Harga BBM Tak Naik sampai 31 Desember 2026: 1 Januari 2027 Kita Pikir Lagi',KUM+'moh-fajri/bahlil-jamin-harga-bbm-tak-naik-sampai-31-desember-2026-1-januari-2027-kita-pikir-lagi-28mwyE03cN9'),
  POPULER_KU,
  a(R,'Bahlil Ungkap Beban Subsidi Energi Naik 100 Persen, Harga BBM Bakal Naik?','https://ekonomi.republika.co.id/berita/tq8g7r490/bahlil-ungkap-beban-subsidi-energi-naik-100-persen-harga-bbm-bakal-naik'),
  a(CN,'Bahlil Pastikan Harga BBM Subsidi Tak Naik Sampai 31 Desember 2026',CNI+'ekonomi/20261218205331-85-1440696/bahlil-pastikan-harga-bbm-subsidi-tak-naik-sampai-31-desember-2026'),
  a(T,'Kata Bahlil soal Harga BBM Bersubsidi pada 2027',TMP+'ekonomi/kata-bahlil-soal-harga-bbm-bersubsidi-pada-2027-2310858')])

topic('papua','Wapres Amran pimpin rapat lanjutan penanganan Papua dan laporkan ke Presiden','id','politik','politik',['politik'],
 ['Amran Sulaiman','Papua'],
 'Wakil Presiden Amran Sulaiman kembali menggelar rapat pagi soal Papua, menyoroti pengangguran dan potensi kopi hingga sagu, lalu melaporkan perkembangannya kepada Presiden. Kementerian PU melibatkan warga lokal dalam pemulihan infrastruktur Wamena.',
 [a(K,'Wapres Amran Kembali Rapat Pagi soal Papua, Datang Sejak Subuh',KOM+'07580711/wapres-amran-kembali-rapat-pagi-soal-papua-datang-sejak-subuh'),
  a(K,'Soroti Pengangguran Papua, Wapres Amran Minta Potensi Kopi hingga Sagu Dikembangkan',KOM+'19511921/soroti-pengangguran-papua-wapres-amran-minta-potensi-kopi-hingga-sagu'),
  a(A,'Wapres laporkan perkembangan penanganan Papua kepada Presiden Prabowo',ANT+'5928023/wapres-laporkan-perkembangan-penanganan-papua-kepada-presiden-prabowo'),
  a(L,'Wapres Amran Gelar Rapat Lanjutan soal Papua, Ini Fokusnya',L6+'news/read/8356323/wapres-amran-gelar-rapat-lanjutan-soal-papua-ini-fokusnya'),
  a(CN,'Menteri PU Libatkan Warga Lokal dalam Pemulihan Infrastruktur Wamena',CNI+'nasional/20261218174017-25-1440612/menteri-pu-libatkan-warga-lokal-dalam-pemulihan-infrastruktur-wamena')])

topic('mbg','BGN klaim keracunan MBG turun, singgung dapur di ruko dan dugaan sabotase','id','politik','politik',['politik','ekonomi'],
 ['Badan Gizi Nasional','MBG'],
 'Kepala Badan Gizi Nasional menyatakan kasus keracunan Makan Bergizi Gratis menurun berkat pengawasan, sambil mengungkap temuan dapur MBG di ruko bersebelahan kandang hewan dan dugaan sabotase yang diserahkan ke polisi. Penyaluran MBG baru dilanjutkan 6 Januari 2027 setelah libur sekolah.',
 [a(K,'Kepala BGN Ungkap Ada Temuan Dapur MBG di Ruko: Di Sebelahnya Ada Kandang Hewan',KOM+'16052381/kepala-bgn-ungkap-ada-temuan-dapur-mbg-di-ruko-di-sebelahnya-ada-kandang'),
  a(C,'Bos BGN Sudaryono Pamer Kasus Keracunan MBG Turun, Ini Datanya',CNB+'news/20261218160209-4-795446/bos-bgn-sudaryono-pamer-kasus-keracunan-mbg-turun-ini-datanya'),
  a(KD,'Kepala BGN Singgung Dugaan Sabotase Dapur MBG, Serahkan ke Kepolisian',KDA+'berita/nasional/6b2505195efc0/kepala-bgn-singgung-dugaan-sabotase-dapur-mbg-serahkan-ke-kepolisian'),
  a(R,'BGN: Keracunan MBG Minim Karena Pengawasan dan Kedisiplinan Meningkat',RN+'tq8yhi393/bgn-keracunan-mbg-minim-karena-pengawasan-dan-kedisiplinan-meningkat'),
  a(D,'Libur Sekolah, MBG Baru Disalurkan Lagi 6 Januari 2027','https://finance.detik.com/berita-ekonomi-bisnis/d-8803820/libur-sekolah-mbg-baru-disalurkan-lagi-6-januari-2027')])

topic('ratas','Pulang dari KTT G20, Prabowo langsung gelar rapat terbatas di Lanud Halim','id','politik','politik',['politik'],
 ['Prabowo Subianto','Amran Sulaiman','G20'],
 'Presiden Prabowo Subianto tiba di Tanah Air sepulang dari KTT G20 Miami dan langsung memimpin rapat terbatas bersama Wapres Amran di Lanud Halim Perdanakusuma.',
 [a(A,'Prabowo langsung pimpin rapat terbatas di Halim sepulang dari KTT G20','https://sumbar.antaranews.com/berita/796274/prabowo-langsung-pimpin-rapat-terbatas-di-halim-sepulang-dari-ktt-g20'),
  a(R,'Baru Mendarat, Prabowo Langsung Ratas Bersama Amran di Lanud Halim',RN+'tq8mzn484/baru-mendarat-prabowo-langsung-ratas-bersama-amran-di-lanud-halim'),
  a(CN,'Prabowo Tiba di Indonesia Usai Hadiri KTT G20 Miami',CNI+'nasional/20261218181727-20-1440633/prabowo-tiba-di-indonesia-usai-hadiri-ktt-g20-miami'),
  a(L,'Pulang dari KTT G20, Prabowo Langsung Gelar Rapat Terbatas di Halim','https://berita.liputan6.com/politik/read/8356759/pulang-dari-ktt-g20-prabowo-langsung-gelar-rapat-terbatas-di-halim')])

topic('bulog','Bulog pastikan stok beras aman hingga 2027 dan harga pangan stabil jelang Nataru','id','ekonomi','ekonomi',['ekonomi'],
 ['Perum Bulog'],
 'Direktur Utama Bulog meninjau Gudang Sangiang dan pasar, memastikan cadangan beras pemerintah aman hingga pertengahan 2027 dan harga pangan stabil jelang Nataru; Bulog juga siap menyerap 4,4 juta ton beras petani pada 2027.',
 [a(TI,'Dirut BULOG Cek Gudang Sangiang, Stok Beras Aman hingga 2027',TIR+'dirut-bulog-cek-gudang-sangiang-stok-beras-aman-hingga-2027-ieYz'),
  a(D,'Dirut BULOG Tinjau Gudang Sangiang, Stok CBP Aman hingga Pertengahan 2027','https://finance.detik.com/berita-ekonomi-bisnis/d-8803589/dirut-bulog-tinjau-gudang-sangiang-stok-cbp-aman-hingga-pertengahan-2027'),
  a(KD,'Dirut BULOG Tinjau Gudang Sangiang, Stok CBP Aman hingga Pertengahan 2027',KDA+'berita/nasional/6b24c9f9d4eec/dirut-bulog-tinjau-gudang-sangiang-stok-cbp-aman-hingga-pertengahan-2027'),
  a(KD,'Dirut BULOG Sidak Pasar Anyar, Harga Pangan Terpantau Stabil Jelang Nataru',KDA+'berita/nasional/6b24d57857f6e/dirut-bulog-sidak-pasar-anyar-harga-pangan-terpantau-stabil-jelang-nataru'),
  a(T,'Bulog Siap Serap 4,4 Juta Ton Beras dari Petani pada 2027',TMP+'ekonomi/bulog-siap-serap-4-4-juta-ton-beras-dari-petani-pada-2027-2310847')])

topic('angkutanbarang','Pembatasan angkutan barang Nataru berlaku, sopir truk dan 72 asosiasi protes','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Kemenhub','Apindo'],
 'Pembatasan operasional angkutan barang selama Nataru mulai berlaku dan memicu protes sopir truk; Apindo bersama 72 asosiasi mendesak evaluasi, sementara Kemenhub menanggapi permintaan relaksasi.',
 [a(D,'Operasi Angkutan Barang Mulai Dibatasi Hari Ini, Sopir Truk Protes','https://finance.detik.com/infrastruktur/d-8803605/operasi-angkutan-barang-mulai-dibatasi-hari-ini-sopir-truk-protes'),
  a(KD,'APINDO dan 72 Asosiasi Desak Evaluasi Pembatasan Angkutan Barang Selama Nataru',KDA+'berita/industri/6b252fefd81bb/apindo-dan-72-asosiasi-desak-evaluasi-pembatasan-angkutan-barang-selama-nataru'),
  a(CN,'Kemenhub Respons Pengusaha soal Relaksasi Angkutan Barang saat Nataru',CNI+'ekonomi/20261218180354-532-1440634/kemenhub-respons-pengusaha-soal-relaksasi-angkutan-barang-saat-nataru')])

topic('cpns','Pelamar CPNS 2026 tembus 2,19 juta jelang penutupan, polemik prodi serumpun','id','politik','umum',[],
 ['CPNS 2026','BKN'],
 'Jumlah pelamar CPNS 2026 menembus 2,19 juta orang tiga hari sebelum pendaftaran ditutup, sementara polemik perbedaan nama program studi serumpun dalam seleksi ikut disorot.',
 [a(D,'Pelamar CPNS 2026 Tembus 2 Juta Orang, Ini 5 Instansi Paling Sepi Peminat','https://www.detik.com/edu/detikpedia/d-8803537/pelamar-cpns-2026-tembus-2-juta-orang-ini-5-instansi-paling-sepi-peminat'),
  a(D,'Pelamar CPNS 2026-2027 Tembus 2,19 Juta, Ini Rincian 23 Instansi','https://www.detik.com/sumut/berita/d-8803803/update-pelamar-cpns-2026-2027-tembus-2-19-juta-ini-rincian-23-instansi'),
  a(C,'3 Hari Lagi Penutupan Makin Ramai, Pelamar CPNS 2026 Tembus 2,19 Juta!',CNB+'news/20261218111630-4-795331/3-hari-lagi-penutupan-makin-ramai-pelamar-cpns-2026-tembus-219-juta'),
  a(T,'Solusi Perbedaan Nama Program Studi dalam Seleksi CPNS 2026',TMP+'politik/solusi-kampus-perbedaan-nama-program-studi-serumpun-dalam-seleksi-cpns-2026-2310773'),
  a(T,'Polemik Program Studi Serumpun dalam Penerimaan CPNS',TMP+'politik/polemik-program-studi-serumpun-penerimaan-cpns-2026-2310772')])

topic('gempantt','Gempa M6,8 guncang perairan Sabu Raijua NTT, terasa hingga Bali','id','sosial','umum',[],
 ['BMKG','NTT'],
 'Gempa bermagnitudo 6,8 mengguncang perairan Nusa Tenggara Timur dengan pusat sekitar 102 km dari Sabu Raijua dan getarannya terasa hingga Bali.',
 [a(C,'Breaking! Gempa Besar M6,8 Hantam NTT',CNB+'news/20261218145843-4-795420/breaking-gempa-besar-m68-hantam-ntt'),
  a(D,'Gempa M 6,8 Guncang Sabu Raijua NTT, Terasa Sampai Bali','https://www.detik.com/bali/nusra/d-8803775/gempa-m-6-8-guncang-sabu-raijua-ntt-terasa-sampai-bali'),
  a(K,'Gempa M 6,8 Guncang Perairan NTT, Berpusat 102 Km dari Saburaijua','https://regional.kompas.com/read/2026/12/18/141713378/gempa-m-68-guncang-perairan-ntt-berpusat-102-km-dari-saburaijua')])

topic('banjirsumbar','Banjir meluas di Sumatra Barat: ratusan dievakuasi, satu warga meninggal','id','sosial','umum',[],
 ['BPBD Sumbar','Sumatra Barat'],
 'Banjir melanda sejumlah daerah di Sumatra Barat; 579 warga dievakuasi, satu orang meninggal, dan ribuan lainnya mengungsi. Mendagri menyebut 21 sabo dam dibangun di Tanah Datar untuk melindungi warga dari banjir bandang.',
 [a(CN,'Banjir Menerjang Sumbar: 579 Dievakuasi, 1 Orang Meninggal',CNI+'nasional/20261218083220-20-1440291/banjir-menerjang-sumbar-579-dievakuasi-1-orang-meninggal'),
  a(KU,'Foto: Banjir Meluas di Sumbar, Ribuan Warga Terpaksa Mengungsi',KUM+'magang-foto/foto-banjir-meluas-di-sumbar-ribuan-warga-terpaksa-mengungsi-28myIxTjOmJ'),
  a(D,'Mendagri: 21 Sabo Dam Dibangun di Tanah Datar, Lindungi Warga dari Banjir Bandang','https://news.detik.com/berita/d-8804598/mendagri-21-sabo-dam-dibangun-di-tanah-datar-lindungi-warga-dari-banjir-bandang')])

topic('sampah','Pemerintah bentuk satgas percepatan pengolahan sampah di 100 daerah','id','politik','umum',[],
 ['Zulkifli Hasan','Kemenko Pangan'],
 'Pemerintah membentuk satgas percepatan pengolahan sampah dengan 100 daerah percontohan dan mendorong pengelolaan sampah produk serta kemasan secara kolektif; sejumlah menteri dan Kepala BRIN membahasnya di kantor Menko Zulkifli Hasan.',
 [a(L,'Satgas Percepatan Pengolahan Sampah Dibentuk, 100 Daerah Jadi Proyek Percontohan',L6+'bisnis/read/8356865/satgas-percepatan-pengolahan-sampah-dibentuk-100-daerah-jadi-proyek-percontohan'),
  a(C,'Menteri Trenggono-Kepala BRIN Merapat di Kantor Zulhas, Bahas Sampah',CNB+'news/20261218143954-4-795413/menteri-trenggono-kepala-brin-merapat-di-kantor-zulhas-bahas-sampah'),
  a(KD,'Pemerintah Dorong Pengelolaan Sampah Produk & Kemasan Dilakukan Secara Kolektif',KDA+'berita/nasional/6b25114a860f2/pemerintah-dorong-pengelolaan-sampah-produk-kemasan-dilakukan-secara-kolektif')])

topic('bursaasia','Saham AI kembali diburu: Nvidia melonjak, bursa Asia menguat','world','ekonomi','ekonomi',['ekonomi'],
 ['Nvidia'],
 'Investor kembali memburu saham kecerdasan buatan sehingga Nvidia melonjak hampir 12 persen, mengangkat saham teknologi dan sebagian bursa Asia, termasuk Nikkei.',
 [a(K,'Investor Kembali Berburu Saham AI, Nvidia Melonjak Hampir 12 Persen',KOMM+'101116926/investor-kembali-berburu-saham-ai-nvidia-melonjak-hampir-12-persen'),
  a(NK,'Asian shares gain after Nvidia powers rise in US tech stocks','https://asia.nikkei.com/business/markets/asian-shares-gain-after-nvidia-powers-rise-in-us-tech-stocks'),
  a(C,'Saham-Saham Teknologi Jadi Sorotan, Bursa Asia Bergerak Bervariatif',CNB+'market/20261218083122-17-795259/saham-saham-teknologi-jadi-sorotan-bursa-asia-bergerak-bervariatif'),
  a(L,'Bursa Saham Asia Bervariasi, Nikkei Melonjak 0,87%',L6+'bisnis/read/8356340/bursa-saham-asia-bervariasi-nikkei-melonjak-087')])

topic('realmadrid','Real Madrid kalahkan Real Avila 3-1, melaju ke 16 besar Copa del Rey','world','olahraga','umum',[],
 ['Real Madrid'],
 'Real Madrid menang 3-1 atas Real Avila dengan salah satu gol dicetak Vinicius Jr. dan melaju ke babak 16 besar Copa del Rey.',
 [a(B,'Real Madrid Libas Real Avila 3-1, Los Blancos Melaju ke 16 Besar Copa del Rey','https://bola.bisnis.com/read/20261218/396/2030644/real-madrid-libas-real-avila-3-1-los-blancos-melaju-ke-16-besar-copa-del-rey'),
  a(D,'Real Avila Vs Madrid: Los Blancos Menang 3-1','https://sport.detik.com/sepakbola/liga-spanyol/d-8803110/real-avila-vs-madrid-los-blancos-menang-3-1'),
  a(CN,'Hasil Copa del Rey: Vinicius Jr. Cetak Gol, Real Madrid Menang',CNI+'olahraga/20261218045427-142-1440255/hasil-copa-del-rey-vinicius-jr-cetak-gol-real-madrid-menang')])

topic('prajurit','Viral puluhan prajurit TNI AD tolak penugasan ke Papua','id','politik','politik',['politik'],
 ['TNI AD','Papua','Amran Sulaiman'],
 'Video puluhan prajurit TNI AD yang menolak ditugaskan ke Papua viral; Pangdam dan TNI AD menyebutnya aksi spontanitas, sementara Wapres Amran menyatakan memantau isu tersebut.',
 [a(T,'Viral Prajurit Tolak Tugas ke Papua, TNI AD: Spontanitas',TMP+'politik/viral-prajurit-tolak-tugas-ke-papua-tni-ad-spontanitas-2310821'),
  a(T,'Kata Amran soal Prajurit TNI Protes Penugasan di Papua',TMP+'politik/kata-amran-soal-prajurit-tni-protes-penugasan-di-papua-2310840'),
  a(R,'Puluhan Prajurit TNI AD Tolak Ditugaskan ke Papua, Pangdam: Aksi Spontanitas',RN+'tq8ntz484/puluhan-prajurit-tni-ad-tolak-ditugaskan-ke-papua-pangdam-aksi-spontanitas'),
  a(R,'Amran Pantau Isu Viral Sejumlah Prajurit TNI AD Tolak Penugasan ke Papua',RN+'tq88yd409/amran-pantau-isu-viral-sejumlah-prajurit-tni-ad-tolak-penugasan-ke-papua')])

topic('makar','Kombes FH jadi tersangka ke-10 kasus makar, Polri sita lima senjata api','id','hukum','politik',['politik'],
 ['Polri','kasus makar'],
 'Polri menetapkan perwira berinisial Kombes FH sebagai tersangka kesepuluh kasus makar dan menyita lima senjata api darinya; grup "Garda Melati" dalam kasus ini disebut hanya beranggotakan enam orang.',
 [a(A,'Polri sita lima senjata api dari Kombes FH dalam kasus makar',ANT+'5928245/polri-sita-lima-senjata-api-dari-kombes-fh-dalam-kasus-makar'),
  a(A,'Polri: Grup "Garda Melati" di kasus makar hanya berisi enam orang',ANT+'5928164/polri-grup-garda-melati-di-kasus-makar-hanya-berisi-enam-orang'),
  a(R,'Perwira Polisi FH Jadi Tersangka ke-10 Kasus Makar',RN+'tq8y75393/perwira-polisi-fh-jadi-tersangka-ke10-kasus-makar')])

topic('ieucepa','Parlemen Eropa restui IEU-CEPA, berlaku mulai 1 Januari 2027','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['IEU-CEPA','Uni Eropa'],
 'Parlemen Eropa menyetujui ratifikasi perjanjian dagang Indonesia–Uni Eropa (IEU-CEPA) yang berlaku 1 Januari 2027; prosesnya disebut rekor enam pekan, meski eksportir masih menghadapi hambatan non-tarif.',
 [a(KT,'Parlemen Eropa Restui Ratifikasi IEU-CEPA, Perjanjian Berlaku Mulai 1 Januari 2027','https://nasional.kontan.co.id/news/parlemen-eropa-restui-ratifikasi-ieu-cepa-perjanjian-berlaku-mulai-1-januari-2027'),
  a(KT,'IEU-CEPA Bakal Berlaku, Eksportir RI Masih Harus Hadapi Hambatan Non-Tarif di Eropa','https://industri.kontan.co.id/news/ieu-cepa-bakal-berlaku-eksportir-ri-masih-harus-hadapi-hambatan-non-tarif-di-eropa'),
  a(L,'Hanya Enam Pekan, Ratifikasi Perjanjian Dagang Indonesia-Eropa Pecahkan Rekor',L6+'bisnis/read/8356842/hanya-enam-pekan-ratifikasi-perjanjian-dagang-indonesia-eropa-pecahkan-rekor'),
  a(L,'Barang Modal dari Eropa Makin Murah Mulai 2027','https://liputan6.com/bisnis/read/8356872/barang-modal-dari-eropa-makin-murah-mulai-2027')])

topic('supra','OJK sanksi dan BEI hentikan perdagangan Supra Sekuritas terkait saham DSSA','id','ekonomi','ekonomi',['ekonomi'],
 ['OJK','Bursa Efek Indonesia','Supra Sekuritas'],
 'OJK menjatuhkan sanksi administratif kepada Supra Sekuritas atas transaksi saham DSSA, dan BEI menghentikan sementara aktivitas perdagangan perusahaan efek itu mulai 18 Desember.',
 [a(KT,'OJK Jatuhkan Sanksi Administratif ke Supra Sekuritas atas Transaksi Saham DSSA','https://keuangan.kontan.co.id/news/ojk-jatuhkan-sanksi-administratif-ke-supra-sekuritas-atas-transaksi-saham-dssa'),
  a(L,'BEI Setop Perdagangan Supra Sekuritas Indonesia Mulai 18 Desember 2026',L6+'bisnis/read/8356824/bei-setop-perdagangan-supra-sekuritas-indonesia-mulai-18-desember-2026')])

topic('unsoed','KPK limpahkan tersangka korupsi penerimaan mahasiswa Unsoed, raup Rp21 miliar','id','hukum','umum',[],
 ['KPK','Unsoed'],
 'KPK melimpahkan enam tersangka korupsi penerimaan mahasiswa baru Universitas Jenderal Soedirman ke jaksa; mantan rektor dan kawan-kawan diduga meraup Rp21 miliar.',
 [a(K,'KPK: Eks Rekor Unsoed Dkk Raup Rp 21 Miliar dari Korupsi Penerimaan Mahasiswa Baru',KOM+'20061011/kpk-eks-rekor-unsoed-dkk-raup-rp-21-miliar-dari-korupsi-penerimaan-mahasiswa'),
  a(TI,'Penyidik KPK Limpahkan 6 Tersangka Korupsi PMB Unsoed ke Jaksa',TIR+'penyidik-kpk-limpahkan-6-tersangka-korupsi-pmb-unsoed-ke-jaksa-ieZK')])

topic('semeru','Banjir lahar Gunung Semeru terjang lereng, getaran terekam lebih dari 3 jam','id','sosial','umum',[],
 ['Gunung Semeru'],
 'Banjir lahar Gunung Semeru menerjang daerah aliran sungai di lereng, dengan getaran yang terekam lebih dari tiga jam.',
 [a(A,'Getaran banjir lahar Gunung Semeru terekam 3 jam lebih',ANT+'5928080/getaran-banjir-lahar-gunung-semeru-terekam-3-jam-lebih'),
  a(C,'Detik-Detik Banjir Lahar Gunung Semeru, Bak Air Bah Sapu DAS di Lereng',CNB+'news/20261218171941-7-795481/detik-detik-banjir-lahar-gunung-semeru-bak-air-bah-sapu-das-di-lereng')])

topic('pajak','Kejar setoran: DJP perlu tambahan Rp209 triliun di pengujung 2026','id','ekonomi','ekonomi',['ekonomi'],
 ['Ditjen Pajak'],
 'Ditjen Pajak optimistis mengejar kekurangan setoran Rp209 triliun menjelang tutup tahun, yang berarti penerimaan harus melonjak sekitar 26 persen pada Desember.',
 [a(C,'Jelang Tutup Tahun, DJP Pede Kejar Kekurangan Setoran Pajak Rp209 T',CNB+'news/20261218180339-4-795503/jelang-tutup-tahun-djp-pede-kejar-kekurangan-setoran-pajak-rp209-t'),
  a(R,'Target Pajak 2026 Butuh Lonjakan 26 Persen di Pengujung Desember','https://ekonomi.republika.co.id/berita/tq81md475/target-pajak-2026-butuh-lonjakan-26-persen-di-pengujung-desember')])

topic('odol','Kemenhub kaji tarif batas bawah logistik, Zero ODOL berlaku 2027','id','ekonomi','ekonomi',['ekonomi'],
 ['Kemenhub','ODOL'],
 'Kementerian Perhubungan mengkaji tarif batas angkutan logistik untuk mencegah truk kelebihan muatan menjelang penerapan Zero ODOL pada 2027.',
 [a(CN,'Cegah Truk Obesitas, Kemenhub Kaji Tarif Batas Angkutan Logistik',CNI+'ekonomi/20261218172045-92-1440605/cegah-truk-obesitas-kemenhub-kaji-tarif-batas-angkutan-logistik'),
  a(KU,'Menhub Kaji Tarif Batas Bawah Logistik, Zero ODOL Berlaku 2027',KUM+'ave-gunanto/menhub-kaji-tarif-batas-bawah-logistik-zero-odol-berlaku-2027-28mxYDf5cg8')])

topic('wisman','Kemenpar bidik 19,1 juta wisman dan devisa US$28,6 miliar pada 2027','id','ekonomi','ekonomi',['ekonomi'],
 ['Kemenpar'],
 'Kementerian Pariwisata menargetkan 19,1 juta kunjungan wisatawan mancanegara dengan devisa US$28,6 miliar pada 2027.',
 [a(A,'Kemenpar bidik devisa USD28,6 miliar dari 19,1 juta wisman pada 2027','https://www.antaranews.com/video/5927351/kemenpar-bidik-devisa-usd286-miliar-dari-191-juta-wisman-pada-2027'),
  POPULER_KU])

topic('persik','Persik Kediri tundukkan Java United 2-1','id','olahraga','umum',[],
 ['Persik Kediri'],
 'Persik Kediri mengalahkan Java United 2-1.',
 [a(A,'Persik Kediri tundukkan Java United 2-1',ANT+'5928056/persik-kediri-tundukkan-java-united-2-1'),
  a(D,'Link Live Streaming Persik Kediri Vs Java United, Klik di Sini!','https://www.detik.com/jatim/sepakbola/d-8803746/link-live-streaming-persik-kediri-vs-java-united-klik-di-sini')])

topic('hormuz','Delapan kapal tanker diserang di Selat Hormuz, harga minyak bergejolak','world','energi','energi',['energi','ekonomi'],
 ['Iran','Selat Hormuz'],
 'Al Jazeera melaporkan delapan kapal tanker terkena serangan di Selat Hormuz dalam sehari, termasuk ledakan tanker yang diklaim IRGC. Harga minyak dunia sempat turun tipis ke US$89,54 per barel setelah melonjak dua hari.',
 [a(AJ,'Iran war live: IRGC says tanker explodes in Hormuz, Houthis attack Jazan','https://www.aljazeera.com/news/liveblog/2026/12/18/iran-war-live-eight-oil-tankers-hit-in-hormuz-in-record-single-day-toll'),
  a(TI,'Harga Minyak Dunia Turun ke US$89,54/Barel usai Melonjak 2 Hari',TIR+'harga-minyak-dunia-turun-ke-us8954barel-usai-melonjak-2-hari-ieX5')])

topic('krimea','Ukraina serang jembatan Krimea jelang gencatan senjata','world','geopolitik','umum',[],
 ['Ukraina','Rusia'],
 'Ukraina menyerang jembatan utama yang menghubungkan Rusia dengan Krimea; Rusia kemudian menyatakan kereta api kembali melintas.',
 [a(AJ,'Ukraine strikes key bridge that connects Russia with Crimea','https://www.aljazeera.com/news/2026/12/18/ukraine-strikes-key-bridge-that-connects-russia-with-crimea'),
  a(BL,'Russia Says Trains on Crimean Bridge Resume After Attack','https://www.bloomberg.com/news/articles/2026-12-18/ukraine-hits-russian-bridge-to-occupied-crimea-before-ceasefire')])

radar = [
 {"o":"Bisnis Indonesia","t":"52 Kapal Pertamina Akan Dialihkan ke Holding Pelayaran Arnantara","u":"https://ekonomi.bisnis.com/read/20261218/98/2030690/52-kapal-pertamina-akan-dialihkan-ke-holding-pelayaran-arnantara"},
 {"o":"Tempo","t":"Pertamina Jawa Bagian Tengah Siagakan 1.062 Agen Elpiji","u":TMP+"ekonomi/pertamina-jawa-bagian-tengah-siagakan-1-062-agen-elpiji-2310906"},
]

outlets = old['outlets']
GEN = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak tersedia); diganti dua pencarian khusus situs per tanggal 18 Des tanpa kata kunci topik ("berita 18 Desember 2026" dan "Jumat (18/12/2026)")'
vias = {k:(GEN, False, False) for k in ['antara','detik','cnbc','liputan6','cnn','kumparan','katadata','republika']}
vias.update({
 'kompas':(GEN.replace('Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak tersedia); diganti dua','Dua'),False,False),
 'tempo':('Dua pencarian khusus situs per tanggal 18 Des tanpa kata kunci topik; tanggal artikel tidak tercantum di URL',False,False),
 'tirto':('Pencarian khusus situs per tanggal 18 Des tanpa kata kunci topik (pencarian kedua hanya menghasilkan halaman jadwal salat)',False,False),
 'kontan':('Pencarian khusus situs per tanggal 18 Des tanpa kata kunci topik; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':('Pencarian khusus situs per tanggal 18 Des tanpa kata kunci topik; URL bertanggal 20261218',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti pencarian khusus situs per tanggal 18 Des (URL bertanggal 2026/12/18)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti pencarian khusus situs per tanggal 18 Des (URL bertanggal 2026-12-18)',False,False),
 'nikkei':('Pencarian khusus situs per tanggal 18 Des; judul tanpa tanggal di URL',False,False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian',False,True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian',False,True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian',False,True),
})
for k,(via,pop,failed) in vias.items():
    o = outlets[k]; o['via']=via; o['popular']=pop
    if failed: o['failed']=True
    else: o.pop('failed',None)
name = {k:v['name'] for k,v in outlets.items()}
popularLists = []
nPop = len(popularLists)

for t in T_:
    os_ = sorted({x['o'] for x in t['articles']})
    t['nOutlets']=len(os_); t['nArticles']=len(t['articles'])
    t['nPopular']=len({x['o'] for x in t['articles'] if x['pop']})
    t['outletList']=sorted(name[o] for o in os_)
    assert t['nOutlets']>=2, t['id']
    assert len({x['u'] for x in t['articles']})==len(t['articles']), t['id']
mo = max(t['nOutlets'] for t in T_); ma = max(t['nArticles'] for t in T_)
for t in T_:
    s=t['nOutlets']/mo; v=t['nArticles']/ma; p=(t['nPopular']/nPop) if nPop else 0.0
    tot=0.60*s+0.25*v+0.15*p
    t['score']={"sebaran":round(s,3),"volume":round(v,3),"populer":round(p,3),"total":round(tot,3)}
    t['w']=round(1+9*tot,1)
T_.sort(key=lambda t:(-t['score']['total'],t['id']))
nodes=[{k:t[k] for k in ['id','label','scope','cat','group','focus','entities','summary','nOutlets','nArticles','nPopular','outletList','articles','score','w']} for t in T_]

links=[]; pairs=set()
for x,y in itertools.combinations(T_,2):
    n=len({q['u'] for q in x['articles']} & {q['u'] for q in y['articles']})
    if n:
        links.append([x['id'],y['id'],min(3,1+n),f'{n} artikel membahas keduanya','co']); pairs.add(frozenset((x['id'],y['id'])))
for x,y in itertools.combinations(T_,2):
    if frozenset((x['id'],y['id'])) in pairs: continue
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia',)]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={x['u'] for t in T_ for x in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.413","unit":"/US$","change":"+0,19%","dir":"up","note":"Penutupan Jumat 18 Des, menguat dari Rp18.448 seiring melemahnya indeks dolar AS (Kontan; juga CNN Indonesia, Liputan6, Antara)","src":"https://investasi.kontan.co.id/news/rupiah-spot-menguat-019-ke-rp-18413-per-dolar-as-pada-jumat-1812"},
 {"label":"IHSG","value":"5.191","unit":"","change":"+2,57%","dir":"up","note":"Penutupan Jumat 18 Des, memutus pelemahan lima hari beruntun; asing masih jual bersih Rp315 miliar (CNBC Indonesia, Kontan, CNN Indonesia)","src":"https://www.cnbcindonesia.com/market/20261218162102-17-795456/ihsg-ditutup-menguat-257-ke-level-5191"},
 {"label":"Brent","value":"US$89,54","unit":"/barel","change":"−0,13%","dir":"down","note":"Harga perdagangan Jumat 18 Des, turun tipis dari penutupan US$89,66 sehari sebelumnya setelah reli dua hari (Tirto). Angka penutupan resmi Jumat belum terbaca saat pengambilan; Kontan melaporkan harga minyak tergelincir","src":"https://tirto.id/harga-minyak-dunia-turun-ke-us8954barel-usai-melonjak-2-hari-ieX5"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%); tidak ada RDG baru dalam jendela ini. Kontan masih merujuk BI-Rate 6,25%","src":"https://investasi.kontan.co.id/news/bi-rate-sentuh-625-begini-risikonya-bagi-pasar-sbn-dan-saham-pada-2027"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 (10 judul) + 10 pencarian putaran 2 yang berisi berita (10 judul)
headlinesRead = 16*10 + 10*10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-19T06:15:00+07:00",
 "updatedLabel":"Sabtu, 19 Desember 2026 · 06.15 WIB",
 "window":"Jendela berita: 18 Des 2026 00.00 – 19 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-18T00:00:00+07:00","end":"2026-12-19T05:30:00+07:00","researched":"19 Desember 2026, 05.25–06.15 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 16 media yang dikumpulkan dengan cara yang sama untuk semua media, bukan dari topik yang dipilih lebih dulu. Hari ini halaman indeks tidak dapat dibuka, sehingga judul diambil dari pencarian khusus situs per tanggal. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
