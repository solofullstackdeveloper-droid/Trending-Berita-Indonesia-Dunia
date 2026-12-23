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
KUM='https://kumparan.com/'
L6='https://www.liputan6.com/'
AJZ='https://www.aljazeera.com/news/2026/12/23/'

# Artikel yang judulnya jelas membahas dua topik (dipakai di keduanya -> kaitan "co")
bl_brief = a(BL,'Stocks Steady Ahead of PCE; Trump Says No Immediate Plans to Strike Iran','https://www.bloomberg.com/news/videos/2026-12-23/bloomberg-brief-12-23-2026-video')

topic('akadrumah','Prabowo hadiri akad massal 71 ribu KPR rumah subsidi di Malang dan minta tim perumahan belajar ke India hingga China','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Prabowo Subianto','Maruarar Sirait','BRI'],
 'Presiden Prabowo meresmikan akad massal sekitar 71 ribu KPR rumah subsidi di Malang, dengan BRI menyalurkan kredit program perumahan. Dalam acara itu Prabowo meminta tim perumahan, termasuk Menteri PKP Maruarar dan AHY, belajar dari India, China dan Vietnam untuk mengejar target jutaan rumah subsidi.',
 [a(K,'Momen Prabowo Rayakan Ulang Tahun Maruarar saat Acara KPR Subsidi di Malang','https://surabaya.kompas.com/read/2026/12/23/155219778/momen-prabowo-rayakan-ulang-tahun-maruarar-saat-acara-kpr-subsidi-di-malang'),
  a(B,'Prabowo Minta Tim Perumahan Belajar ke India hingga China, Bidik 4 Juta Rumah Subsidi','https://ekonomi.bisnis.com/read/20261223/47/2031775/prabowo-minta-tim-perumahan-belajar-ke-india-hingga-china-bidik-4-juta-rumah-subsidi'),
  a(B,'Menteri PKP Sebut Bakal Genjot Penyaluran Rusun Subsidi 2027','https://ekonomi.bisnis.com/read/20261223/47/2031744/menteri-pkp-sebut-bakal-genjot-penyaluran-rusun-subsidi-2027'),
  a(B,'BRI (BBRI) Salurkan Kredit Program Perumahan Rp1 Triliun kepada 4.265 Debitur','https://finansial.bisnis.com/read/20261223/90/2031787/bri-bbri-salurkan-kredit-program-perumahan-rp1-triliun-kepada-4265-debitur'),
  a(B,'Maruarar dan AHY Bakal Studi Banding Rumah Subsidi ke Cina dan India','https://ekonomi.bisnis.com/read/20261223/47/2031807/maruarar-dan-ahy-bakal-studi-banding-rumah-subsidi-ke-cina-dan-india'),
  a(B,'Prabowo Hadiri Akad Massal 71.000 KPR Subsidi di Malang','https://foto.bisnis.com/view/20261223/2031875/prabowo-hadiri-akad-massal-71000-kpr-subsidi-di-malang'),
  a(L,'Mendagri Hadiri Peresmian Akad Massal Rumah Subsidi oleh Presiden Prabowo','https://berita.liputan6.com/peristiwa/read/8359392/mendagri-hadiri-peresmian-akad-massal-rumah-subsidi-oleh-presiden-prabowo'),
  a(KD,'Prabowo Minta Menteri Belajar Bangun Rumah ke India hingga Vietnam','https://katadata.co.id/berita/nasional/6b2b8d31a7e2c/prabowo-minta-menteri-belajar-bangun-rumah-ke-india-hingga-vietnam'),
  a(C,'Prabowo Resmikan Akad Massal 71.000 Rumah Subsidi-KUR Rp 1 T di Malang',CNB+'news/20261223130803-4-796750/prabowo-resmikan-akad-massal-71000-rumah-subsidi-kur-rp-1-t-di-malang'),
  a(CN,'Prabowo Hadiri Akad 71 Ribu Rumah Subsidi, BRI Kucurkan KPP Rp1 T',CNI+'ekonomi/20261223140631-625-1442270/prabowo-hadiri-akad-71-ribu-rumah-subsidi-bri-kucurkan-kpp-rp1-t'),
  a(CN,'Prabowo Resmikan Akad Massal 71.080 Unit Rumah Subsidi di Malang',CNI+'ekonomi/20261223132818-532-1442252/prabowo-resmikan-akad-massal-71080-unit-rumah-subsidi-di-malang'),
  a(KU,'Presiden Prabowo Hadiri Akad Massal 71 Ribu Rumah Subsidi, BRI Salurkan KPP Terbesar Rp 14,18 T',KUM+'kumparanstudio/presiden-prabowo-hadiri-akad-massal-71-ribu-rumah-subsidi-bri-salurkan-kpp-terbesar-rp-14-18-t-28otqMIUlSb'),
  a(KU,'Populer: Danantara Pangkas Anak Usaha Pertamina; BRI Salurkan KPP Rp 14,18 T',KUM+'tim-kumparan/populer-danantara-pangkas-anak-usaha-pertamina-bri-salurkan-kpp-rp-14-18-t-28oxyYTHL7x')])

