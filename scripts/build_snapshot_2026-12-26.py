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
TIR='https://tirto.id/'

SUHARYO_KU = a(KU,'Pimpin Misa Natal di Katedral, Kardinal Suharyo Soroti Maraknya Berita Bohong hingga Korupsi',KUM+'tri-vosa/pimpin-misa-natal-di-katedral-kardinal-suharyo-soroti-maraknya-berita-bohong-hingga-korupsi-28pdx0dtN4k')
EMAS_SIBER_KU = a(KU,'Populer: Bank Asia Waspada Serangan Siber; Harga Emas saat Natal',KUM+'tim-kumparan/populer-bank-asia-waspada-serangan-siber-harga-emas-saat-natal-28pl2n1pTkp')

topic('lalulintas','Libur Natal: one way ke Puncak dan Anyer–Cinangka, contraflow Japek dihentikan, Jasa Marga siapkan dua puncak arus balik','id','sosial','umum',[],
 ['Polri','Jasa Marga','Puncak','Anyer','Nataru'],
 'Hari Natal diwarnai lonjakan kendaraan ke kawasan wisata: polisi memberlakukan one way ke Puncak Bogor dan Anyer–Cinangka, sementara contraflow di Tol Jakarta–Cikampek ditiadakan karena lalu lintas lancar. Polri memantau arus dari udara, Jakarta meniadakan ganjil genap, dan Jasa Marga memprediksi dua puncak arus balik Nataru.',
 [a(K,'Libur Natal 2026, Polri Berlakukan One Way ke Puncak Bogor','https://nasional.kompas.com/read/2026/12/25/13214841/libur-natal-2026-polri-berlakukan-one-way-ke-puncak-bogor'),
  a(K,'One Way Menuju Jakarta Berakhir, Jalur Wisata Puncak Bogor Kembali Dibuka Dua Arah','https://regional.kompas.com/read/2026/12/25/180006878/one-way-menuju-jakarta-berakhir-jalur-wisata-puncak-bogor-kembali-dibuka'),
  a(KT,'Libur Natal, Polisi Berlakukan One Way ke Puncak, Arus Balik Mulai Diantisipasi','https://nasional.kontan.co.id/news/libur-natal-polisi-berlakukan-one-way-ke-puncak-arus-balik-mulai-diantisipasi'),
  a(CN,'Volume Kendaraan Meningkat, Polisi Terapkan One Way Arah Puncak',CNI+'nasional/20261225113026-20-1442866/volume-kendaraan-meningkat-polisi-terapkan-one-way-arah-puncak'),
  a(CN,'Polres Terapkan One Way Menuju Anyer-Cinangka Selama Libur Nataru',CNI+'nasional/20261225165410-20-1442946/polres-terapkan-one-way-menuju-anyer-cinangka-selama-libur-nataru'),
  a(CN,'Jalur Wisata Anyer Mulai Ramai Libur Pertama Natal 2026',CNI+'nasional/20261225175452-20-1442969/jalur-wisata-anyer-mulai-ramai-libur-pertama-natal-2026'),
  a(CN,'Lalu Lintas Lancar, Contraflow Ditiadakan di Tol Jakarta-Cikampek',CNI+'nasional/20261225100443-20-1442831/lalu-lintas-lancar-contraflow-ditiadakan-di-tol-jakarta-cikampek'),
  a(CN,'Pantauan Udara Arus Mudik Nataru di Hari Natal',CNI+'nasional/20261225135048-24-1442895/pantauan-udara-arus-mudik-nataru-di-hari-natal'),
  a(CN,'VIDEO: Lalu Lintas Jakarta Aman dan Lancar Saat Natal',CNI+'tv/20261225175832-400-1442967/video-lalu-lintas-jakarta-aman-dan-lancar-saat-natal'),
  a(KU,'Foto: Libur Natal, Antrean Kendaraan Mengular di Jalur Puncak Bogor',KUM+'magang-foto/foto-libur-natal-antrean-kendaraan-mengular-di-jalur-puncak-bogor-28phEz5jW9b'),
  a(KU,'Polri Pantau Arus Lalu Lintas melalui Udara pada Hari Natal 2026',KUM+'tim-kumparan/polri-pantau-arus-lalu-lintas-melalui-udara-pada-hari-natal-2026-28pfh4ek9C0'),
  a(KU,'Exit Tol Pasteur Ramai di Hari Natal, Didominasi Pelat Luar Bandung',KUM+'tri-vosa/exit-tol-pasteur-ramai-di-hari-natal-didominasi-pelat-luar-bandung-28pfJregJ1y'),
  a(L,'Rekayasa One Way Anyer-Cinangka Diterapkan Saat Libur Natal',L6+'news/read/8360173/rekayasa-one-way-anyer-cinangka-diterapkan-saat-libur-natal'),
  a(L,'Cek Kondisi Lalu Lintas Wisata Anyer Saat Libur Natal 2026',L6+'regional/read/8360132/cek-kondisi-lalu-lintas-wisata-anyer-saat-libur-natal-2026'),
  a(L,'Kecelakaan Beruntun di Tol MBZ, 4 Mobil Ringsek',L6+'news/read/8360180/kecelakaan-beruntun-di-tol-mbz-4-mobil-ringsek'),
  a(R,'19 Ribu Kendaraan Padati Jalur Puncak saat Libur Natal','https://visual.republika.co.id/berita/tqluus375/19-ribu-kendaraan-padati-jalur-puncak-saat-libur-natal'),
  a(A,'Jasamarga catat 126.725 kendaraan lintasi Tol MKTT pada libur perayaan Natal 2026','https://megapolitan.antaranews.com/berita/571466/jasamarga-catat-126725-kendaraan-lintasi-tol-mktt-pada-libur-perayaan-natal-2026'),
  a(TI,'Jasa Marga Prediksi Dua Puncak Arus Balik Nataru 2026/2027',TIR+'jasa-marga-prediksi-dua-puncak-arus-balik-nataru-20262027-ie8M'),
  a(C,'Jakarta Bebas Ganjil Genap Saat Natal & Tahun Baru, Catat Tanggalnya',CNB+'news/20261225044921-4-797123/jakarta-bebas-ganjil-genap-saat-natal-tahun-baru-catat-tanggalnya'),
  a(B,'Kota Bandung Mulai Dipadati Wisatawan, Pemkot Antisipasi Penumpukan Kendaraan','https://bandung.bisnis.com/read/20261225/549/2032112/kota-bandung-mulai-dipadati-wisatawan-pemkot-antisipasi-penumpukan-kendaraan')])

