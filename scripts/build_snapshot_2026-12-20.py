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
KOM='https://nasional.kompas.com/read/2026/12/19/'

topic('banjir','Hujan deras picu banjir dan pohon tumbang di Jabodetabek, transportasi terganggu','id','sosial','umum',[],
 ['Jakarta','Hujan lebat'],
 'Hujan deras pada Sabtu sore merendam sejumlah kawasan Jakarta seperti Blok M, GBK, dan kampus Atma Jaya, serta menumbangkan pohon hingga merobohkan gerbang pos di kompleks Istana. Perjalanan KRL Bogor terlambat hampir satu jam, bus Transjakarta sempat terjebak banjir, dan genangan di Bekasi mencapai 3,5 meter.',
 [a(L,'Bus Listrik Transjakarta Terjebak Banjir, Penumpang Sempat Diminta Bertahan',L6+'news/read/8357185/bus-listrik-transjakarta-terjebak-banjir-penumpang-sempat-diminta-bertahan'),
  a(L,'Operasional Blok M Hub Tetap Berjalan meski Sempat Tergenang',L6+'news/read/8357178/operasional-blok-m-hub-tetap-berjalan-meski-sempat-tergenang'),
  a(L,'Hujan Deras, Pohon Angsana Tumbang di Dekat Istana Negara',L6+'news/read/8357108/hujan-deras-pohon-angsana-tumbang-di-dekat-istana-negara'),
  a(L,'Blok M Hub hingga Pasaraya Banjir, Air Masuk Area Kuliner',L6+'news/read/8357118/blok-m-hub-hingga-pasaraya-banjir-air-masuk-area-kuliner'),
  a(CN,'Rumah Kebanjiran, Katon Bagaskara Minta Tolong ke Pramono Anung',CNI+'hiburan/20261219180820-234-1440931/rumah-kebanjiran-katon-bagaskara-minta-tolong-ke-pramono-anung'),
  a(CN,'Banjir Rendam Kampus Atma Jaya Jakarta',CNI+'nasional/20261219183857-20-1440937/banjir-rendam-kampus-atma-jaya-jakarta'),
  a(CN,'Daftar Sebaran Pohon Tumbang di Bekasi Imbas Hujan Deras','https://cnnindonesia.com/nasional/20261219202338-20-1440954/daftar-sebaran-pohon-tumbang-di-bekasi-imbas-hujan-deras'),
  a(CN,'Hujan Deras di Jakarta, Blok M hingga GBK Banjir',CNI+'nasional/20261219183414-24-1440935/hujan-deras-di-jakarta-blok-m-hingga-gbk-banjir'),
  a(CN,'Pohon di Istana Tumbang, Timpa Pos dan Gerbang Sampai Roboh',CNI+'nasional/20261219184757-20-1440939/pohon-di-istana-tumbang-timpa-pos-dan-gerbang-sampai-roboh'),
  a(CN,'Blok M Hub Banjir usai Hujan Deras Guyur Kawasan Jabodetabek',CNI+'nasional/20261219171131-20-1440916/blok-m-hub-banjir-usai-hujan-deras-guyur-kawasan-jabodetabek'),
  a(KU,'Foto: Sejumlah Pohon di Jakarta Tumbang Usai Diterjang Hujan Sore Ini',KUM+'dzaki-fadilah-1769404930948412040/foto-sejumlah-pohon-di-jakarta-tumbang-usai-diterjang-hujan-sore-ini-28nOLKqUFQY'),
  a(KU,'Update Banjir Jakarta: 3 RT dan 3 Ruas Jalan Masih Tergenang hingga 60 Cm',KUM+'retyan-sekar-nurani/update-banjir-jakarta-3-rt-dan-3-ruas-jalan-masih-tergenang-hingga-60-cm-28nOTQPvnm1'),
  a(KU,'Foto: Hujan Reda, Kemacetan Mengular di Gatot Subroto',KUM+'dzaki-fadilah-1769404930948412040/foto-hujan-reda-kemacetan-mengular-di-gatot-subroto-28nO3kgUmhj'),
  a(K,'20 Perjalanan KRL Bogor Terlambat Hampir 1 Jam akibat Pohon Tumbang, KAI Commuter Minta Maaf','https://megapolitan.kompas.com/read/2026/12/19/17530821/20-perjalanan-krl-bogor-terlambat-hampir-1-jam-akibat-pohon-tumbang-kai'),
  a(K,'Banjir Gang Mawar Bekasi Capai 3,5 Meter, Warga Butuh Mesin Penyedot Air','https://megapolitan.kompas.com/read/2026/12/19/00420741/banjir-gang-mawar-bekasi-capai-35-meter-warga-butuh-mesin-penyedot-air'),
  a(B,'KAI Commuter: 20 Perjalanan KRL Bogor Terlambat Imbas Pohon Tumbang','https://ekonomi.bisnis.com/read/20261219/98/2030940/kai-commuter-20-perjalanan-krl-bogor-terlambat-imbas-pohon-tumbang'),
  a(C,'Pengumuman! Transjakarta Rute-Rute Ini Sudah Beroperasi Normal',CNB+'news/20261219184040-4-795660/pengumuman-transjakarta-rute-rute-ini-sudah-beroperasi-normal'),
  a(T,'Satu RT dan Dua Ruas Jalan Jakarta Masih Tergenang Banjir',TMP+'politik/satu-rt-dan-dua-ruas-jalan-jakarta-masih-tergenang-banjir-2311000'),
  a(A,'KAI pastikan telah tangani genangan yang muncul di beberapa stasiun','https://antaranews.com/berita/5929313/kai-pastikan-telah-tangani-genangan-yang-muncul-di-beberapa-stasiun')])