topic('ihsg','IHSG ditutup menguat tipis ke 5.189 jelang libur Natal setelah sempat melonjak ke 5.225–5.233','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI','Libur Natal'],
 'IHSG dibuka melonjak hingga sekitar 5.225–5.233 pada Rabu, tetapi penguatan menyusut dan indeks ditutup naik tipis 0,05% ke 5.189 menjelang libur panjang Natal. Saham perbankan besar dan TLKM menopang, sementara investor asing tercatat beli bersih.',
 [a(C,'Mau Libur Natal, IHSG Ditutup Menguat 0,05% ke Level 5.189,2',CNB+'market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892'),
  a(KT,'Asing Net Buy Saat IHSG Naik ke 5.189, Cek Saham yang Banyak Diborong, Rabu (23/12)','https://investasi.kontan.co.id/news/asing-net-buy-saat-ihsg-naik-ke-5189-cek-saham-yang-banyak-diborong-rabu-2312'),
  a(B,'Gerak IHSG Terbatas Jelang Libur Natal, Simak Rekomendasi Saham Konglomerat','https://market.bisnis.com/read/20261223/7/2031654/gerak-ihsg-terbatas-jelang-libur-natal-simak-rekomendasi-saham-konglomerat'),
  a(B,'IHSG Ditutup Menguat Ditopang Laju BBRI & TLKM Cs','https://market.bisnis.com/read/20261223/7/2031824/ihsg-ditutup-menguat-ditopang-laju-bbri-tlkm-cs'),
  a(B,'IHSG Dibuka Meluncur ke Zona Hijau, Naik 0,75% ke Level 5.225','https://market.bisnis.com/read/20261223/7/2031698/ihsg-dibuka-meluncur-ke-zona-hijau-naik-075-ke-level-5225'),
  a(B,'Proyeksi IHSG Berpeluang ke 5.344, Cek Saham LSIP, MEDC, Hingga TPIA','https://market.bisnis.com/read/20261223/7/2031653/proyeksi-ihsg-berpeluang-ke-5344-cek-saham-lsip-medc-hingga-tpia'),
  a(KD,'Jelang Libur Natal, IHSG Ditutup Menguat Tipis ke 5.189 (Rabu, 23 Desember 2026)','https://databoks.katadata.co.id/pasar/statistik/6b2b964e85f52/jelang-libur-natal-ihsg-ditutup-menguat-tipis-ke-5189-rabu-23-desember-2026'),
  a(KD,'IHSG Diprediksi Konsolidasi Menjelang Libur Natal, Cek Saham GJTL, ARTO, CDIA','https://katadata.co.id/finansial/bursa/6b2b066d5a74d/ihsg-diprediksi-konsolidasi-menjelang-libur-natal-cek-saham-gjtl-arto-cdia'),
  a(KD,'7 Sektor Saham Turun, Infrastruktur Paling Bawah (Rabu, 23 Desember 2026)','https://databoks.katadata.co.id/pasar/statistik/6b2b9a5120c56/7-sektor-saham-turun-infrastruktur-paling-bawah-rabu-23-desember-2026'),
  a(K,'IHSG Dibuka Menguat Jelang Libur Natal, Sempat Sentuh Level 5.233','https://money.kompas.com/read/2026/12/23/093542726/ihsg-dibuka-menguat-jelang-libur-natal-sempat-sentuh-level-5233'),
  a(L,'IHSG Hari Ini Menguat ke 5.189 Jelang Libur Natal 2026',L6+'bisnis/read/8359335/ihsg-hari-ini-menguat-ke-5189-jelang-libur-natal-2026'),
  a(L,'IHSG Berbalik Arah Menghijau ke 5.225, Mayoritas Sektor Saham Melesat',L6+'bisnis/read/8358950/ihsg-berbalik-arah-menghijau-ke-5225-mayoritas-sektor-saham-melesat'),
  a(CN,'IHSG Menguat ke 5.189 Sambut Libur Panjang Natal',CNI+'ekonomi/20261223162709-92-1442394/ihsg-menguat-ke-5189-sambut-libur-panjang-natal')])

topic('mudiknataru','Arus mudik Natal: ratusan ribu kendaraan tinggalkan Jakarta, penumpang bus dan kereta melonjak, penyeberangan Merak padat','id','sosial','umum',[],
 ['Nataru','Jakarta'],
 'Menjelang Natal, lebih dari 800 ribu kendaraan tercatat meninggalkan Jakarta dan puncak arus diperkirakan terjadi Rabu. Penumpang bus di Kampung Rambutan dan kereta di Pasar Senen melonjak, contraflow diberlakukan di Tol Cikampek, sementara jadwal penyeberangan Merak–Bakauheni sempat kacau.',
 [a(CN,'Puncak Mudik Natal, 205 Ribu Kendaraan Diprediksi Keluar Jakarta',CNI+'nasional/20261223154951-20-1442362/puncak-mudik-natal-205-ribu-kendaraan-diprediksi-keluar-jakarta'),
  a(CN,'829.908 Kendaraan Tinggalkan Jakarta Jelang Libur Natal 2026',CNI+'nasional/20261223160207-20-1442365/829908-kendaraan-tinggalkan-jakarta-jelang-libur-natal-2026'),
  a(KU,'829 Ribu Kendaraan Keluar Jakarta Jelang Natal, Puncak Arus Diprediksi Hari Ini',KUM+'muhammad-lutfan-darmawan/829-ribu-kendaraan-keluar-jakarta-jelang-natal-puncak-arus-diprediksi-hari-ini-28ozMKvWiWC'),
  a(KU,'Berbondong-bondong Tinggalkan Jakarta saat Libur Nataru',KUM+'tim-kumparan/berbondong-bondong-tinggalkan-jakarta-saat-libur-nataru-28p8EqF0KKU'),
  a(K,'Jadwal Contraflow Tol Cikampek 23 Desember 2026, Berlaku Pukul 06.00 WIB','https://otomotif.kompas.com/read/2026/12/23/064200815/jadwal-contraflow-tol-cikampek-23-desember-2026-berlaku-pukul-06.00-wib'),
  a(R,'Arus Mudik Nataru, Penumpang Bus di Terminal Kampung Rambutan Meningkat Dua Kali Lipat','https://visual.republika.co.id/berita/tqi6ki375/arus-mudik-nataru-penumpang-bus-di-terminal-kampung-rambutan-meningkat-dua-kali-lipat'),
  a(KD,'[Foto] Masuki Libur Nataru, Penumpang Kereta di Stasiun Pasar Senen Meningkat','https://katadata.co.id/foto/6b2b95139e267/foto-masuki-libur-nataru-penumpang-kereta-di-stasiun-pasar-senen-meningkat'),
  a(L,'Terungkap Penyebab Kacaunya Jadwal Penyeberangan Bakauheni-Merak',L6+'regional/read/8359380/terungkap-penyebab-kacaunya-jadwal-penyeberangan-bakauheni-merak'),
  a(TI,'Cek Aturan Penyeberangan Merak dan Ketapang Selama Nataru 2027','https://tirto.id/cek-aturan-penyeberangan-merak-dan-ketapang-selama-nataru-2027-ie6Z')])