topic('misanatal','Ibadah Natal: Katedral Jakarta gelar tiga kali misa berdampingan dengan salat Jumat di Istiqlal, gereja di daerah dijaga aparat','id','sosial','umum',[],
 ['Katedral Jakarta','Masjid Istiqlal','Polri'],
 'Ribuan umat mengikuti tiga kali Misa Natal di Gereja Katedral Jakarta yang menyiapkan 5.000 kursi, sementara terowongan Katedral–Istiqlal dibuka karena Natal bertepatan dengan salat Jumat. Ibadah Natal juga digelar di GPIB Immanuel dan katedral di daerah dengan pengamanan polisi.',
 [a(L,'Suasana Misa Pagi Natal di Katedral Jakarta',L6+'news/read/8359939/suasana-misa-pagi-natal-di-katedral-jakarta'),
  a(L,'Gereja Katedral Jakarta Gelar Tiga Kali Misa Natal, Catat Jadwalnya',L6+'news/read/8359968/gereja-katedral-jakarta-gelar-tiga-kali-misa-natal-catat-jadwalnya'),
  a(L,'Sukacita Natal di Katedral Jakarta dan Boneka untuk Anak Panti',L6+'news/read/8360052/sukacita-natal-di-katedral-jakarta-dan-boneka-untuk-anak-panti'),
  a(KU,'Harapan Umat Katedral di Natal 2026: Indonesia Damai Sejahtera, Rakyatnya Bahagia',KUM+'tri-vosa/harapan-umat-katedral-di-natal-2026-indonesia-damai-sejahtera-rakyatnya-bahagia-28plhyff50G'),
  a(KU,'Hangatnya Natal di Katedral Jakarta: Ribuan Jemaat 3 Kali Misa hingga Boneka untuk Anak Panti Asuhan',KUM+'kumparannews/hangatnya-natal-di-katedral-jakarta-ribuan-jemaat-3-kali-misa-hingga-boneka-untuk-anak-panti-asuhan-28pce5kgmIC'),
  a(KU,'Misa Natal Ketiga di Katedral Jakarta Selesai, Tutup Rangkaian Ibadah Natal 2026',KUM+'muhammad-lutfan-darmawan/misa-natal-ketiga-di-katedral-jakarta-selesai-tutup-rangkaian-ibadah-natal-2026-28pmTaf9R0S'),
  SUHARYO_KU,
  a(KT,'Misa Natal di Katedral dan Shalat Jumat di Masjid Istiqlal Akan Digelar Berdampingan','https://regional.kontan.co.id/news/misa-natal-di-katedral-dan-shalat-jumat-di-masjid-istiqlal-akan-digelar-berdampingan'),
  a(KT,'Natal Bertepatan dengan Hari Jumat, Terowongan Katedral-Istiqlal Dibuka hingga 10.30','https://regional.kontan.co.id/news/natal-bertepatan-dengan-hari-jumat-terowongan-katedral-istiqlal-dibuka-hingga-1030'),
  a(K,'Misa Natal di Katedral Jakarta dan Shalat Jumat di Masjid Istiqlal Akan Digelar Berdampingan','https://megapolitan.kompas.com/read/2026/12/25/11311681/misa-natal-di-katedral-jakarta-dan-shalat-jumat-di-masjid-istiqlal-akan'),
  a(K,'Tinjau Natal di Katedral Bandung, Kapolrestabes: Kami Komitmen Beri Rasa Aman','https://bandung.kompas.com/read/2026/12/25/134022778/tinjau-natal-di-katedral-bandung-kapolrestabes-kami-komitmen-beri-rasa-aman'),
  a(K,'Pesan Natal dari Katedral Palembang, Romo Yohanes Ajak Umat Tebarkan Cahaya Kebaikan','https://regional.kompas.com/read/2026/12/25/140809078/pesan-natal-dari-katedral-palembang-romo-yohanes-ajak-umat-tebarkan-cahaya'),
  a(B,'Gereja Katedral Jakarta Gelar Tiga Kali Misa Natal 2026, Siapkan 5.000 Kursi','https://foto.bisnis.com/view/20261225/2032086/gereja-katedral-jakarta-gelar-tiga-kali-misa-natal-2026-siapkan-5000-kursi'),
  a(TI,'Suasana Natal di GPIB Immanuel, 3 Sesi Ibadah Digelar Hari Ini',TIR+'suasana-natal-di-gpib-immanuel-3-sesi-ibadah-digelar-hari-ini-ie8u'),
  a(TI,'Natal 2026, GPIB Immanuel Ajak Jemaat Jadi Terang bagi Bangsa',TIR+'natal-2026-gpib-immanuel-ajak-jemaat-jadi-terang-bagi-bangsa-ie8H'),
  a(CN,'VIDEO: Perayaan Natal di Lapangan Pancasila',CNI+'tv/20261225085648-400-1442801/video-perayaan-natal-di-lapangan-pancasila')])