topic('enji','Enji, putra eks Kapolri, jadi tersangka kepemilikan senpi ilegal dalam kasus tewasnya bos showroom','id','hukum','umum',[],
 ['Enji Baskoro','Polda Metro Jaya'],
 'Polda Metro Jaya menetapkan Henry Baskoro Hendarso alias Enji sebagai tersangka kepemilikan senjata api ilegal, sementara penyebab tewasnya pemilik showroom berinisial SS di rumahnya masih diselidiki. Polisi menerima dua laporan terkait kematian itu dan Kompolnas menilai wajar bila publik curiga.',
 [a(A,'Polda Metro tetapkan Enji tersangka kepemilikan senpi dalam kasus tewasnya SS',ANT+'5929220/polda-metro-tetapkan-enji-tersangka-kepemilikan-senpi-dalam-kasus-tewasnya-ss'),
  a(D,'Enji Tersangka Senpi Ilegal, Kasus Kematian Bos Showroom Masih Misterius','https://news.detik.com/berita/d-8805444/enji-tersangka-senpi-ilegal-kasus-kematian-bos-showroom-masih-misterius'),
  a(L,'Polisi Tetapkan Enji Jadi Tersangka Kepemilikan Senjata Api Ilegal',L6+'news/read/8357187/polisi-tetapkan-enji-jadi-tersangka-kepemilikan-senjata-api-ilegal'),
  a(CN,'Polda Metro Terima 2 Laporan Terkait Kematian Bos Showroom di Depok',CNI+'nasional/20261219204543-12-1440959/polda-metro-terima-2-laporan-terkait-kematian-bos-showroom-di-depok'),
  a(CN,'Enji Sempat Berbincang dengan Bos Showroom Sebelum Tewas','https://cnnindonesia.com/nasional/20261219220330-12-1440969/enji-sempat-berbincang-dengan-bos-showroom-sebelum-tewas'),
  a(CN,'Kompolnas soal Kasus Penembakan Bos Showroom: Wajar Orang Curiga',CNI+'nasional/20261219223123-12-1440975/kompolnas-soal-kasus-penembakan-bos-showroom-wajar-orang-curiga'),
  a(KD,'Enji Anak Mantan Kapolri jadi Tersangka Kepemilikan Senjata Api Ilegal',KDA+'berita/nasional/6b26ad7e10f22/enji-anak-mantan-kapolri-jadi-tersangka-kepemilikan-senjata-api-ilegal'),
  a(TI,'Fakta-Fakta Kasus Kematian SS di Rumah Enji Baskoro',TIR+'fakta-fakta-kasus-kematian-ss-di-rumah-enji-baskoro-ie1m'),
  a(TI,'Polda Metro Tetapkan Enji Tersangka Kepemilikan Senpi Ilegal',TIR+'polda-metro-jaya-tetapkan-enji-tersangka-kepemilikan-senpi-ilegal-ie1W'),
  a(T,'Polisi Tetapkan Enji Tersangka Kepemilikan Senjata Api',TMP+'hukum/polisi-tetapkan-enji-tersangka-kepemilikan-senjata-api-2311011')])

topic('angkutan','Arus libur Nataru: 9,5 juta penumpang pesawat diprediksi, posko bandara dan pengamanan disiagakan','id','sosial','umum',[],
 ['Kemenhub','Nataru'],
 'Pergerakan libur Natal dan Tahun Baru mulai meningkat: 176 ribu kendaraan meninggalkan Jabotabek pada H-7 dan 9,5 juta penumpang pesawat diprediksi memadati 36 bandara. Kemenhub mengawasi harga tiket, tidak lagi memberlakukan window time truk logistik, sementara bandara dan aparat daerah menyiagakan posko serta personel.',
 [a(L,'Bandara Soekarno-Hatta Siapkan 4 Posko Angkutan Nataru, Ini Lokasinya',L6+'news/read/8357050/bandara-soekarno-hatta-siapkan-4-posko-angkutan-nataru-ini-lokasinya'),
  a(T,'Bandara Soekarno-Hatta Operasikan Posko Nataru',TMP+'ekonomi/bandara-soekarno-hatta-operasikan-posko-nataru-2310976'),
  a(T,'176 Ribu Kendaraan Tinggalkan Jabotabek pada H-7 Natal',TMP+'ekonomi/176-ribu-kendaraan-tinggalkan-jabotabek-pada-h-7-natal-2310998'),
  a(C,'9,5 Juta Penumpang Bakal Padati Pesawat di 36 Bandara RI Akhir 2026',CNB+'news/20261219124838-4-795618/95-juta-penumpang-bakal-padati-pesawat-di-36-bandara-ri-akhir-2026'),
  a(KD,'Menhub Tak Berlakukan Lagi Window Time Truk Logistik Saat Nataru, Ini Alasannya',KDA+'berita/industri/6b260089a97f0/menhub-tak-berlakukan-lagi-window-time-truk-logistik-saat-nataru-ini-alasannya'),
  a(KD,'Kemenhub Awasi Harga Tiket Pesawat di Maskapai dan Aplikasi Travel Saat Nataru',KDA+'berita/nasional/6b265ce21a623/kemenhub-awasi-harga-tiket-pesawat-di-maskapai-dan-aplikasi-travel-saat-nataru'),
  a(KT,'Pengusaha Minta Evaluasi Pembatasan Truk Barang','https://insight.kontan.co.id/news/pengusaha-minta-evaluasi-pembatasan-truk-barang'),
  a(A,'Wamenhub Suntana meninjau operasional lintasan Jangkar-Celukan Bawang',ANT+'5928821/wamenhub-suntana-meninjau-operasional-lintasan-jangkar-celukan-bawang'),
  a(A,'Menteri PU imbau pemudik manfaatkan posko Nataru untuk beristirahat','https://jatim.antaranews.com/berita/1132478/menteri-pu-imbau-pemudik-manfaatkan-posko-nataru-untuk-beristirahat'),
  a(R,'1.077 Personel Gabungan Dikerahkan Amankan Nataru 2026 di Samarinda','https://news.republika.co.id/berita/tq9htf7630000/1077-personel-gabungan-dikerahkan-amankan-nataru-2026-di-samarinda'),
  a(R,'Libur Nataru 2027, Taman Margasatwa Ragunan Targetkan 100 Ribu Pengunjung','https://news.republika.co.id/berita/tqaphu366/libur-nataru-2027-taman-margasatwa-ragunan-targetkan-100-ribu-pengunjung'),
  a(R,'Setop Mengaspal Saat Libur Nataru, 293 Pemilik dan Sopir Angkot Dapat Kompensasi Rp200 Ribu','https://rejabar.republika.co.id/berita/tq9q3t483/setop-mengaspal-saat-libur-nataru-293-pemilik-dan-sopir-angkot-dapat-kompensasi-rp200-ribu')])