topic('tka','Hasil TKA SMA/SMK 2026 diumumkan; Kemendikdasmen temukan 12 pelanggaran berat','id','sosial','umum',[],
 ['Kemendikdasmen','TKA'],
 'Kemendikdasmen membuka pengumuman hasil Tes Kemampuan Akademik (TKA) jenjang SMA/MA/SMK mulai Rabu sore, dan media ramai menerbitkan panduan cara mengecek nilai. Kementerian juga melaporkan menemukan 12 pelanggaran berat selama pelaksanaan tes.',
 [a(A,'Kemendikdasmen temukan 12 pelanggaran berat dalam TKA SMA/MA/SMK 2026',ANT+'5934623/kemendikdasmen-temukan-12-pelanggaran-berat-dalam-tka-sma-ma-smk-2026'),
  a(D,'Hari Ini Pengumuman TKA SMA/SMK 2026, Klik Link pengumumantka.kemendikdasmen.go.id','https://www.detik.com/edu/sekolah/d-8810215/hari-ini-pengumuman-tka-sma-smk-2026-klik-link-pengumumantka-kemendikdasmen-go-id'),
  a(D,'Link Pengumuman Hasil TKA SMA/SMK 2026, Cek Nilai di Sini','https://www.detik.com/jabar/berita/d-8810324/link-pengumuman-hasil-tka-sma-smk-2026-cek-nilai-di-sini'),
  a(D,'Tampilan Pengumuman Hasil TKA SMA/SMK 2026, Bisa Diakses mulai Jam 3 Sore','https://www.detik.com/edu/detikpedia/d-8810448/tampilan-pengumuman-hasil-tka-sma-smk-2026-bisa-diakses-mulai-jam-3-sore'),
  a(C,'Link Pengumuman Hasil TKA SMA/SMK 2026 Dibuka Hari ini','https://cnbcindonesia.com/tech/20261223094643-37-796633/link-pengumuman-hasil-tka-sma-smk-2026-dibuka-hari-ini'),
  a(KT,'Panduan Cek Pengumuman Hasil TKA Kemendikdasmen 2026 lewat Link Resmi','https://regional.kontan.co.id/news/panduan-cek-pengumuman-hasil-tka-kemendikdasmen-2026-lewat-link-resmi'),
  a(KD,'Pengumuman TKA SMA 2026 Hari Ini: Link, Jadwal dan Cara Mengeceknya','https://katadata.co.id/lifestyle/varia/6b2b264217493/pengumuman-tka-sma-2026-hari-ini-link-jadwal-dan-cara-mengeceknya'),
  a(KU,'Hasil TKA 2026 Bisa Diakses Siswa Mulai Pukul 15.00 Hari Ini, Ini Cara Ceknya',KUM+'kumparannews/hasil-tka-2026-bisa-diakses-siswa-mulai-pukul-15-00-hari-ini-ini-cara-ceknya-28os4uft5Qy')])

topic('pengamanannataru','Operasi Lilin 2026 dimulai: Polri kerahkan 145.841 personel gabungan amankan Natal dan Tahun Baru','id','sosial','umum',['politik'],
 ['Polri','Nataru','Operasi Lilin'],
 'Polri resmi memulai Operasi Lilin 2026 dengan 145.841 personel gabungan untuk mengamankan Natal dan Tahun Baru hingga 3 Januari 2027. Pemerintah daerah, termasuk Pemprov DKI, ikut menyiapkan pengamanan terpadu dan pos-pos pengamanan.',
 [a(KU,'Korlantas Mulai Operasi Lilin Hari Ini, Pengamanan Nataru Berlangsung hingga 3 Januari 2027',KUM+'ahmad-romadoni/korlantas-mulai-operasi-lilin-hari-ini-pengamanan-nataru-berlangsung-hingga-3-januari-2027-28oz0bg686U'),
  a(L,'Operasi Lilin 2026 Dimulai, 145.841 Personel Gabungan Dikerahkan',L6+'news/read/8359311/operasi-lilin-2026-dimulai-145841-personel-gabungan-dikerahkan'),
  a(TI,'Polri Kerahkan 145.841 Personel Gabungan Amankan Nataru 2026','https://tirto.id/polri-kerahkan-145841-personel-gabungan-amankan-natal-2026-tahun-baru-2027-ie4g'),
  a(D,'Pemprov DKI Jakarta Siapkan Pengamanan Terpadu Natal dan Tahun Baru 2026/2027','https://news.detik.com/berita/d-8811584/pemprov-dki-jakarta-siapkan-pengamanan-terpadu-natal-dan-tahun-baru-2026-2027'),
  a(A,'Kapolres cek kesiapan Pos Pengamanan di Pulau Pramuka',ANT+'5934959/kapolres-cek-kesiapan-pos-pengamanan-di-pulau-pramuka')])

topic('rupiah','Rupiah tertahan di kisaran Rp18.400-an per dolar AS jelang libur','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','Bank Indonesia'],
 'Rupiah dibuka di sekitar Rp18.428 dan ditutup di Rp18.420 per dolar AS, masih tertekan bersama ringgit ketika yuan dan yen menguat. Sebagian media menyoroti cadangan devisa sebagai bantalan stabilisasi.',
 [a(C,'Nilai Tukar Rupiah Ditutup Rp18.420 per Dolar AS',CNB+'market/20261223150209-17-796821/nilai-tukar-rupiah-ditutup-rp18420-per-dolar-as'),
  a(C,'Mata Uang Asia Hari ini: Yuan-Yen Melesat, Rupiah - Ringgit Melemah',CNB+'research/20261223092722-128-796622/mata-uang-asia-hari-ini-yuan-yen-melesat-rupiah--ringgit-melemah'),
  a(B,'Nilai Tukar Rupiah terhadap Dolar AS Hari Ini, Rabu 23 Desember 2026','https://market.bisnis.com/read/20261223/93/2031664/nilai-tukar-rupiah-terhadap-dolar-as-hari-ini-rabu-23-desember-2026'),
  a(KD,'Rupiah Dibuka 18.428 per US$, Investor Hati-hati Jelang Libur Tahun Baru','https://katadata.co.id/berita/nasional/6b2b36efd66f5/rupiah-dibuka-18428-per-us-investor-hati-hati-jelang-libur-tahun-baru'),
  a(R,'Rupiah Tertekan di Rp 18.400-an, Cadangan Devisa Disorot','https://ekonomi.republika.co.id/berita/tqhpl4423/rupiah-tertekan-di-rp-18400an-cadangan-devisa-disorot')])