topic('remisi','16.236 narapidana dan anak binaan terima remisi Natal, 167 langsung bebas','id','hukum','umum',['politik'],
 ['Ditjenpas','Remisi'],
 'Sebanyak 16.236 narapidana dan anak binaan menerima remisi dan pengurangan masa pidana khusus Natal 2026, dan 167 di antaranya langsung bebas. Pemberian remisi juga dilaporkan dari lapas di Jawa Barat, Sulawesi Tengah, Bengkulu dan Cikarang.',
 [a(A,'16.236 narapidana dan anak binaan terima remisi Natal',ANT+'5936939/16236-narapidana-dan-anak-binaan-terima-remisi-natal'),
  a(A,'261 warga binaan dan anak binaan di Sulteng terima remisi Natal','https://www.antaranews.com/video/5937035/261-warga-binaan-dan-anak-binaan-di-sulteng-terima-remisi-natal'),
  a(A,'Lapas Curup Bengkulu berikan remisi Natal kepada dua warga binaan','https://bengkulu.antaranews.com/berita/491132/lapas-curup-bengkulu-berikan-remisi-natal-kepada-dua-warga-binaan'),
  a(A,'Puluhan narapidana Lapas Cikarang terima remisi khusus Natal','https://megapolitan.antaranews.com/berita/571451/puluhan-narapidana-lapas-cikarang-terima-remisi-khusus-natal'),
  a(B,'16.236 Warga Binaan Terima Remisi Natal 2026, 167 Narapidana Langsung Bebas','https://kabar24.bisnis.com/read/20261225/16/2032077/16236-warga-binaan-terima-remisi-natal-2026-167-narapidana-langsung-bebas'),
  a(L,'16.236 Warga Binaan Dapat Remisi Natal',L6+'news/read/8360037/16236-warga-binaan-dapat-remisi-natal'),
  a(TI,'Natal 2026, 16.236 Napi dan Anak Binaan Terima Remisi-PMP Khusus',TIR+'natal-2026-16236-napi-dan-anak-binaan-terima-remisi-pmp-khusus-ie8C'),
  a(KU,'497 Napi di Jabar Terima Remisi Natal 2026, 5 Orang Langsung Bebas',KUM+'tri-vosa/497-napi-di-jabar-terima-remisi-natal-2026-5-orang-langsung-bebas-28pdlSLwj79')])

topic('pesannatal','Pesan Natal pejabat dan tokoh: Prabowo, Megawati, Dedi Mulyadi dan Menag serukan persatuan dan toleransi; Menhan hadiri Natal di Papua','id','politik','politik',['politik'],
 ['Prabowo Subianto','Megawati Soekarnoputri','Dedi Mulyadi','Kementerian Agama','Menhan','Papua'],
 'Presiden Prabowo mengajak masyarakat menjaga persatuan dan toleransi lewat ucapan Natal, Megawati menyebut Natal momentum memperjuangkan keadilan bagi kaum miskin, dan Gubernur Jabar Dedi Mulyadi menekankan toleransi. Menteri Agama dan jajaran Kemenag mengunjungi gereja, sementara Menhan salat Jumat lalu menghadiri perayaan Natal di Papua.',
 [a(KD,'Prabowo Sampaikan Ucapan Natal, Ajak Masyarakat Jaga Persatuan dan Toleransi','https://katadata.co.id/berita/nasional/6b2dbb5248e57/prabowo-sampaikan-ucapan-natal-ajak-masyarakat-jaga-persatuan-dan-toleransi'),
  a(K,'Megawati: Natal Momentum Perjuangkan Keadilan bagi Kaum Miskin dan Tertindas','https://nasional.kompas.com/read/2026/12/25/07495201/megawati-natal-momentum-perjuangkan-keadilan-bagi-kaum-miskin-dan-tertindas'),
  a(B,'KDM Berikan Pesan Perayaan Natal, Tekankan Jaga Toleransi di Jabar','https://bandung.bisnis.com/read/20261225/549/2032060/kdm-berikan-pesan-perayaan-natal-tekankan-jaga-toleransi-di-jabar'),
  a(A,'Kepala Bakom ajak masyarakat rawat perdamaian dan persaudaraan',ANT+'5937074/kepala-bakom-ajak-masyarakat-rawat-perdamaian-dan-persaudaraan'),
  a(A,'Menag kunjungi Keuskupan Agung Semarang saat perayaan Natal',ANT+'5937275/menag-kunjungi-keuskupan-agung-semarang-saat-perayaan-natal'),
  a(A,'Kemenag Kalsel kunjungi tiga gereja sampaikan salam persaudaraan Natal',ANT+'5936840/kemenag-kalsel-kunjungi-tiga-gereja-sampaikan-salam-persaudaraan-natal'),
  a(CN,'Menhan Salat Jumat dan Hadiri Natal di Papua, Singgung Toleransi',CNI+'nasional/20261225205150-12-1443007/menhan-salat-jumat-dan-hadiri-natal-di-papua-singgung-toleransi'),
  a(T,'Bagaimana Listyo Sigit Prabowo Merayakan Natal Tahun Ini','https://www.tempo.co/hukum/bagaimana-listyo-sigit-prabowo-merayakan-natal-tahun-ini-2311920')])