topic('hambalang','Prabowo kumpulkan pejabat di Hambalang, cek kesiapan Natal dan Tahun Baru','id','politik','politik',['politik'],
 ['Prabowo Subianto','Nataru'],
 'Presiden Prabowo memanggil sejumlah pejabat, termasuk Panglima TNI dan Kapolri, ke Hambalang untuk rapat kesiapan Natal dan Tahun Baru. Seskab Teddy menyebut Presiden memberi perhatian khusus pada keselamatan masyarakat selama libur.',
 [a(A,'Prabowo gelar rapat di Hambalang bahas persiapan Natal dan Tahun Baru',ANT+'5929229/prabowo-gelar-rapat-di-hambalang-bahas-persiapan-natal-dan-tahun-baru'),
  a(A,'Presiden gelar rapat di Hambalang bahas persiapan libur Natal dan Tahun Baru','https://megapolitan.antaranews.com/berita/570593/presiden-gelar-rapat-di-hambalang-bahas-persiapan-libur-natal-dan-tahun-baru'),
  a(K,'Prabowo Kumpulkan Sejumlah Pejabat di Hambalang, Cek Kesiapan Natal dan Tahun Baru',KOM+'22390201/prabowo-kumpulkan-sejumlah-pejabat-di-hambalang-cek-kesiapan-natal-dan-tahun'),
  a(B,'Prabowo Panggil Sejumlah Tokoh ke Hambalang, Rapat Persiapan Nataru','https://kabar24.bisnis.com/read/20261219/15/2030944/prabowo-panggil-sejumlah-tokoh-ke-hambalang-rapat-persiapan-nataru'),
  a(L,'Prabowo Panggil Panglima TNI dan Kapolri ke Hambalang, Bahas Nataru',L6+'news/read/8357219/prabowo-panggil-panglima-tni-dan-kapolri-ke-hambalang-bahas-nataru'),
  a(KU,'Seskab Teddy: Prabowo Panggil Sejumlah Tokoh ke Hambalang, Bahas Kesiapan Nataru',KUM+'zamachsyari-chawarazmi/seskab-teddy-prabowo-panggil-sejumlah-tokoh-ke-hambalang-bahas-kesiapan-nataru-28nShJcNigQ'),
  a(D,'Seskab: Presiden Prabowo Atensi Khusus Keselamatan Masyarakat Jelang Nataru','https://news.detik.com/berita/d-8805644/seskab-presiden-prabowo-atensi-khusus-keselamatan-masyarakat-jelang-nataru')])

topic('emas','Harga emas Antam turun Rp15.000 menjadi Rp2,458 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam'],
 'Harga emas batangan Antam pada Sabtu turun Rp15.000 menjadi Rp2.458.000 per gram, berbalik dari kenaikan sehari sebelumnya; harga jual kembali ikut turun dan harga perak Antam juga sedikit lebih murah.',
 [a(R,'Harga Emas Antam Merosot, Kini Hanya Rp2.458.000 per Gram','https://ekonomi.republika.co.id/berita/tq9ooe490/harga-emas-antam-merosot-kini-hanya-rp2458000-per-gram'),
  a(C,'Harga Jual Kembali Emas Antam Logam Mulia Hari Ini Turun Rp 18.000',CNB+'research/20261219075330-128-795591/harga-jual-kembali-emas-antam-logam-mulia-hari-ini-turun-rp-18000'),
  a(C,'Harga Emas Galeri 24, UBS, Antam & Antam Retro Hari Ini Melonjak Semua',CNB+'research/20261219073016-128-795589/harga-emas-galeri-24-ubs-antam-antam-retro-hari-ini-melonjak-semua'),
  a(KT,'Harga Emas Antam Turun Rp 15.000 pada 19 Desember 2026, Cek Daftarnya!','https://investasi.kontan.co.id/news/harga-emas-antam-turun-rp-15000-pada-19-desember-2026-cek-daftarnya'),
  a(CN,'Harga Emas Antam Turun Rp15 Ribu Jadi Rp2,458 Juta Hari Ini',CNI+'ekonomi/20261219075647-92-1440732/harga-emas-antam-turun-rp15-ribu-jadi-rp2458-juta-hari-ini'),
  a(L,'Cek Harga Emas 24 Karat 19 Desember 2026 di Antam, Pegadaian hingga Hartadinata',L6+'bisnis/read/8357037/cek-harga-emas-24-karat-19-desember-2026-di-antam-pegadaian-hingga-hartadinata'),
  a(L,'Harga Emas Perhiasan 19 Desember 2026: Termahal Sentuh Rp 2,18 Juta',L6+'bisnis/read/8356926/harga-emas-perhiasan-19-desember-2026-termahal-sentuh-rp-218-juta'),
  a(L,'Harga Perak Antam 19 Desember 2026 Lebih Murah Rp 300',L6+'bisnis/read/8356939/harga-perak-antam-19-desember-2026-lebih-murah-rp-300'),
  a(KD,'Harga Emas Hari Ini Antam di Pegadaian Rp2.337.000 per Gram (19 Desember 2026)','https://databoks.katadata.co.id/pertambangan/statistik/a3e816fe77ecb50/harga-emas-hari-ini-antam-di-pegadaian-rp2337000-per-gram-19-desember-2026')])