topic('emas','Harga emas Antam dan Pegadaian turun lagi, buyback ikut melemah','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Emas'],
 'Harga emas batangan Antam kembali turun sekitar Rp8.000–10.000 per gram ke kisaran Rp2,43 juta, diikuti emas Galeri24 di Pegadaian dan harga buyback. Harga emas dunia juga tertekan setelah koreksi tajam sebelumnya.',
 [a(C,'Harga Buyback Emas Antam Turun Rp10.000 Hari Ini, 23 Desember 2026',CNB+'research/20261223090813-128-796615/harga-buyback-emas-antam-turun-rp10000-hari-ini-23-desember-2026'),
  a(C,'Harga Emas Dunia Hari Ini 23 Desember: Bisa Bangkit Usai Babak Belur?',CNB+'research/20261223062233-128-796555/harga-emas-dunia-hari-ini-23-desember-bisa-bangkit-usai-babak-belur'),
  a(CN,'Harga Emas Antam Turun Lagi, Hari Ini Dibanderol Rp2,430 Juta per Gram',CNI+'ekonomi/20261223092304-92-1442113/harga-emas-antam-turun-lagi-hari-ini-dibanderol-rp2430-juta-per-gram'),
  a(K,'Harga Emas Antam Hari Ini 23 Desember 2026, Cek Daftar Terbarunya','https://money.kompas.com/read/2026/12/23/095317726/harga-emas-antam-hari-ini-23-desember-2026-cek-daftar-terbarunya'),
  a(L,'Harga Emas Pegadaian 23 Desember 2026: Galeri24 dan Antam Kompak Tergelincir',L6+'bisnis/read/8358986/harga-emas-pegadaian-23-desember-2026-galeri24-dan-antam-kompak-tergelincir'),
  a(L,'Harga Emas 24 Karat Hari Ini 23 Desember 2026: Antam Turun, UBS Stabil',L6+'bisnis/read/8359104/harga-emas-24-karat-hari-ini-23-desember-2026-antam-turun-ubs-stabil'),
  a(L,'Harga Emas Antam 23 Desember 2026 Turun Rp 8.000, Cek Daftarnya di Sini',L6+'bisnis/read/8358920/harga-emas-antam-23-desember-2026-turun-rp-8000-cek-daftarnya-di-sini')])

topic('iran','Perang Iran: empat tanker terbakar di Selat Hormuz, harga minyak bergejolak; Trump sebut belum berencana menyerang Iran','world','geopolitik','energi',['energi','politik'],
 ['Iran','Israel','Selat Hormuz','Donald Trump','Gadi Eisenkot'],
 'Empat kapal tanker dilaporkan terbakar di Selat Hormuz dan serangan menyasar Sanaa, Yaman, sehingga harga minyak sempat melonjak sekitar 3%. Trump kemudian menyatakan tidak ada rencana segera menyerang Iran, sementara di Israel muncul perselisihan internal soal serangan ke Iran.',
 [a(C,'Hormuz Membara! 4 Kapal Tanker Terbakar, Harga Minyak Mengamuk 3%',CNB+'research/20261223081141-128-796577/hormuz-membara-4-kapal-tanker-terbakar-harga-minyak-mengamuk-3'),
  a(AJ,'Iran war live: Strikes target Yemen’s Sanaa as tankers burn in Hormuz','https://www.aljazeera.com/news/liveblog/2026/12/23/iran-war-live-irgc-says-four-iranians-killed-in-iraq-attack-vows-response'),
  bl_brief,
  a(R,'Memanas, Israel Ribut Sendiri Soal Serangan ke Iran, Eisenkot Perintahkan Netanyahu Dipanggil','https://news.republika.co.id/berita/tqi2yk320/memanas-israel-ribut-sendiri-soal-serangan-ke-iran-eisenkot-perintahkan-netanyahu-dipanggil')])

topic('superleague','Super League: Persib ditahan Bhayangkara FC 0-0, Madura United imbang dengan Persita','id','olahraga','umum',[],
 ['Persib','Super League'],
 'Persib Bandung gagal menang dan bermain imbang tanpa gol melawan Bhayangkara FC, sehingga tidak bisa menggeser Persija dari puncak klasemen. Di laga lain, Madura United menahan Persita Tangerang 1-1.',
 [a(K,'Klasemen Super League 2026-2027 Usai Hasil Persib Vs Bhayangkara FC 0-0','https://bola.kompas.com/read/2026/12/23/21153218/klasemen-super-league-2026-2027-usai-hasil-persib-vs-bhayangkara-fc-0-0'),
  a(K,'Link Live Streaming Persib Vs Bhayangkara FC di Super League 2026-2027','https://bola.kompas.com/read/2026/12/23/17300048/link-live-streaming-persib-vs-bhayangkara-fc-di-super-league-2026-2027'),
  a(CN,'Hasil Super League: Alot, Persib Ditahan Bhayangkara FC 0-0',CNI+'olahraga/20261223203105-142-1442484/hasil-super-league-alot-persib-ditahan-bhayangkara-fc-0-0'),
  a(D,'Jadwal Persib Vs Bhayangkara FC Hari Ini, Tayang di TV Mana? Cek Info Lengkapnya','https://www.detik.com/jabar/sepakbola/d-8810772/jadwal-persib-vs-bhayangkara-fc-hari-ini-tayang-di-tv-mana-cek-info-lengkapnya'),
  a(A,'Persib vs Bhayangkara FC hari ini, Jadwal dan kick-off!','https://jabar.antaranews.com/berita/726383/persib-vs-bhayangkara-fc-hari-ini-jadwal-dan-kick-off'),
  a(A,'Madura United tahan imbang Persita Tangerang 1-1',ANT+'5934779/madura-united-tahan-imbang-persita-tangerang-1-1')])