topic('suharyo','Pesan Natal Kardinal Suharyo: kritik indikator kemiskinan, nasib pekerja di era AI, pendekatan militer di Papua, hoaks dan korupsi','id','sosial','umum',['politik','ekonomi'],
 ['Kardinal Suharyo','Katedral Jakarta','Papua'],
 'Dalam Misa Natal di Katedral Jakarta, Kardinal Ignatius Suharyo meminta pemerintah mengevaluasi indikator kemiskinan dan pengangguran yang dinilainya tak sesuai realitas, mengingatkan agar efisiensi AI tidak mengabaikan pekerja, serta menyoroti hoaks dan korupsi. Ia juga menyebut pendekatan militer tidak sesuai untuk Papua.',
 [a(L,'Kardinal Suharyo Soroti Angka Statistik Kemiskinan Tak Sesuai Realitas',L6+'news/read/8360050/kardinal-suharyo-soroti-angka-statistik-kemiskinan-tak-sesuai-realitas'),
  a(L,'Kardinal Suharyo: Efisiensi AI Jangan Abaikan Nasib Pekerja',L6+'news/read/8360154/kardinal-suharyo-efisiensi-ai-jangan-abaikan-nasib-pekerja'),
  a(L,'Kardinal Suharyo Ajak Umat Hadirkan Terang dari Hal Kecil',L6+'news/read/8360075/kardinal-suharyo-ajak-umat-hadirkan-terang-dari-hal-kecil'),
  SUHARYO_KU,
  a(KD,'Kardinal Suharyo Minta Pemerintah Evaluasi Indikator Kemiskinan dan Pengangguran','https://katadata.co.id/berita/nasional/6b2e377cf3f0c/kardinal-suharyo-minta-pemerintah-evaluasi-indikator-kemiskinan-dan-pengangguran'),
  a(T,'Kardinal Suharyo: Pendekatan Militer Tak Sesuai di Papua','https://www.tempo.co/politik/kardinal-suharyo-pendekatan-militer-tak-sesuai-di-papua-2311966')])

topic('emas','Harga emas saat Natal: Antam dan produk Pegadaian naik, emas perhiasan turun','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian','Emas'],
 'Harga emas Antam, Galeri24 dan UBS kompak naik pada hari Natal, sementara harga emas perhiasan dilaporkan turun.',
 [a(D,'Harga Emas Antam 25 Desember 2026, Naik Saat Natal!','https://www.detik.com/jatim/berita/d-8813300/harga-emas-antam-25-desember-2026-naik-saat-natal'),
  a(C,'Senyum Natal! Harga Emas Antam Logam Mulia & Buyback Hari ini Naik',CNB+'research/20261225084607-128-797144/senyum-natal-harga-emas-antam-logam-mulia-buyback-hari-ini-naik'),
  a(C,'Kado Natal! Harga Emas Galeri 24, UBS, Antam-Antam Retro Terbang Semua',CNB+'research/20261225071029-128-797137/kado-natal-harga-emas-galeri-24-ubs-antam-antam-retro-terbang-semua'),
  a(K,'Harga Emas Antam Hari Ini 25 Desember 2026 Naik Tipis, Cek Daftarnya','https://money.kompas.com/read/2026/12/25/094925426/harga-emas-antam-hari-ini-25-desember-2026-naik-tipis-cek-daftarnya'),
  a(B,'Harga Emas Perhiasan Hari Ini Jum’at 25 Desember Turun','https://market.bisnis.com/read/20261225/235/2032053/harga-emas-perhiasan-hari-ini-jumat-25-desember-turun'),
  EMAS_SIBER_KU])

topic('wisatanatal','Libur Natal di Jakarta: warga padati Kota Tua, TMII dan Ancol, transportasi umum bertarif Rp1','id','sosial','umum',[],
 ['MRT Jakarta','Pemprov DKI','Jakarta'],
 'Warga Jakarta memanfaatkan libur Natal dengan mengunjungi Kota Tua, TMII dan Ancol meski diguyur hujan. Pemprov DKI menggratiskan sejumlah tempat wisata dan menerapkan tarif Rp1 untuk transportasi umum, sehingga MRT ramai penumpang.',
 [a(D,'Cek di Sini! Daftar Tempat Wisata Gratis dan Transum Rp 1 Hari Ini','https://news.detik.com/berita/d-8813002/cek-di-sini-daftar-tempat-wisata-gratis-dan-transum-rp-1-hari-ini'),
  a(CN,'Libur Natal, Warga Ramai-ramai Naik MRT Berbekal Tarif Rp1',CNI+'nasional/20261225134258-20-1442894/libur-natal-warga-ramai-ramai-naik-mrt-berbekal-tarif-rp1'),
  a(KU,'Meski Diguyur Hujan, Wisatawan Tetap Padati Kota Tua saat Libur Natal',KUM+'muhammad-lutfan-darmawan/meski-diguyur-hujan-wisatawan-tetap-padati-kota-tua-saat-libur-natal-28pjgSiVA4I'),
  a(A,'Pertunjukan Tari Kecak hibur pengunjung TMII pada hari raya Natal',ANT+'5937512/pertunjukan-tari-kecak-hibur-pengunjung-tmii-pada-hari-raya-natal'),
  a(R,'Atraksi Santa Feeding Show Meriahkan Libur Natal di Sea World Ancol','https://visual.republika.co.id/berita/tqlv4y375/atraksi-santa-feeding-show-meriahkan-libur-natal-di-sea-world-ancol')])