topic('pangan','Wapres Amran minta harga pangan dijaga jelang Nataru, Bulog siapkan operasi pasar','id','ekonomi','ekonomi',['ekonomi'],
 ['Amran Sulaiman','Bulog','Kementan','Nataru'],
 'Wakil Presiden Amran Sulaiman memantau harga beras, daging, dan cabai serta memerintahkan Kementan dan Bulog menjaga harga menjelang Natal dan Tahun Baru, ketika sejumlah harga pangan mulai naik. Bulog menyiapkan operasi pasar murah pekan depan.',
 [a(A,'Wapres ingatkan harga-harga dijaga jelang libur Natal dan Tahun Baru',ANT+'5929058/wapres-ingatkan-harga-harga-dijaga-jelang-libur-natal-dan-tahun-baru'),
  a(A,'Pemprov Sulbar pantau harga pangan jelang Nataru','https://makassar.antaranews.com/berita/647300/pemprov-sulbar-pantau-harga-pangan-jelang-nataru'),
  a(KU,'Wapres Amran Perintahkan Kementan-Bulog Jaga Harga Pangan Jelang Nataru',KUM+'kumparanbisnis/wapres-amran-perintahkan-kementan-bulog-jaga-harga-pangan-jelang-nataru-28nPJxcuCFB'),
  a(CN,'Wapres Amran Pantau Harga Beras, Daging dan Cabai Jelang Nataru',CNI+'ekonomi/20261219190154-92-1440941/wapres-amran-pantau-harga-beras-daging-dan-cabai-jelang-nataru'),
  a(T,'Harga Pangan Naik Menjelang Natal dan Tahun Baru',TMP+'ekonomi/harga-pangan-naik-menjelang-natal-dan-tahun-baru-2310997'),
  a(L,'Bulog Siap Operasi Pasar Murah Pekan Depan',L6+'bisnis/read/8357047/bulog-siap-operasi-pasar-murah-pekan-depan')])

topic('dagang','IEU-CEPA berlaku 1 Januari 2027 dan amendemen dagang RI-AS diteken','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Uni Eropa','Amerika Serikat','Airlangga Hartarto'],
 'Perjanjian IEU-CEPA mulai berlaku 1 Januari 2027 sehingga tarif untuk sekitar 90 persen produk Indonesia ke Uni Eropa menjadi nol. Dalam pekan yang sama Indonesia dan AS meneken amendemen perjanjian dagang yang menurut Airlangga mengikat batas atas tarif 18 persen.',
 [a(B,'IEU-CEPA Berlaku 1 Januari 2027: Ekspor CPO hingga Tekstil RI ke Eropa Bebas Tarif','https://ekonomi.bisnis.com/read/20261219/9/2030846/ieu-cepa-berlaku-1-januari-2027-ekspor-cpo-hingga-tekstil-ri-ke-eropa-bebas-tarif'),
  a(B,'RI-AS Teken Amendemen ART, Airlangga Sebut Batas Atas Tarif Dagang 18% Sudah Mengikat','https://ekonomi.bisnis.com/read/20261219/9/2030851/ri-as-teken-amendemen-art-airlangga-sebut-batas-atas-tarif-dagang-18-sudah-mengikat'),
  a(L,'Indonesia Amankan Kesepakatan Dagang dengan AS dan Uni Eropa dalam Sepekan',L6+'bisnis/read/8357064/indonesia-amankan-kesepakatan-dagang-dengan-as-dan-uni-eropa-dalam-sepekan'),
  a(KD,'Tarif untuk 90,4% Produk Indonesia ke Uni Eropa Jadi Nol Mulai 1 Januari 2027',KDA+'berita/nasional/6b26041880627/tarif-untuk-90-4-produk-indonesia-ke-uni-eropa-jadi-nol-mulai-1-januari-2027')])

topic('esports','Timnas esports juara MLBB Women dan PUBG Mobile raih perunggu di IESF WEC 2026','id','olahraga','umum',[],
 ['IESF WEC 2026'],
 'Timnas esports Indonesia menjuarai nomor MLBB Women di IESF World Esports Championship 2026 setelah mengalahkan Mesir 3-2, sementara tim PUBG Mobile meraih medali perunggu.',
 [a(A,'PUBG Mobile Indonesia sabet perunggu IESF WEC 2026','https://antaranews.com/berita/5929310/pubg-mobile-indonesia-sabet-perunggu-iesf-wec-2026'),
  a(B,'Timnas Esports Indonesia Juara MLBB Women IESF WEC 2026, Kalahkan Mesir 3-2','https://foto.bisnis.com/view/20261219/2030896/timnas-esports-indonesia-juara-mlbb-women-iesf-wec-2026-kalahkan-mesir-3-2'),
  a(KT,'Hasil dan Jadwal IESF WEC26 Day 3: MLBB Women Juara, Cek Jadwal Kontingen Lain','https://lifestyle.kontan.co.id/news/hasil-dan-jadwal-iesf-wec26-day-3-mlbb-women-juara-cek-jadwal-kontingen-lain-1'),
  a(KD,'Jadwal IESF WEC 2026 MLBB Hari Ini: Final Putri dan Link Live Streaming',KDA+'lifestyle/varia/6b24e5f34441e/jadwal-iesf-wec-2026-mlbb-hari-ini-final-putri-dan-link-live-streaming')])