topic('energinataru','Kesiapan energi selama Nataru: Pertamina pantau SPBU dan distribusi BBM, PLN proyeksikan beban puncak 44 ribu MW','id','energi','energi',['energi'],
 ['Pertamina','PLN','Nataru'],
 'Pertamina memperkuat kesiapan distribusi BBM dan komisaris utamanya meninjau SPBU untuk memastikan layanan selama libur Natal dan Tahun Baru. PLN memproyeksikan beban puncak listrik saat Natal sekitar 44 ribu MW dan menyiapkan ratusan SPKLU seiring lonjakan transaksi kendaraan listrik.',
 [a(C,'Pantau SPBU, Komut Pertamina Pastikan Keandalan Layanan Selama Nataru',CNB+'news/20261223214954-4-796955/pantau-spbu-komut-pertamina-pastikan-keandalan-layanan-selama-nataru'),
  a(KT,'Jelang Nataru, Pertamina Perkuat Kesiapan Distribusi dan Pelayanan Energi','https://industri.kontan.co.id/news/jelang-nataru-pertamina-perkuat-kesiapan-distribusi-dan-pelayanan-energi'),
  a(KT,'Transaksi SPKLU di Jawa Barat Melonjak 341%, PLN Siapkan 717 Unit SPKLU saat Nataru','https://industri.kontan.co.id/news/transaksi-spklu-di-jawa-barat-melonjak-341-pln-siapkan-717-unit-spklu-saat-nataru'),
  a(A,'PLN proyeksikan beban puncak kelistrikan saat Natal 44 ribu MW',ANT+'5934899/pln-proyeksikan-beban-puncak-kelistrikan-saat-natal-44-ribu-mw')])

topic('inflasias','Inflasi AS November melandai, Wall Street melemah dan peluang kenaikan bunga The Fed menguat','world','ekonomi','ekonomi',['ekonomi'],
 ['The Fed','Amerika Serikat','Wall Street'],
 'Data inflasi AS November menunjukkan perlambatan, tetapi pasar tetap memperhitungkan peluang The Fed menaikkan suku bunga. Wall Street melemah setelah rilis data, sementara bursa Asia bergerak beragam dan investor menanti data PCE.',
 [a(KT,'Inflasi AS Melandai pada November 2026, Peluang The Fed Naikkan Suku Bunga Menguat','https://internasional.kontan.co.id/news/inflasi-as-melandai-pada-november-2026-peluang-the-fed-naikkan-suku-bunga-menguat'),
  a(KT,'Wall Street Melemah Pasca Rilis Data Inflasi, Kekhawatiran AI Masih Membayangi','https://investasi.kontan.co.id/news/wall-street-melemah-pasca-rilis-data-inflasi-kekhawatiran-ai-masih-membayangi'),
  a(C,'Bursa Asia Bergerak Beda Arah, Investor Cermati Data Inflasi AS',CNB+'market/20261223083208-17-796587/bursa-asia-bergerak-beda-arah-investor-cermati-data-inflasi-as'),
  bl_brief])

topic('steven','Polisi simpulkan pengusaha showroom Steven meninggal karena bunuh diri di rumah Enji','id','sosial','umum',[],
 ['Polda Metro Jaya','Steven','Enji'],
 'Polda Metro Jaya menyimpulkan kematian pengusaha showroom mobil Steven di rumah Enji sebagai bunuh diri, berdasarkan hasil forensik dan penelusuran jejak digital korban. Media juga memuat kesaksian sopir ambulans yang diminta membawa jenazah.',
 [a(L,'Cerita Sopir Ambulans Diminta Enji Bawa Jenazah Bos Showroom',L6+'regional/read/8359417/cerita-sopir-ambulans-diminta-enji-bawa-jenazah-bos-showroom'),
  a(L,'Polisi Ungkap Kondisi Jenazah Bos Showroom di Rumah Enji',L6+'news/read/8359486/polisi-ungkap-kondisi-jenazah-bos-showroom-di-rumah-enji'),
  a(L,'Dokter Forensik Beberkan Sebab Kematian Bos Showroom Mobil di Rumah Enji',L6+'news/read/8359481/dokter-forensik-beberkan-sebab-kematian-bos-showroom-mobil-di-rumah-enji'),
  a(KU,'Polda Metro Jaya Sebut Steven Bunuh Diri di Rumah Enji',KUM+'kumparannews/polda-metro-jaya-sebut-steven-bunuh-diri-di-rumah-enji-28ozlctSxXI'),
  a(KU,"Polisi: Steven Sempat Tanya ChatGPT 'Tembak di Pelipis Sakit Sebelum Mati?'",KUM+'kumparannews/polisi-steven-sempat-tanya-chatgpt-tembak-di-pelipis-sakit-sebelum-mati-28p0ym0eE7i'),
  a(T,'Polisi: Pengusaha Showroom, SS, Tembak Diri Sendiri','https://www.tempo.co/hukum/polisi-pengusaha-showroom-ss-tembak-diri-sendiri-2311762')])

topic('jalurpenyelamat','Tembok jalur penyelamat Kalijambe, Purworejo, roboh dan timbun warga; dua orang tewas','id','sosial','umum',[],
 ['Purworejo','PUPR Jateng'],
 'Tembok jalur penyelamat di Kalijambe, Purworejo, ambrol dan menimbun penjual es teh serta warga di sekitarnya; dua orang dilaporkan meninggal. Dinas PUPR Jawa Tengah menyebut pekerjaan perbaikan ditargetkan selesai dalam dua hari.',
 [a(K,'Jalur Penyelamat Kalijambe Roboh dan Timbun Penjual Es Teh, PUPR Jateng: Dua Hari Lagi Pekerjaan Selesai','https://regional.kompas.com/read/2026/12/23/183821878/jalur-penyelamat-kalijambe-roboh-dan-timbun-penjual-es-teh-pupr-jateng-dua'),
  a(CN,'Korban Tembok Jalur Penyelamat Ambrol di Purworejo Ditemukan Meninggal',CNI+'nasional/20261223124327-20-1442226/korban-tembok-jalur-penyelamat-ambrol-di-purworejo-ditemukan-meninggal'),
  a(R,'Tembok Jalur Penyelamat Ambruk, Dua Orang Tewas Tertimbun','https://visual.republika.co.id/berita/tqi719375/tembok-jalur-penyelamat-ambruk-dua-orang-tewas-tertimbun')])