topic('cuaca','Cuaca buruk saat libur Natal: BMKG peringatkan gelombang 6 meter, kapal nelayan Muara Angke menumpuk, banjir dan abrasi di luar Jawa','id','sosial','umum',[],
 ['BMKG','BNPB','Nataru'],
 'BMKG memperingatkan gelombang tinggi hingga 6 meter sehingga ratusan kapal nelayan di Muara Angke tertahan, sementara banjir dan abrasi melanda sejumlah wilayah di luar Jawa. BNPB meminta pemerintah daerah memetakan risiko banjir dan longsor di kawasan wisata selama libur Nataru.',
 [a(C,'Peringatan BMKG: Waspada Gelombang Tinggi 6 Meter',CNB+'news/20261225113411-4-797174/peringatan-bmkg-waspada-gelombang-tinggi-6-meter'),
  a(C,'Cuaca Buruk, Ratusan Kapal Nelayan Muara Angke Menumpuk',CNB+'news/20261225091244-7-797160/cuaca-buruk-ratusan-kapal-nelayan-muara-angke-menumpuk'),
  a(L,'Banjir hingga Abrasi Pantai Landa Sejumlah Wilayah Luar Jawa',L6+'news/read/8360155/banjir-hingga-abrasi-pantai-landa-sejumlah-wilayah-luar-jawa'),
  a(KT,'BNPB Minta Pemda Petakan Risiko Banjir & Longsor di Kawasan Wisata Saat Libur Nataru','https://nasional.kontan.co.id/news/bnpb-minta-pemda-petakan-risiko-banjir-longsor-di-kawasan-wisata-saat-libur-nataru')])

topic('angkutan','Penumpang angkutan umum naik selama libur Natal: tiket kereta Nataru terjual 93%, LRT Sumsel tambah perjalanan','id','ekonomi','umum',['ekonomi'],
 ['KAI','Kemenhub','Nataru'],
 'Jumlah penumpang angkutan umum meningkat selama libur Natal; tiket kereta api periode Nataru hampir habis dengan keterisian 93,26%. LRT Sumsel menambah delapan perjalanan, dan program mudik motor gratis Kemenhub tetap diminati.',
 [a(TI,'Tiket Kereta Api Nataru 2026 Hampir Ludes, Terjual 93,26 Persen',TIR+'tiket-kereta-api-nataru-2026-hampir-ludes-terjual-9326-persen-ie8R'),
  a(TI,'Bukan Sekadar Gratis, Mengapa Pemudik Betah Ikut Motis Nataru?',TIR+'bukan-sekadar-gratis-mengapa-pemudik-betah-ikut-motis-nataru-ie8S'),
  a(T,'Penumpang Angkutan Umum Meningkat selama Libur Natal 2026','https://www.tempo.co/ekonomi/penumpang-angkutan-umum-meningkat-selama-libur-natal-2026-2311976'),
  a(A,'LRT Sumsel tambah delapan perjalanan selama libur Natal 2026',ANT+'5937452/lrt-sumsel-tambah-delapan-perjalanan-selama-libur-natal-2026')])

topic('natalistana','Semarak Natal di depan Istana Merdeka: atraksi Santa Claus terbang','id','sosial','umum',[],
 ['Istana Merdeka'],
 'Perayaan Natal di halaman dan seberang Istana Merdeka dimeriahkan atraksi Santa Claus terbang yang menarik pengunjung.',
 [a(A,'Santa Claus terbang meriahkan Hari Natal di depan Istana Merdeka','https://antaranews.com/berita/5937566/santa-claus-terbang-meriahkan-hari-natal-di-depan-istana-merdeka'),
  a(KU,'Foto: Semarak Natal di Halaman Istana Merdeka',KUM+'dzaki-fadilah-1769404930948412040/foto-semarak-natal-di-halaman-istana-merdeka-28pofQrqX8T'),
  a(R,'Semarak Natal di Seberang Istana Merdeka','https://visual.republika.co.id/berita/tqm16j375/semarak-natal-di-seberang-istana-merdeka')])

topic('siber','Waspada serangan siber dan penipuan digital selama Nataru: Kemkomdigi dan perbankan beri peringatan','id','teknologi','umum',[],
 ['Kemkomdigi','Perbankan','Nataru'],
 'Kemkomdigi mewaspadai peningkatan serangan siber selama Natal dan Tahun Baru di tengah ancaman global yang meningkat, sementara bank-bank mengimbau nasabah mewaspadai modus penipuan digital.',
 [a(KD,'Kemkomdigi Waspadai Serangan Siber saat Nataru, Ancaman Global 2026 Meningkat','https://katadata.co.id/berita/nasional/6b2dcfb16f274/kemkomdigi-waspadai-serangan-siber-saat-nataru-ancaman-global-2026-meningkat'),
  EMAS_SIBER_KU,
  a(C,'Libur Nataru, bank bjb Imbau Nasabah Waspadai Modus Penipuan Digital',CNB+'news/20261225104446-4-797169/libur-nataru-bank-bjb-imbau-nasabah-waspadai-modus-penipuan-digital')])