topic('ligainggris','Liga Inggris pekan ke-16: Haaland bawa Man City menang, Arsenal vs MU dinanti','world','olahraga','umum',[],
 ['Liga Inggris'],
 'Pekan ke-16 Liga Inggris berlangsung akhir pekan ini; dua gol Erling Haaland memenangkan Manchester City atas Hull City, sementara laga besar Arsenal melawan Manchester United menjadi sorotan.',
 [a(D,'Jadwal Liga Inggris Malam Ini: Man City dan Liverpool Main','https://www.detik.com/jabar/sepakbola/d-8804903/jadwal-liga-inggris-malam-ini-man-city-dan-liverpool-main'),
  a(D,'Man City Vs Hull City: Dua Gol Haaland Menangkan The Citizens','https://sport.detik.com/sepakbola/liga-inggris/d-8805608/man-city-vs-hull-city-dua-gol-haaland-menangkan-the-citizens'),
  a(K,'Arsenal Vs Man United: Arteta Kenal Pochettino, Ogah Tertipu oleh MU','https://bola.kompas.com/read/2026/12/19/15505558/arsenal-vs-man-united-arteta-kenal-pochettino-ogah-tertipu-oleh-mu'),
  a(K,'Jadwal Liga Inggris Pekan ke-16: Liverpool Vs Tottenham, Arsenal Vs Man United','https://bola.kompas.com/read/2026/12/19/04070468/jadwal-liga-inggris-pekan-ke-16-liverpool-vs-tottenham-arsenal-vs-man-united'),
  a(B,'Prediksi Man City vs Hull City, Head to Head dan Susunan Pemain','https://bola.bisnis.com/read/20261219/393/2030925/prediksi-man-city-vs-hull-city-head-to-head-dan-susunan-pemain'),
  a(R,'Jadwal Bola Liga Inggris, Italia, dan Spanyol Malam Ini: Liverpool, Juventus, dan Barcelona Beraksi','https://news.republika.co.id/berita/tq9nyu348/jadwal-bola-liga-inggris-italia-dan-spanyol-malam-ini-liverpool-juventus-dan-barcelona-beraksi')])

topic('serie','Serie A: Lazio kukuh di puncak usai menang 6-2, Inter bangkit di Lecce','world','olahraga','umum',[],
 ['Liga Italia'],
 'Lazio menjaga posisi puncak klasemen Serie A setelah menang 6-2 atas Frosinone, sementara Inter Milan mengakhiri rentetan tanpa kemenangan dengan pesta gol ke gawang Lecce.',
 [a(D,'Hasil, Jadwal, Klasemen Liga Italia: Lazio Kukuh di Puncak, Dibayangi Inter','https://sport.detik.com/sepakbola/liga-italia/d-8804772/hasil-jadwal-klasemen-liga-italia-lazio-kukuh-di-puncak-dibayangi-inter'),
  a(K,'Klasemen Liga Italia: Lazio Kuat di Puncak Usai Kalahkan Frosinone 6-2','https://bola.kompas.com/read/2026/12/19/06351938/klasemen-liga-italia-lazio-kuat-di-puncak-usai-kalahkan-frosinone-6-2'),
  a(CN,'FOTO: 6 Gol Lazio Bikin Elang Terbang Tinggi',CNI+'olahraga/20261219103533-144-1440773/foto-6-gol-lazio-bikin-elang-terbang-tinggi'),
  a(R,'Inter Pesta Gol ke Gawang Lecce, Akhiri Rentetan Laga tanpa Kemenangan','https://news.republika.co.id/berita/tq9ive348/inter-pesta-gol-ke-gawang-lecce-akhiri-rentetan-laga-tanpa-kemenangan')])

topic('g20','Prabowo bawa pulang hasil KTT G20 Miami, termasuk peluang investasi Rp62 triliun','id','politik','politik',['politik','ekonomi'],
 ['Prabowo Subianto','G20'],
 'Presiden Prabowo memaparkan hasil pertemuannya dengan sekitar 40 pemimpin dunia di KTT G20 Miami, termasuk peluang investasi senilai Rp62 triliun; Menkomdigi menyebut kunjungan itu membuka peluang industri keamanan siber.',
 [a(B,'Prabowo Ungkap Hasil Pertemuan dengan 40 Pemimpin Dunia di KTT G20 Miami','https://kabar24.bisnis.com/read/20261219/15/2030845/prabowo-ungkap-hasil-pertemuan-dengan-40-pemimpin-dunia-di-ktt-g20-miami'),
  a(L,'Prabowo Bawa Peluang Investasi Rp 62 Triliun dari Forum G20 di AS',L6+'news/read/8357105/prabowo-bawa-peluang-investasi-rp-62-triliun-dari-forum-g20-di-as'),
  a(KD,'Menkomdigi: Diplomasi Presiden di Miami Buka Peluang Industri Keamanan Siber',KDA+'berita/nasional/6b265ba7b5535/menkomdigi-diplomasi-presiden-di-miami-buka-peluang-industri-keamanan-siber')])