topic('silva','Sidang kasus kematian Silva berlanjut: 10 saksi diperiksa, Hotman Paris minta tim JPU diganti','id','hukum','umum',[],
 ['Silva','PN Surabaya','Hotman Paris'],
 'Sidang kasus kematian Silva di PN Surabaya berlanjut dengan pemeriksaan 10 saksi jaksa dan konfrontasi empat terdakwa. Kuasa hukum keluarga, Hotman Paris, mendesak Jaksa Agung mengganti tim JPU.',
 [a(B,'Sidang Kasus Kematian Silva Kembali Bergulir Hari Ini Rabu (23/12), 10 Saksi JPU Dihadirkan','https://surabaya.bisnis.com/read/20261223/531/2031776/sidang-kasus-kematian-silva-kembali-bergulir-hari-ini-rabu-2312-10-saksi-jpu-dihadirkan'),
  a(B,'Hotman Paris Desak Jaksa Agung Ganti Tim JPU Kasus Silva di PN Surabaya','https://kabar24.bisnis.com/read/20261223/16/2031793/hotman-paris-desak-jaksa-agung-ganti-tim-jpu-kasus-silva-di-pn-surabaya'),
  a(L,'Sebelum Dianiaya, Silva Disebut Sehat dan Bugar',L6+'regional/read/8359360/sebelum-dianiaya-silva-disebut-sehat-dan-bugar'),
  a(KU,'10 Saksi Beri Keterangan dalam Sidang Kasus Silva, Empat Terdakwa Dikonfrontasi',KUM+'arfiansyah-panji-purnandaru/10-saksi-beri-keterangan-dalam-sidang-kasus-silva-empat-terdakwa-dikonfrontasi-28p7HY8M76q')])

topic('liburakhirtahun','Libur akhir tahun: Prabowo izinkan menteri libur dua hari, Apindo wanti-wanti dampak WFA','id','politik','politik',['politik','ekonomi'],
 ['Prabowo Subianto','Apindo','WFA'],
 'Presiden Prabowo mengizinkan para menteri berlibur dua hari pada akhir tahun. Di sisi lain, Apindo mengingatkan kebijakan kerja dari mana saja (WFA) pada akhir tahun berisiko menunda arus kas dan transaksi bisnis.',
 [a(A,'Prabowo izinkan para menteri libur akhir tahun selama dua hari','https://jogja.antaranews.com/berita/877163/prabowo-izinkan-para-menteri-libur-akhir-tahun-selama-dua-hari'),
  a(T,'Akhir Tahun, Prabowo Izinkan Menteri Libur Selama Dua Hari','https://www.tempo.co/politik/akhir-tahun-prabowo-izinkan-menteri-libur-selama-dua-hari-2311680'),
  a(KT,'Apindo Wanti-wanti WFA Akhir Tahun, Berisiko Tunda Arus Kas dan Transaksi Bisnis','https://nasional.kontan.co.id/news/apindo-wanti-wanti-wfa-akhir-tahun-berisiko-tunda-arus-kas-dan-transaksi-bisnis')])

topic('cuacaekstrem','BMKG dan BNPB peringatkan hujan ekstrem di belasan provinsi jelang Natal','id','sosial','umum',[],
 ['BMKG','BNPB'],
 'BMKG memperingatkan cuaca ekstrem dengan sebagian besar Jabodetabek diguyur hujan dan belasan daerah berstatus siaga hujan lebat. BNPB mengingatkan status awas hujan ekstrem di 12 provinsi pada Kamis.',
 [a(A,'BNPB ingatkan status awas hujan ekstrem di 12 provinsi pada Kamis',ANT+'5935301/bnpb-ingatkan-status-awas-hujan-ekstrem-di-12-provinsi-pada-kamis'),
  a(C,'Sebagian Besar Jabodetabek Hujan, BMKG Warning Cuaca Ekstrem di RI',CNB+'tech/20261223091457-37-796617/sebagian-besar-jabodetabek-hujan-bmkg-warning-cuaca-ekstrem-di-ri'),
  a(CN,'Daftar Daerah Indonesia Berpotensi Hujan Hari Ini',CNI+'teknologi/20261223053503-641-1442074/bmkg-ungkap-daftar-13-daerah-berstatus-siaga-hujan-lebat-hari-ini')])

topic('amranpapua','Wapres Amran sampaikan arahan Prabowo untuk percepat pembangunan dan investasi Papua','id','politik','politik',['politik','ekonomi'],
 ['Wapres Amran','Prabowo Subianto','Papua','Rosan Roeslani'],
 'Wakil Presiden Amran menyebut Presiden Prabowo memberi arahan untuk mempercepat pembangunan Papua, dan mendorong tata kelola industri di sana yang transparan serta bebas korupsi. Ia juga berdiskusi 2,5 jam dengan Rosan membahas percepatan investasi di Papua.',
 [a(K,'Wapres Amran Sebut Arahan Prabowo: Akselerasi Pembangunan Papua','https://nasional.kompas.com/read/2026/12/23/11573801/wapres-amran-sebut-arahan-prabowo-akselerasi-pembangunan-papua'),
  a(K,'Wapres Amran Dorong Tata Kelola Pengembangan Industri di Papua Transparan dan Bebas Korupsi','https://nasional.kompas.com/read/2026/12/23/18570081/wapres-amran-dorong-tata-kelola-pengembangan-industri-di-papua-transparan'),
  a(KU,'Wapres Amran Diskusi 2,5 Jam dengan Rosan, Bahas Percepatan Investasi di Papua',KUM+'kumparannews/wapres-amran-diskusi-2-5-jam-dengan-rosan-bahas-percepatan-investasi-di-papua-28oz2JngF4X')])

topic('amranekonom','Wapres Amran kumpulkan 20 ekonom selama tiga jam di kediamannya','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Wapres Amran'],
 'Wakil Presiden Amran mengundang sekitar 20 ekonom ke kediamannya selepas subuh dan berdiskusi selama kurang lebih tiga jam mengenai kondisi dan arah ekonomi nasional.',
 [a(C,'Amran Kumpulkan 20 Ekonom di Kediaman Usai Subuhan, Ini yang Dibahas',CNB+'news/20261223110015-4-796680/amran-kumpulkan-20-ekonom-di-kediaman-usai-subuhan-ini-yang-dibahas'),
  a(L,'20 Ekonom Rapat Bersama Wapres Amran Selama Tiga Jam, Bahas Apa Saja?',L6+'bisnis/read/8359004/20-ekonom-rapat-bersama-wapres-amran-selama-tiga-jam-bahas-apa-saja')])