topic('bts','Tiket tambahan konser BTS di Jakarta dijual, lightstick raksasa hadir di SCBD','id','hiburan','umum',[],
 ['BTS'],
 'Penjualan tiket tambahan konser BTS di Jakarta dibuka Jumat malam pukul 19.00 WIB, sementara lightstick BTS raksasa dipasang di kawasan SCBD.',
 [a(C,'Link Tiket Tambahan Konser BTS Dibuka Jam 19.00 WIB',CNB+'tech/20261225183031-37-797228/link-tiket-tambahan-konser-bts-dibuka-jam-1900-wib'),
  a(CN,'Siap-siap War! Tiket Tambahan Konser BTS di Jakarta Dijual Malam Ini','https://cnnindonesia.com/hiburan/20261225190538-227-1442987/siap-siap-war-tiket-tambahan-konser-bts-di-jakarta-dijual-malam-ini'),
  a(L,'Lightstick BTS Raksasa Hadir di Kawasan SCBD','https://liputan6.com/photo/read/8360202/lightstick-bts-raksasa-hadir-di-kawasan-scbd')])

topic('iranminyak','Ancaman Trump terhadap Iran dan serangan tanker di Selat Hormuz jaga harga minyak di kisaran US$90','world','energi','energi',['energi','ekonomi'],
 ['Iran','Donald Trump','Selat Hormuz','Brent'],
 'Trump kembali mengancam Iran sehingga prospek perang pada 2027 menjadi sorotan, sementara serangan terhadap kapal tanker di Selat Hormuz berlanjut. Harga minyak dunia bertahan di sekitar US$90 per barel saat Natal.',
 [a(AJ,'As Trump again threatens Iran, what are the war’s prospects in 2027?','https://www.aljazeera.com/news/2026/12/25/as-trump-again-threatens-iran-what-are-the-wars-prospects-in-2027'),
  a(KT,'Harga Minyak Bertahan di US$ 90, Serangan Kapal Tanker di Selat Hormuz Berlanjut','https://internasional.kontan.co.id/news/harga-minyak-bertahan-di-us-90-serangan-kapal-tanker-di-selat-hormuz-berlanjut'),
  a(C,'Natal di Tengah Ancaman Perang, Harga Minyak Dunia Masih Panas',CNB+'research/20261225072618-128-797138/natal-di-tengah-ancaman-perang-harga-minyak-dunia-masih-panas')])

topic('s400','Turki disebut segera kirim sistem rudal S-400 buatan Rusia ke Indonesia','id','geopolitik','politik',['politik'],
 ['Turki','Rusia','S-400','Kementerian Pertahanan'],
 'Turki dikabarkan akan mengirim sistem pertahanan udara S-400 buatan Rusia miliknya ke Indonesia; media Jerman menilai langkah itu cara Turki menghindari sanksi AS.',
 [a(C,'Turki Kirim Sistem Rudal S-400 Rusia ke RI Beberapa Jam Lagi','https://cnbcindonesia.com/news/20261225042313-4-797121/turki-kirim-sistem-rudal-s-400-rusia-ke-ri-beberapa-jam-lagi'),
  a(T,'Solusi Sanksi AS, Rudal Rusia S-400 milik Turki Menuju Indonesia?','https://www.tempo.co/internasional/dw/solusi-sanksi-as-rudal-rusia-s-400-milik-turki-menuju-indonesia-12804')])

topic('ukraina','Gencatan senjata Natal Rusia–Ukraina dipatuhi meski saling tuduh, Rusia gempur Ukraina sebelumnya','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina'],
 'Rusia dan Ukraina disebut mematuhi gencatan senjata Natal meskipun saling tuduh, setelah Rusia melancarkan serangan besar sebelum gencatan berlaku dan mengklaim sedang menang.',
 [a(T,'Rusia-Ukraina Patuhi Gencatan Senjata Natal, Meski Saling Tuduh','https://www.tempo.co/internasional/dw/rusia-ukraina-patuhi-gencatan-senjata-natal-meski-saling-tuduh-12803'),
  a(AJ,'Russia launches blitz on Ukraine before ceasefire, insists it is winning','https://www.aljazeera.com/news/2026/12/25/russia-launches-blitz-on-ukraine-before-ceasefire-insists-it-is-winning')])

topic('amranpapua','Wapres Amran berada di Papua saat Natal: rapat dengan Bupati Yalimo, tekankan kekayaan Papua untuk kesejahteraan warga','id','politik','politik',['politik','ekonomi'],
 ['Wapres Amran','Papua'],
 'Wakil Presiden Amran menggelar rapat dengan Bupati Yalimo pada hari Natal membahas program prioritas, dan menegaskan kekayaan Papua harus menjadi sumber kesejahteraan warganya.',
 [a(C,'Amran: Kekayaan Papua Harus Jadi Sumber Kesejahteraan Warganya',CNB+'news/20261225095859-4-797156/amran-kekayaan-papua-harus-jadi-sumber-kesejahteraan-warganya'),
  a(KU,'Di Hari Natal, Wapres Amran Gelar Rapat dengan Bupati Yalimo, Bahas Program Prioritas 2 Tahap',KUM+'tri-vosa/di-hari-natal-wapres-amran-gelar-rapat-dengan-bupati-yalimo-bahas-program-prioritas-2-tahap-28pitoqshto')])