topic('cuaca','BMKG: 16 provinsi siaga cuaca ekstrem jelang Nataru, hujan lebat hingga Januari','id','sosial','umum',[],
 ['BMKG','Hujan lebat','Nataru'],
 'BMKG mengingatkan 16 provinsi berstatus siaga cuaca ekstrem menjelang libur Nataru dan memperkirakan hujan lebat di Pulau Jawa berlanjut hingga Januari 2027; Jawa Timur memetakan puluhan titik rawan banjir dan longsor.',
 [a(C,'Waspada! 16 Provinsi Siaga Cuaca Ekstrem Jelang Libur Nataru 2026/2027',CNB+'lifestyle/20261219074448-33-795590/waspada-16-provinsi-siaga-cuaca-ekstrem-jelang-libur-nataru-2026-2027'),
  a(C,'Pulau Jawa Hati-Hati! BMKG Ingatkan Hujan Lebat Sampai Januari 2027',CNB+'news/20261219193534-4-795665/pulau-jawa-hati-hati-bmkg-ingatkan-hujan-lebat-sampai-januari-2027'),
  a(CN,'Nataru di Jatim, Waspadai 96 Titik Banjir dan 51 Titik Longsor',CNI+'nasional/20261219101423-20-1440770/nataru-di-jatim-waspadai-96-titik-banjir-dan-51-titik-longsor')])

topic('mentan','Istana: Prabowo segera putuskan Menteri Pertanian baru, Sudaryono masuk bursa','id','politik','politik',['politik'],
 ['Prabowo Subianto','Kementan'],
 'Istana menyatakan Presiden Prabowo akan segera memutuskan calon Menteri Pertanian baru, dan menilai wajar munculnya nama Wakil Menteri Sudaryono dalam bursa.',
 [a(KD,'Istana Sebut Prabowo Akan Putuskan Calon Mentan Baru Dalam Waktu Dekat',KDA+'berita/nasional/6b263d0ecfc2b/istana-sebut-prabowo-akan-putuskan-calon-mentan-baru-dalam-waktu-dekat'),
  a(T,'Sudaryono Masuk Bursa Calon Menteri Pertanian, Istana: Wajar',TMP+'politik/sudaryono-masuk-bursa-calon-menteri-pertanian-istana-wajar-2310974')])

topic('bpr','OJK cabut izin BPR Wira Ardana Sejahtera, jumlah bank tutup 2026 jadi 20','id','ekonomi','ekonomi',['ekonomi'],
 ['OJK'],
 'OJK mencabut izin usaha BPR Wira Ardana Sejahtera di Solo, menambah daftar bank perekonomian rakyat yang ditutup sepanjang 2026 menjadi 20.',
 [a(KT,'OJK Cabut Izin Usaha BPR Wira Ardana Sejahtera','https://keuangan.kontan.co.id/news/ojk-cabut-izin-usaha-bpr-wira-ardana-sejahtera'),
  a(B,'Daftar Terbaru 20 Bank Bangkrut Ditutup OJK di 2026, Teranyar dari Solo','https://finansial.bisnis.com/read/20261219/90/2030859/daftar-terbaru-20-bank-bangkrut-ditutup-ojk-di-2026-teranyar-dari-solo')])

topic('bgn','BGN pangkas lagi anggaran MBG Rp20,3 triliun, targetkan 20 ribu CCTV dapur SPPG','id','politik','politik',['politik','ekonomi'],
 ['Badan Gizi Nasional','MBG'],
 'Badan Gizi Nasional kembali memangkas anggaran program Makan Bergizi Gratis sebesar Rp20,3 triliun, sembari menargetkan lebih dari 20 ribu CCTV dapur SPPG terhubung ke pusat pada akhir 2026.',
 [a(KD,'BGN Pangkas Lagi Anggaran MBG Rp 20,3 Triliun',KDA+'berita/nasional/6b25f8a378443/bgn-pangkas-lagi-anggaran-mbg-rp-20-3-triliun'),
  a(R,'BGN Targetkan Lebih dari 20 Ribu CCTV Dapur SPPG Terkoneksi ke Pusat pada Akhir 2026','https://news.republika.co.id/berita/tq9qup483/bgn-targetkan-lebih-dari-20-ribu-cctv-dapur-sppg-terkoneksi-ke-pusat-pada-akhir-2026')])

topic('tanahdatar','Mendagri tinjau pemulihan pascabencana Tanah Datar, 21 sabo dam disiapkan','id','sosial','umum',[],
 ['Tito Karnavian','Tanah Datar'],
 'Mendagri Tito Karnavian meninjau percepatan pemulihan pascabencana di Tanah Datar, Sumatera Barat, dan menyebut pembangunan 21 sabo dam akan mengurangi risiko bencana.',
 [a(B,'Mendagri Tito Tinjau Percepatan Pemulihan Pascabencana di Tanah Datar','https://sumatra.bisnis.com/read/20261219/533/2030906/mendagri-tito-tinjau-percepatan-pemulihan-pascabencana-di-tanah-datar'),
  a(CN,'Mendagri Sebut 21 Sabo Dam Akan Kurangi Risiko Bencana Tanah Datar',CNI+'nasional/20261219122624-25-1440818/mendagri-sebut-21-sabo-dam-akan-kurangi-risiko-bencana-tanah-datar')])

topic('merapi','Gunung Merapi luncurkan awan panas guguran hingga 1 km','id','sosial','umum',[],
 ['Gunung Merapi'],
 'Gunung Merapi beberapa kali mengeluarkan awan panas guguran pada Sabtu dengan jarak luncur sekitar 1 kilometer.',
 [a(C,'Waspada! Gunung Merapi Muntahkan Awan Panas Guguran, Jarak Luncur 1 Km',CNB+'news/20261219205037-4-795671/waspada-gunung-merapi-muntahkan-awan-panas-guguran-jarak-luncur-1-km'),
  a(KU,'Gunung Merapi Keluarkan 4 Kali Awan Panas Pagi Ini',KUM+'arfiansyah-panji-purnandaru/gunung-merapi-keluarkan-4-kali-awan-panas-pagi-ini-28nG3fvmLsa')])