topic('cipali','Kecelakaan beruntun di Tol Cipali: bus hilang kendali, tiga orang tewas','id','sosial','umum',[],
 ['Tol Cipali'],
 'Bus yang diduga dikemudikan sopir mengantuk hilang kendali dan memicu kecelakaan beruntun di Tol Cipali yang menewaskan tiga orang; kecelakaan lain kembali terjadi di KM 162 pada hari yang sama.',
 [a(D,'Lagi! Kecelakaan Terjadi di KM 162 Tol Cipali','https://www.detik.com/jabar/cirebon-raya/d-8811520/lagi-kecelakaan-terjadi-di-km-162-tol-cipali'),
  a(R,'Bus Hilang Kendali Picu Kecelakaan Beruntun di Tol Cipali','https://rejabar.republika.co.id/berita/tqiamz348/bus-hilang-kendali-picu-kecelakaan-beruntun-di-tol-cipali'),
  a(R,'Kecelakaan di Tol Cipali Akibatkan Tiga Tewas, Polisi Duga Gara-Gara Sopir Bus Mengantuk','https://rejabar.republika.co.id/berita/tqhnvu409/kecelakaan-di-tol-cipali-akibatkan-tiga-tewas-polisi-duga-garagara-sopir-bus-mengantuk')])

topic('ukraina','Serangan Rusia tewaskan sedikitnya 20 orang di Kyiv beberapa jam sebelum gencatan senjata Natal','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina'],
 'Serangan rudal Rusia ke Kyiv menewaskan sedikitnya 20 orang, menurut pembaruan Al Jazeera, hanya beberapa jam sebelum gencatan senjata Natal berlaku. Laporan awal yang dikutip media Indonesia menyebut tujuh korban tewas.',
 [a(AJ,'Russian strikes kill at least 20 in Kyiv hours before Christmas ceasefire',AJZ+'russian-strikes-kill-at-least-7-in-kyiv-hours-before-christmas-ceasefire'),
  a(KU,'Serangan Rudal Rusia Tewaskan 7 Orang di Ukraina Jelang Gencatan Senjata Natal',KUM+'aulia-brillianti/serangan-rudal-rusia-tewaskan-7-orang-di-ukraina-jelang-gencatan-senjata-natal-28oszgLivZe')])

topic('lebanon','Lebanon memanas: pendukung Hizbullah blokir jalan Beirut, Israel lancarkan serangan','world','geopolitik','politik',['politik'],
 ['Lebanon','Hizbullah','Israel'],
 'Pendukung Hizbullah memblokir banyak ruas jalan di Beirut sebelum tentara Lebanon membukanya kembali, di tengah serangan Israel ke wilayah Lebanon.',
 [a(AJ,'Lebanon’s army reopens Beirut’s roads after Hezbollah protests continue',AJZ+'hezbollah-supporters-block-many-roads-in-lebanons-beirut'),
  a(T,'Lebanon Memanas: Jalan Beirut Diblokir, Israel Lancarkan Serangan','https://www.tempo.co/internasional/dw/lebanon-memanas-jalan-beirut-diblokir-israel-lancarkan-serangan-12789')])

topic('keretajepang','Kereta anjlok di Tokyo, lima orang terluka','world','sosial','umum',[],
 ['Jepang'],
 'Sebuah kereta komuter di ibu kota Jepang keluar jalur dan melukai lima orang, insiden yang tergolong langka di Jepang.',
 [a(C,'Insiden Langka! KRL Jepang Tiba-Tiba Keluar Jalur, 5 Orang Jadi Korban',CNB+'news/20261223092102-7-796626/insiden-langka-krl-jepang-tiba-tiba-keluar-jalur-5-orang-jadi-korban'),
  a(L,'Kereta Anjlok di Ibu Kota Jepang, 5 Orang Terluka',L6+'global/read/8359248/kereta-anjlok-di-ibu-kota-jepang-5-orang-terluka')])

topic('raung','Tim SAR evakuasi pendaki yang cedera di Gunung Raung dalam kondisi selamat','id','sosial','umum',[],
 ['Gunung Raung','SAR'],
 'Tim SAR gabungan berhasil mengevakuasi pendaki yang cedera di Gunung Raung dalam kondisi selamat; media memuat kronologi proses evakuasinya.',
 [a(A,'SAR gabungan berhasil evakuasi pendaki Gunung Raung kondisi selamat','https://m.antaranews.com/amp/berita/5934272/sar-gabungan-berhasil-evakuasi-pendaki-gunung-raung-kondisi-selamat'),
  a(L,'Kronologi Evakuasi Pendaki Cedera di Raung',L6+'regional/read/8359197/kronologi-evakuasi-pendaki-cedera-di-raung')])

topic('psnmk','Putusan MK soal proyek strategis: Airlangga sebut ratusan PSN tetap jalan, Nikkei laporkan hanya BUMN boleh bebaskan lahan','id','hukum','politik',['politik','ekonomi'],
 ['Mahkamah Konstitusi','PSN','Airlangga Hartarto'],
 'Menko Perekonomian Airlangga menyatakan ratusan Proyek Strategis Nasional tetap berjalan setelah putusan baru Mahkamah Konstitusi. Nikkei Asia melaporkan aturan baru bahwa hanya perusahaan negara yang boleh mengakuisisi lahan untuk proyek-proyek kunci; keterkaitan keduanya disimpulkan dari judul.',
 [a(KD,'Menko Airlangga Sebut Ratusan Proyek PSN Tetap Berjalan setelah Putusan Baru MK','https://katadata.co.id/finansial/makro/6b2bc3f404d9a/menko-airlangga-sebut-ratusan-proyek-psn-tetap-berjalan-setelah-putusan-baru-mk'),
  a(NK,'Indonesia rules only state firms may acquire land for key projects','https://asia.nikkei.com/politics/indonesia-rules-only-state-firms-may-acquire-land-for-key-projects')])