topic('sawit','Harga CPO tertinggi dalam dua bulan, ekspor sawit 2026 diperkirakan Rp728 triliun','id','ekonomi','ekonomi',['ekonomi'],
 ['CPO','Sawit'],
 'Harga minyak sawit mentah (CPO) mencapai level tertinggi dalam dua bulan, sementara nilai ekspor sawit 2026 diperkirakan mencapai Rp728 triliun atau naik 23,3%.',
 [a(C,'Harga CPO Tertinggi 2 Bulan, Pengusaha Sawit Kipas-Kipas Duit di Natal',CNB+'research/20261225095927-128-797157/harga-cpo-tertinggi-2-bulan-pengusaha-sawit-kipas-kipas-duit-di-natal'),
  a(B,'Ekspor Sawit Bisa Capai Rp728 Triliun pada 2026, Naik 23,3%','https://market.bisnis.com/read/20261225/94/2032034/ekspor-sawit-bisa-capai-rp728-triliun-pada-2026-naik-233')])

topic('palestina','Israel–Palestina: puluhan warga Gaza tewas, Israel kaji 1.047 unit permukiman di Tepi Barat','world','geopolitik','politik',['politik'],
 ['Israel','Gaza','Tepi Barat'],
 'Puluhan warga Gaza dilaporkan tewas sejak Eisenkot memimpin Israel, termasuk menjelang Natal, sementara Israel mengkaji pembangunan 1.047 unit permukiman ilegal di Tepi Barat.',
 [a(C,'60 Warga Gaza Tewas Usai Eisenkot Pimpin Israel, 38 Wafat Jelang Natal',CNB+'news/20261225080712-4-797140/60-warga-gaza-tewas-usai-eisenkot-pimpin-israel-38-wafat-jelang-natal'),
  a(A,'Israel kaji pembangunan 1.047 unit permukiman ilegal di Tepi Barat',ANT+'5937506/israel-kaji-pembangunan-1047-unit-permukiman-ilegal-di-tepi-barat')])

topic('sekolahrakyat','Siswa Sekolah Rakyat tenggelam di sungai, Mensos gelar doa bersama dan perketat pengawasan','id','sosial','umum',['politik'],
 ['Mensos','Sekolah Rakyat'],
 'Menteri Sosial menggelar doa bersama untuk siswa Sekolah Rakyat yang meninggal tenggelam di sungai dan memperkuat pengawasan Sekolah Rakyat di Banyuwangi.',
 [a(A,'Mensos gelar doa bersama untuk siswa SR meninggal tenggelam di sungai','https://antaranews.com/berita/5937653/mensos-gelar-doa-bersama-untuk-siswa-sr-meninggal-tenggelam-di-sungai'),
  a(B,'Mensos Perkuat Pengawasan Sekolah Rakyat Banyuwangi','https://foto.bisnis.com/view/20261225/2032142/mensos-perkuat-pengawasan-sekolah-rakyat-banyuwangi')])

topic('korsel','Pemakzulan Ketua Mahkamah Agung Korea Selatan picu demo besar mahasiswa','world','geopolitik','politik',['politik'],
 ['Korea Selatan'],
 'Pemakzulan Ketua Mahkamah Agung Korea Selatan memicu demonstrasi besar mahasiswa, yang juga diwarnai kecemasan soal dampak AI terhadap lapangan kerja.',
 [a(TI,'Kronologi Pemakzulan Ketua MA Korea hingga Picu Demo Mahasiswa',TIR+'kronologi-pemakzulan-ketua-mahkamah-agung-korea-selatan-hingga-picu-demo-besar-mahasiswa-ie8T'),
  a(NK,'AI anxiety adds edge to South Korea\'s student protest against judge impeachment','https://asia.nikkei.com/spotlight/society/ai-anxiety-adds-edge-to-south-korea-s-student-protest-against-judge-impeachment')])