topic('migran','Hari Migran Sedunia: Migrant Expo digelar, negara diminta hadir lindungi pekerja migran','id','sosial','umum',[],
 ['Pekerja migran'],
 'Kementerian P2MI menggelar Migrant Expo 2026 untuk membuka peluang kerja ke luar negeri, bertepatan dengan peringatan Hari Migran Sedunia yang diwarnai desakan agar negara tidak absen melindungi pekerja migran.',
 [a(KU,'Kementerian P2MI Gelar Migrant Expo 2026, Buka Peluang Kerja ke Luar Negeri',KUM+'tim-kumparan/kementerian-p2mi-gelar-migrant-expo-2026-buka-peluang-kerja-ke-luar-negeri-28nKpNJU0Y9'),
  a(R,'Peringatan Hari Migran Sedunia 2026: Negara tidak Boleh Absen Lindungi Pekerja Migran','https://news.republika.co.id/berita/tqae8m484/peringatan-hari-migran-sedunia-2026-negara-tidak-boleh-absen-lindungi-pekerja-migran')])

topic('wallstreet','Wall Street menguat tiga hari beruntun, Nasdaq melonjak 1,92%','world','ekonomi','ekonomi',['ekonomi'],
 ['Wall Street'],
 'Bursa saham AS ditutup menguat untuk hari ketiga berturut-turut dengan Nasdaq melonjak 1,92 persen.',
 [a(KT,'Wall Street Menguat Tiga Hari Beruntun, Nasdaq Melonjak 1,92%','https://investasi.kontan.co.id/news/wall-street-menguat-tiga-hari-beruntun-nasdaq-melonjak-192'),
  a(L,'Wall Street Perkasa, Nasdaq Melambung 1,92%',L6+'bisnis/read/8356908/wall-street-perkasa-nasdaq-melambung-192')])

topic('bankdunia','ECB dan BOJ naikkan suku bunga di akhir tahun, sinyal kenaikan lanjutan 2027','world','ekonomi','ekonomi',['ekonomi'],
 ['Bank of Japan','The Fed'],
 'Bank Sentral Eropa dan Bank of Japan menaikkan suku bunga menjelang akhir tahun, sementara The Fed dan BOJ memberi sinyal kenaikan lanjutan pada 2027.',
 [a(BL,'World Economy Latest: ECB, BOJ Deliver Yearend Interest-Rate Hikes','https://www.bloomberg.com/news/articles/2026-12-19/world-economy-latest-ecb-boj-deliver-yearend-interest-rate-hikes'),
  a(KT,'The Fed dan BOJ Sinyalkan Kenaikan Suku Bunga Lagi pada 2027, Eropa Lebih Hati-Hati','https://internasional.kontan.co.id/news/the-fed-dan-boj-sinyalkan-kenaikan-suku-bunga-lagi-pada-2027-eropa-lebih-hati-hati')])

topic('hokkaido','Gempa M7,2 guncang Hokkaido, Jepang peringatkan risiko gempa besar','world','sosial','umum',[],
 ['Jepang','Hokkaido'],
 'Gempa bermagnitudo 7,2 mengguncang Hokkaido dan sempat memicu ancaman tsunami; badan meteorologi Jepang kemudian memperingatkan meningkatnya risiko gempa besar di lepas pantai Hokkaido.',
 [a(C,'Gempa Kekuatan M7,2 Guncang Hokkaido, Tsunami Sempat Ancam Jepang Lagi',CNB+'news/20261219051143-4-795572/gempa-kekuatan-m72-guncang-hokkaido-tsunami-sempat-ancam-jepang-lagi'),
  a(NK,'Japan agency warns of increased risk of major quake off Hokkaido','https://asia.nikkei.com/economy/natural-disasters/japan-agency-warns-of-increased-risk-of-major-quake-off-hokkaido')])

topic('dune','China batalkan pemutaran perdana Dune: Part Three terkait kontroversi Dalai Lama','world','hiburan','umum',[],
 ['China','Dune: Part Three'],
 'China mendadak menarik jadwal pemutaran perdana film Dune: Part Three dari bioskop di tengah kontroversi terkait Dalai Lama.',
 [a(KT,'Kontroversi Dalai Lama, Pemutaran Perdana Film Dune: Part Three di China Dibatalkan','https://internasional.kontan.co.id/news/kontroversi-dalai-lama-pemutaran-perdana-film-dune-part-three-di-china-dibatalkan'),
  a(CN,'China Mendadak Tarik Jadwal Preview Dune: Part Three dari Bioskop',CNI+'hiburan/20261219123143-220-1440823/china-mendadak-tarik-jadwal-preview-dune-part-three-dari-bioskop')])

topic('kongo','DK PBB perpanjang misi perdamaian di RD Kongo hingga 2027','world','geopolitik','umum',[],
 ['PBB','RD Kongo'],
 'Dewan Keamanan PBB memperpanjang mandat misi penjaga perdamaian di Republik Demokratik Kongo selama satu tahun hingga 2027.',
 [a(A,'Misi perdamaian PBB di RD Kongo diperpanjang hingga 2027',ANT+'5929145/misi-perdamaian-pbb-di-rd-kongo-diperpanjang-hingga-2027'),
  a(AJ,'UN extends peacekeeping mission in DR Congo for a year','https://www.aljazeera.com/news/2026/12/19/un-extends-peacekeeping-mission-in-dr-congo-for-a-year')])