radar = [
 {"o":"Tempo","t":"BP BUMN dan Pertamina Menyiapkan Konsolidasi PGN-Pertagas","u":"https://www.tempo.co/ekonomi/bp-bumn-dan-pertamina-menyiapkan-konsolidasi-pgn-pertagas-2311651"},
 {"o":"Kontan","t":"Tagihan Subsidi Energi ke Pertamina Melonjak, Risiko Beban Utang Membesar","u":"https://industri.kontan.co.id/news/tagihan-subsidi-energi-ke-pertamina-melonjak-risiko-beban-utang-membesar"},
 {"o":"Tempo","t":"Apa Rencana Pemerintah Membangun Cadangan Penyangga Energi","u":"https://www.tempo.co/ekonomi/aturan-cadangan-penyangga-energi-2311557"},
 {"o":"Katadata","t":"Sambut 2027, Wakil Ketua MPR RI Dorong Prioritas Transformasi Energi Nasional","u":"https://katadata.co.id/ekonomi-hijau/energi-baru/6b2bb0b5b3e16/sambut-2027-wakil-ketua-mpr-ri-dorong-prioritas-transformasi-energi-nasional"},
 {"o":"Kontan","t":"Pasokan Batubara DMO Berpeluang Dongkrak Penjualan SMGR, Simak Rekomendasi Sahamnya","u":"https://investasi.kontan.co.id/news/pasokan-batubara-dmo-berpeluang-dongkrak-penjualan-smgr-simak-rekomendasi-sahamnya"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti dua pencarian khusus situs per tanggal 23 Des tanpa kata kunci topik ("berita 23 Desember 2026" dan "Rabu (23/12/2026)")'
SRCH = 'Dua pencarian khusus situs per tanggal 23 Des tanpa kata kunci topik ("berita 23 Desember 2026" dan "Rabu (23/12/2026)")'
GAB = '; ditambah pencarian gabungan "Kamis (24/12/2026)" untuk dini hari 24 Des (bersama Antara, Detik, Kompas, CNN Indonesia, Liputan6, Kumparan), tetapi hasilnya hanya artikel lama sehingga diabaikan'
vias = {k:(FETCH, False, False) for k in ['cnbc','katadata','republika']}
vias.update({
 'antara':(FETCH+GAB+'; artikel kanal daerah dipakai bila judulnya merujuk hari ini',False,False),
 'detik':(FETCH+GAB+'; judul dengan ID artikel sebelum d-8810000 (22 Des atau lebih lama) diabaikan',False,False),
 'cnn':(FETCH+GAB+'; URL bertanggal sebelum 20261223 diabaikan',False,False),
 'liputan6':(FETCH+GAB,False,False),
 'kumparan':(FETCH+GAB+'; artikel yang tampak terbit 22 Des diabaikan',False,False),
 'kompas':(SRCH+GAB+'; URL bertanggal sebelum 2026/12/23 diabaikan',False,False),
 'tempo':(SRCH+'; artikel ber-ID lama diabaikan',False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat sehingga diabaikan; judul yang tanggalnya tidak pasti diabaikan',False,False),
 'kontan':(SRCH+'; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH,False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 23 Des (URL bertanggal 2026/12/23)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 23 Des (URL bertanggal 2026-12-23)',False,False),
 'nikkei':('Satu pencarian khusus situs per tanggal 23 Des; judul tanpa tanggal di URL',False,False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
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
 {"label":"Rupiah spot","value":"Rp18.420","unit":"/US$","change":"+0,03%","dir":"up","note":"Penutupan Rabu 23 Des menurut CNBC Indonesia, menguat tipis dari Rp18.426 (CNBC Indonesia, 22 Des); dibuka di Rp18.428 (Katadata). Republika menyebut rupiah masih tertekan di Rp18.400-an","src":"https://www.cnbcindonesia.com/market/20261223150209-17-796821/nilai-tukar-rupiah-ditutup-rp18420-per-dolar-as"},
 {"label":"IHSG","value":"5.189,2","unit":"","change":"+0,05%","dir":"up","note":"Penutupan Rabu 23 Des, hari bursa terakhir sebelum libur Natal; sempat dibuka naik ke 5.225–5.233, asing net buy (CNBC Indonesia, Kontan, Bisnis, Kompas)","src":"https://www.cnbcindonesia.com/market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892"},
 {"label":"Brent","value":"US$92,94","unit":"/barel","change":"-1%","dir":"down","note":"Penutupan terbaru menurut judul berita Kontan: Brent turun 1% setelah Trump menyatakan tidak berencana segera menyerang Iran, sehari setelah melonjak karena tanker terbakar di Hormuz. Isi halaman tidak dapat dibuka pada run ini sehingga tanggal penutupan persis belum terverifikasi","src":"https://internasional.kontan.co.id/news/minyak-brent-turun-1-ke-us-9294-per-barel-pasar-cerna-pernyataan-trump-soal-iran"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia dan Kontan; tidak ada RDG dalam jendela ini. Antara (23 Des) memberitakan BI telah mengumumkan jadwal RDG bulanan 2027; RDG berikutnya pada Januari 2027","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 + 13 pencarian putaran 2 + 1 pencarian gabungan "Kamis (24/12/2026)"; masing-masing 10 judul
headlinesRead = 16*10 + 13*10 + 1*10
dropped = ['Pertemuan Trump–Eisenkot soal Hamas — hanya Al Jazeera',
           'RUU chip AS dan ancaman pembatasan logam tanah jarang China — hanya Bloomberg',
           'Judi online di Jawa Barat (Dedi Mulyadi minta Komdigi blokir situs) — hanya Bisnis',
           'Hasil dialog perdamaian Papua — Tempo; judul CNN Indonesia soal "Dialog Kendari" tidak jelas membahas peristiwa yang sama',
           'Penurunan peringkat Nvidia oleh S&P — hanya Nikkei Asia']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

new=dict(old)
new.update({
 "updated":"2026-12-24T05:50:00+07:00",
 "updatedLabel":"Kamis, 24 Desember 2026 · 05.50 WIB",
 "window":"Jendela berita: 23 Des 2026 00.00 – 24 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-23T00:00:00+07:00","end":"2026-12-24T05:30:00+07:00","researched":"24 Desember 2026, 05.23–05.50 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":old['method'],
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