radar = [
 {"o":"CNBC Indonesia","t":"Amankan Pasokan Energi Nataru, PHE Perkuat Operasi di Jawa Barat","u":"https://www.cnbcindonesia.com/news/20261225092740-4-797153/amankan-pasokan-energi-nataru-phe-perkuat-operasi-di-jawa-barat"},
 {"o":"Bisnis Indonesia","t":"Mesin Pertumbuhan Baru Pertamina Geothermal (PGEO) Lewat Optimalisasi Aset","u":"https://ekonomi.bisnis.com/read/20261225/44/2032070/mesin-pertumbuhan-baru-pertamina-geothermal-pgeo-lewat-optimalisasi-aset"},
 {"o":"Bisnis Indonesia","t":"RKAB Batu Bara 2027 Dipangkas, Saham Emiten Ini Berpeluang Cuan","u":"https://market.bisnis.com/read/20261225/192/2032096/rkab-batu-bara-2027-dipangkas-saham-emiten-ini-berpeluang-cuan"},
 {"o":"Bisnis Indonesia","t":"Tarif Ekspor DSI 0,5% Bayangi Margin ITMG, SMAR, BUMI, hingga Adaro","u":"https://premium.bisnis.com/read/20261225/656/2032039/tarif-ekspor-dsi-05-bayangi-margin-itmg-smar-bumi-hingga-adaro"},
 {"o":"Bisnis Indonesia","t":"Daftar Harga BBM Terbaru 25 Desember 2026, Mana Paling Murah?","u":"https://ekonomi.bisnis.com/read/20261225/44/2032047/daftar-harga-bbm-terbaru-25-desember-2026-mana-paling-murah"},
 {"o":"Kontan","t":"PLN Siapkan Infrastruktur Listrik untuk Elektrifikasi 2.000 Bus di Jakarta","u":"https://industri.kontan.co.id/news/pln-siapkan-infrastruktur-listrik-untuk-elektrifikasi-2000-bus-di-jakarta"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 25 Desember 2026" dan "Jumat (25/12/2026)")'
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 25 Desember 2026" dan "Jumat (25/12/2026)")'
NAS = '; ditambah pencarian "nasional Jumat 25 Desember 2026" (sebagian besar artikel kalender lama dan diabaikan)'
vias = {
 'antara':(FETCH+NAS+'; ID artikel sebelum 5936800 (24 Des) dan artikel kanal daerah yang tanggalnya tidak jelas diabaikan',False,False),
 'detik':(FETCH+NAS+'; judul dengan ID artikel sebelum d-8812900 (24 Des atau lebih lama) dan artikel kalender diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261225 diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel sebelum 8359900 (24 Des) diabaikan',False,False),
 'kumparan':(FETCH+'; artikel ber-ID huruf besar (24 Des) serta artikel jadwal/kalender diabaikan',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261225 diabaikan',False,False),
 'katadata':(FETCH+'; waktu terbit dibaca dari ID artikel, artikel sebelum 25 Des 00.00 WIB, artikel kalender dan peringatan cuaca otomatis databoks diabaikan',False,False),
 'republika':(FETCH+'; artikel ber-ID tqk (24 Des atau tanggal tidak pasti) diabaikan',False,False),
 'kompas':(SRCH+NAS+'; URL bertanggal sebelum 2026/12/25 diabaikan',False,False),
 'tempo':(SRCH+'; artikel ber-ID sebelum 2311900 dan halaman tag/arsip diabaikan',False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat sehingga diabaikan; artikel ber-ID lama diabaikan',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai hanya bila judul jelas merujuk 25 Des; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261225 diabaikan',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti pencarian khusus situs "news December 25 2026" (URL bertanggal 2026/12/25)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs "news December 25 2026"; hasil bertanggal 24 Des waktu AS tidak diberitakan media lain',False,False),
 'nikkei':('Satu pencarian khusus situs "news December 25 2026"; judul tanpa tanggal di URL',False,False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
}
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
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia','Natal')]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={x['u'] for t in T_ for x in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.430","unit":"/US$","change":"menguat","dir":"up","note":"Penutupan Kamis 24 Des menurut judul berita Kontan (\"Rupiah Ditutup Menguat ke Rp 18.430 per Dolar AS\"); pasar valas domestik libur pada hari Natal 25 Des sehingga belum ada penutupan baru. Persentase perubahan tidak tercantum di judul dan isi halaman tidak dapat dibuka pada run ini","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18430-per-dolar-as-kamis-2412-ini-gerak-valas-asia"},
 {"label":"IHSG","value":"5.189,2","unit":"","change":"+0,05%","dir":"up","note":"Penutupan Rabu 23 Des (CNBC Indonesia), hari bursa terakhir sebelum libur Natal; BEI libur 24–25 Des sesuai jadwal libur bursa yang diberitakan Bisnis dan Kontan","src":"https://www.cnbcindonesia.com/market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892"},
 {"label":"Brent","value":"US$90,34","unit":"/barel","change":"≈ stagnan","dir":"flat","note":"Angka terakhir yang tercantum di judul berita Kontan (Kamis 24 Des, \"Brent ke US$ 90,34 per Barel\"). Judul Kontan berikutnya menyebut harga minyak \"bertahan di US$ 90\" di tengah serangan tanker di Selat Hormuz, dan CNBC Indonesia (25 Des) menulis harga minyak \"masih panas\"; angka penutupan persis tidak tercantum di judul dan isi halaman tidak dapat dibuka","src":"https://internasional.kontan.co.id/news/harga-minyak-bertahan-di-us-90-serangan-kapal-tanker-di-selat-hormuz-berlanjut"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia; tidak ada RDG dalam jendela ini (25 Des libur Natal) dan tidak ditemukan berita perubahan BI-Rate sesudahnya","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian "berita 25 Desember 2026" yang berhasil (3 ditolak) + 11 pencarian "Jumat (25/12/2026)" + 3 pencarian "nasional Jumat 25 Desember 2026" + 2 pencarian tambahan "Jumat (25/12/2026)" (Tirto, Katadata); masing-masing ±10 judul (CNN 9)
headlinesRead = 32*10 - 1
dropped = ['Rapat Prabowo di Hambalang (lanjutan topik kemarin) — dalam jendela ini hanya Katadata yang pasti bertanggal 25 Des; versi Kontan dan Republika tidak bertanggal jelas',
           'Pelamar CPNS 2026 tembus 3,57 juta — hanya CNBC Indonesia',
           'Kapolresta Jambi diperiksa Mabes Polri soal barang bukti sabu — hanya Kompas',
           'Syarat Operasi Militer Selain Perang TNI setelah putusan MK — hanya Tempo',
           'Pengesahan FPI baru — hanya Tempo',
           'KISP usul pilkada berjenjang — hanya Katadata',
           'Paus Leo XIV serukan damai Natal — hanya Tempo',
           'Desak-desakan acara amal Natal di Nigeria tewaskan 19 orang dan serangan udara di pelabuhan BBM Yaman — hanya Al Jazeera',
           'RUU kontrol ekspor cip AI AS dan perpanjangan gencatan dagang China–AS — hanya Bloomberg',
           'Kebocoran nomor identitas 9.000 warga Jepang — hanya Nikkei Asia']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.')
new=dict(old)
new.update({
 "updated":"2026-12-26T06:20:00+07:00",
 "updatedLabel":"Sabtu, 26 Desember 2026 · 06.20 WIB",
 "window":"Jendela berita: 25 Des 2026 00.00 – 26 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-25T00:00:00+07:00","end":"2026-12-26T05:30:00+07:00","researched":"26 Desember 2026, 05.23–06.20 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