topic('barca','Barcelona bidik kemenangan ke-12 beruntun saat jamu Real Sociedad','world','olahraga','umum',[],
 ['Liga Spanyol'],
 'Barcelona yang unggul jauh di puncak La Liga menjamu Real Sociedad dengan target kemenangan ke-12 secara beruntun.',
 [a(K,'Prediksi Line Up dan Skor Barcelona Vs Real Sociedad di Liga Spanyol','https://bola.kompas.com/read/2026/12/19/20062928/prediksi-line-up-dan-skor-barcelona-vs-real-sociedad-di-liga-spanyol'),
  a(B,'Preview Barcelona vs Real Sociedad: Bidik Kemenangan Ke-12 Beruntun, Head to Head dan Prediksi Line Up','https://bola.bisnis.com/read/20261219/394/2030927/preview-barcelona-vs-real-sociedad-bidik-kemenangan-ke-12-beruntun-head-to-head-dan-prediksi-line-up')])

radar = [
 {"o":"Republika","t":"Jelang Libur Nataru, Pemerintah Jamin Pasokan BBM hingga LPG dan Stabilitas Harga","u":"https://ekonomi.republika.co.id/berita/tq9phg483/jelang-libur-nataru-pemerintah-jamin-pasokan-bbm-hingga-lpg-dan-stabilitas-harga"},
 {"o":"Bloomberg","t":"Iraq Lures Exxon, Chevron With Oil Riches as OPEC Relations Sour","u":"https://www.bloomberg.com/news/articles/2026-12-19/iraq-lures-exxon-chevron-with-oil-riches-as-opec-relations-sour"},
 {"o":"Al Jazeera","t":"Houthis claim strikes on Saudi power stations, urge port evacuations","u":"https://www.aljazeera.com/news/2026/12/19/houthis-claim-strikes-on-saudi-power-stations-urge-port-evacuations"},
 {"o":"Tempo","t":"Berpacu Membuat Listrik Hidrogen","u":TMP+"sains/perusahaan-jerman-produksi-listrik-hidrogen-2310732"},
]

outlets = old['outlets']
def gen(extra=''):
    return 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak tersedia); diganti dua pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik ("berita 19 Desember 2026" dan "Sabtu (19/12/2026)")'+extra
vias = {k:(gen(), False, False) for k in ['antara','detik','cnbc','liputan6','cnn','kumparan','katadata','republika']}
vias.update({
 'kompas':('Dua pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik ("berita 19 Desember 2026" dan "Sabtu (19/12/2026)")',False,False),
 'tempo':('Dua pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik; tanggal artikel tidak tercantum di URL',False,False),
 'tirto':('Pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik (pencarian kedua hanya menghasilkan halaman jadwal salat)',False,False),
 'kontan':('Dua pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':('Dua pencarian khusus situs per tanggal 19 Des tanpa kata kunci topik; URL bertanggal 20261219',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti dua pencarian khusus situs per tanggal 19 dan 20 Des (URL bertanggal 2026/12/19)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti pencarian khusus situs per tanggal 19 Des (URL bertanggal 2026-12-19)',False,False),
 'nikkei':('Pencarian khusus situs per tanggal 19 Des; judul tanpa tanggal di URL',False,False),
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
 {"label":"Rupiah spot","value":"Rp18.413","unit":"/US$","change":"+0,19%","dir":"up","note":"Penutupan Jumat 18 Des (pasar libur akhir pekan); Kontan pada Sabtu masih merujuk Rp18.413 dan memaparkan proyeksi pekan depan","src":"https://investasi.kontan.co.id/news/rupiah-menguat-menjadi-rp-18413-per-dolar-as-simak-proyeksi-pekan-depan"},
 {"label":"IHSG","value":"5.191","unit":"","change":"+2,57%","dir":"up","note":"Penutupan Jumat 18 Des; tidak ada perdagangan pada akhir pekan (CNBC Indonesia, Kontan, CNN Indonesia)","src":"https://www.cnbcindonesia.com/market/20261218162102-17-795456/ihsg-ditutup-menguat-257-ke-level-5191"},
 {"label":"Brent","value":"±US$89,5","unit":"/barel","change":"naik","dir":"up","note":"Liputan6 (Sabtu pagi) melaporkan harga minyak ditutup menguat pada Jumat 18 Des karena serangan kapal tanker, tetapi angka penutupannya tidak dapat dibaca karena halaman berita tidak bisa dibuka pada run ini. Angka terakhir yang terbaca: US$89,54 pada perdagangan Jumat (Tirto)","src":"https://www.liputan6.com/bisnis/read/8356910/harga-minyak-menguat-serangan-kapal-tanker-picu-kekhawatiran"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%); tidak ada RDG dalam jendela ini. Liputan6 menulis tekanan ke rupiah belum selesai setelah kenaikan BI-Rate","src":"https://www.liputan6.com/bisnis/read/8355457/bi-rate-naik-tekanan-ke-rupiah-belum-akan-selesai"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 (10 judul) + 12 pencarian putaran 2 berisi berita (10 judul) + 2 pencarian tambahan per tanggal 20 Des (10 judul)
headlinesRead = 16*10 + 12*10 + 2*10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-20T06:15:00+07:00",
 "updatedLabel":"Minggu, 20 Desember 2026 · 06.15 WIB",
 "window":"Jendela berita: 19 Des 2026 00.00 – 20 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-19T00:00:00+07:00","end":"2026-12-20T05:30:00+07:00","researched":"20 Desember 2026, 05.25–06.15 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 16 media yang dikumpulkan dengan cara yang sama untuk semua media, bukan dari topik yang dipilih lebih dulu. Hari ini halaman indeks tidak dapat dibuka, sehingga judul diambil dari pencarian khusus situs per tanggal. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
