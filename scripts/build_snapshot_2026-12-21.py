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
KDA='https://katadata.co.id/berita/'
TIR='https://tirto.id/'
TMP='https://www.tempo.co/'
KUM='https://kumparan.com/'
L6='https://www.liputan6.com/'
KOM='https://nasional.kompas.com/read/2026/12/20/'
REP='https://news.republika.co.id/berita/'
BIS='https://bola.bisnis.com/read/20261220/'

topic('hambalang','Prabowo rapat terbatas di Hambalang, pastikan pasokan BBM, elpiji, dan listrik aman selama Nataru','id','energi','politik',['politik','energi'],
 ['Prabowo Subianto','Nataru','Bahlil Lahadalia'],
 'Presiden Prabowo memanggil sejumlah menteri, antara lain Menteri ESDM Bahlil Lahadalia dan Wamenkeu Suahasil Nazara, ke Hambalang untuk memastikan pasokan BBM, elpiji, dan listrik siap menjelang Natal dan Tahun Baru. Rapat juga membahas mitigasi cuaca ekstrem dan keamanan daerah selama libur.',
 [a(A,'Prabowo ratas di Hambalang pastikan pasokan energi siap jelang Nataru',ANT+'5929988/prabowo-ratas-di-hambalang-pastikan-pasokan-energi-siap-jelang-nataru'),
  a(D,'Rapat di Hambalang, Prabowo Minta Kesiapan BBM hingga Listrik Jelang Nataru','https://news.detik.com/berita/d-8806628/rapat-di-hambalang-prabowo-minta-kesiapan-bbm-hingga-listrik-jelang-nataru'),
  a(K,'Prabowo Rapat soal Pasokan BBM dan Elpiji untuk Natal dan Tahun Baru',KOM+'21523981/prabowo-rapat-soal-pasokan-bbm-dan-elpiji-untuk-natal-dan-tahun-baru'),
  a(C,'Prabowo Panggil Bahlil-Suahasil ke Hambalang, Bahas Kesiapan Nataru',CNB+'news/20261220220217-4-795797/prabowo-panggil-bahlil-suahasil-ke-hambalang-bahas-kesiapan-nataru'),
  a(CN,'Prabowo Ratas di Hambalang Bahas Kesiapan Pasokan Energi Saat Nataru',CNI+'nasional/20261220221840-32-1441180/prabowo-ratas-di-hambalang-bahas-kesiapan-pasokan-energi-saat-nataru'),
  a(B,'Prabowo Pantau Persiapan Natal dan Tahun Baru, Keamanan Daerah Jadi Perhatian','https://kabar24.bisnis.com/read/20261220/15/2030958/prabowo-pantau-persiapan-natal-dan-tahun-baru-keamanan-daerah-jadi-perhatian'),
  a(TI,'Prabowo Panggil Para Menteri, Mitigasi Cuaca Ekstrem saat Nataru',TIR+'prabowo-panggil-para-menteri-mitigasi-cuaca-ekstrem-saat-libur-nataru-ie13')])

topic('angkutan','Arus libur Nataru mulai naik: penumpang angkutan umum melonjak, kendaraan di Merak bertambah','id','sosial','umum',[],
 ['Kemenhub','Nataru'],
 'Memasuki H-7 Natal, penumpang kereta, kapal, dan angkutan umum lain mulai melonjak, antrean kendaraan di Pelabuhan Merak bertambah, dan Pelabuhan Tanjung Perak bersiap melayani 120 ribu penumpang. Menhub meminta operator mengantisipasi cuaca ekstrem di 16 provinsi, sementara jalur tol fungsional disiapkan.',
 [a(A,'Menhub minta antisipasi cuaca ekstrem demi kelancaran Natal-Tahun Baru',ANT+'5929850/menhub-minta-antisipasi-cuaca-ekstrem-demi-kelancaran-natal-tahun-baru'),
  a(A,'Jasa Raharja imbau masyarakat pastikan kesiapan perjalanan Natal-Tahun Baru','https://megapolitan.antaranews.com/berita/570719/jasa-raharja-imbau-masyarakat-pastikan-kesiapan-perjalanan-natal-tahun-baru'),
  a(C,'Jelang Libur Natal & Tahun Baru, Angkutan Umum Mulai Diserbu',CNB+'news/20261220094503-4-795707/jelang-libur-natal-tahun-baru-angkutan-umum-mulai-diserbu'),
  a(KT,'Libur Nataru 2026/2027, Menhub Imbau Antisipasi Cuaca Ekstrem di 16 Provinsi','https://nasional.kontan.co.id/news/libur-nataru-20262027-menhub-imbau-antisipasi-cuaca-ekstrem-di-16-provinsi'),
  a(T,'Penumpang Angkutan Umum Naik Memasuki H-7 Natal',TMP+'ekonomi/penumpang-angkutan-umum-naik-memasuki-h-7-natal-2311069'),
  a(L,'Awal Libur Nataru, Penumpang KAI Daop 9 Jember Melonjak',L6+'regional/read/8357276/awal-libur-nataru-penumpang-kai-daop-9-jember-melonjak'),
  a(L,'Jelang Natal, Lonjakan Kendaraan di Merak Mulai Terlihat',L6+'regional/read/8357434/jelang-natal-lonjakan-kendaraan-di-merak-mulai-terlihat'),
  a(R,'Pelabuhan Tanjung Perak Bersiap Layani 120 Ribu Penumpang Nataru','https://visual.republika.co.id/berita/tqclvk375/pelabuhan-tanjung-perak-bersiap-layani-120-ribu-penumpang-nataru'),
  a(TI,'Daftar Tol dan Jalur Fungsional Jawa saat Nataru, Ada Kelok 18',TIR+'daftar-tol-dan-jalur-fungsional-jawa-saat-nataru-ada-kelok-18-ie2m'),
  a(KU,'Populer: 176 Ribu Kendaraan Tinggalkan Jabotabek Jelang Nataru; Stok Beras Capai 13,85 Juta Ton',KUM+'tim-kumparan/populer-176-ribu-kendaraan-tinggalkan-jabotabek-jelang-nataru-stok-beras-capai-13-85-juta-ton-28nmNGOxcAC')])

topic('cuaca','BMKG peringatkan hujan lebat saat Nataru; banjir bandang, puting beliung, dan banjir landa sejumlah daerah','id','sosial','umum',[],
 ['BMKG','Hujan lebat'],
 'BMKG memperingatkan potensi hujan sangat lebat dan gelombang tinggi di banyak wilayah selama libur Nataru, termasuk Jakarta hingga Senin. BNPB mencatat banjir dan cuaca ekstrem di enam daerah; banjir bandang di Sijunjung menewaskan satu warga dan memutus jembatan, sementara puting beliung melanda Demak dan banjir merendam Majalaya.',
 [a(C,'Catat, Ini Daerah Berpotensi Hujan-Gelombang Tinggi saat Nataru 2026',CNB+'news/20261220101514-4-795724/catat-ini-daerah-berpotensi-hujan-gelombang-tinggi-saat-nataru-2026'),
  a(CN,'Waspada Hujan Sangat Lebat Hari Ini, Cek Daftar Wilayahnya',CNI+'teknologi/20261220001133-641-1440982/bmkg-ungkap-potensi-hujan-lebat-di-21-wilayah-hari-ini'),
  a(R,'BMKG: Jakarta Masih Berpotensi Hujan Lebat Hingga Senin',REP+'tqciry328/bmkg-jakarta-masih-berpotensi-hujan-lebat-hingga-senin'),
  a(R,'Banjir Rendam Kawasan Sapan Majalaya, Arus Lalu Lintas Terhambat','https://visual.republika.co.id/berita/tqcle2375/banjir-rendam-kawasan-sapan-majalaya-arus-lalu-lintas-terhambat'),
  a(T,'BMKG Forecasts Rain Across Jakarta on Sunday Afternoon','https://en.tempo.co/amp/2125998/bmkg-forecasts-rain-across-jakarta-on-sunday-afternoon'),
  a(TI,'BNPB: Banjir dan Cuaca Ekstrem Landa 6 Daerah, 1 Balita Tewas',TIR+'bnpb-banjir-dan-cuaca-ekstrem-landa-6-daerah-1-balita-tewas-ie2p'),
  a(K,'Banjir Bandang Terjang 7 Nagari di Sijunjung, 1 Warga Tewas dan Jembatan Putus','https://regional.kompas.com/read/2026/12/20/222405478/banjir-bandang-terjang-7-nagari-di-sijunjung-1-warga-tewas-dan-jembatan'),
  a(K,'Detik-detik Dua Pusaran Puting Beliung Menyatu di Demak, Warga: Muter Kayak Helikopter','https://regional.kompas.com/read/2026/12/20/195838978/detik-detik-dua-pusaran-puting-beliung-menyatu-di-demak-warga-muter-kayak'),
  a(KU,'Cuaca Hari Ini: Jakarta Diprediksi Hujan Ringan, Bekasi Hujan Petir',KUM+'jonathan-nathaniel/cuaca-hari-ini-jakarta-diprediksi-hujan-ringan-bekasi-hujan-petir-28nUbMqxxHR')])

topic('enji','Enji ditahan, Puslabfor geledah rumahnya; penyebab tewasnya bos showroom masih diselidiki','id','hukum','umum',[],
 ['Enji Baskoro','Polda Metro Jaya'],
 'Polda Metro Jaya menahan Enji, putra mantan Kapolri, sebagai tersangka kepemilikan senjata api ilegal. Puslabfor Polri menggeledah enam ruangan di rumahnya, Kompolnas memaparkan temuannya, dan polisi mengumpulkan rekaman CCTV, sementara keterangan tetangga dan dugaan bunuh diri korban masih dipertanyakan.',
 [a(K,'Tetangga Sempat Lihat Enji di Mercy Hijau Bersama Wanita Sebelum Bos Showroom Tewas','https://megapolitan.kompas.com/read/2026/12/20/19222471/tetangga-sempat-lihat-enji-di-mercy-hijau-bersama-wanita-sebelum-bos'),
  a(L,'Kompolnas Beberkan Hasil Temuan Usai Sambangi Rumah Enji',L6+'news/read/8357399/kompolnas-beberkan-hasil-temuan-usai-sambangi-rumah-enji'),
  a(L,'Puslabfor Polri Geledah 6 Ruangan di Rumah Enji, Ini Hasilnya',L6+'news/read/8357467/puslabfor-polri-geledah-6-ruangan-di-rumah-enji-ini-hasilnya'),
  a(L,'Enji Ditahan di Rutan Polda Metro Jaya',L6+'news/read/8357344/enji-ditahan-di-rutan-polda-metro-jaya'),
  a(CN,'Jadi Tersangka Senpi Ilegal, Enji Anak Eks Kapolri Ditahan di Polda',CNI+'nasional/20261220122330-12-1441063/jadi-tersangka-senpi-ilegal-enji-anak-eks-kapolri-ditahan-di-polda'),
  a(KU,'Kasus Kematian Steven di Rumah Enji: Polisi Kumpulkan Rekaman CCTV dari Pintu Masuk hingga Lokasi',KUM+'kumparannews/kasus-kematian-steven-di-rumah-enji-polisi-kumpulkan-rekaman-cctv-dari-pintu-masuk-hingga-lokasi-28niytVtlSz'),
  a(KD,'Bos Showroom Tewas di Rumah Enji, Mengapa Polisi Sebut Bunuh Diri?',KDA+'nasional/6b276f1edd1b1/bos-showroom-tewas-di-rumah-enji-mengapa-polisi-sebut-bunuh-diri')])

topic('kaltim','OTT Kejagung di Kaltim: adik Gubernur Rudy Mas\'ud jadi tersangka korupsi pengadaan alkes','id','hukum','politik',['politik'],
 ['Kejaksaan Agung','Kalimantan Timur'],
 'Kejaksaan Agung menggelar operasi tangkap tangan di Kalimantan Timur dan menetapkan adik Gubernur Rudy Mas\'ud sebagai tersangka dugaan pengaturan tender alat kesehatan, dengan barang bukti uang Rp1 miliar. Kejagung memeriksa 10 saksi dan menggeledah empat lokasi, sementara Golkar Kaltim membebastugaskan bendaharanya.',
 [a(K,'OTT di Kaltim, Kejagung Tangkap Adik Gubernur Rudy Mas\'ud',KOM+'13010101/ott-di-kaltim-kejagung-tangkap-adik-gubernur-rudy-masud'),
  a(K,'Golkar Kaltim Bebastugaskan Bendahara Khairuddin usai OTT Kasus Alkes','https://regional.kompas.com/read/2026/12/20/193233078/golkar-kaltim-bebastugaskan-bendahara-khairuddin-usai-ott-kasus-alkes'),
  a(CN,'Kejagung Ungkap Pengaturan Tender Alkes Seret Adik Gubernur Kaltim',CNI+'nasional/20261220141159-12-1441096/kejagung-ungkap-pengaturan-tender-alkes-seret-adik-gubernur-kaltim'),
  a(CN,'OTT Adik Gubernur Kaltim Rudy Mas\'ud, Kejagung Ungkap Peran Inisial RM',CNI+'nasional/20261220153640-12-1441113/ott-adik-gubernur-kaltim-rudy-masud-kejagung-ungkap-peran-inisial-rm'),
  a(CN,'Barbuk OTT Kasus Dugaan Korupsi Alkes Kaltim: Uang Rp1 Miliar',CNI+'nasional/20261220134910-12-1441079/barbuk-ott-kasus-dugaan-korupsi-alkes-kaltim-uang-rp1-miliar'),
  a(KD,'Kejagung OTT Kasus Korupsi Pengadaan Alkes, Adik Gubernur Kaltim Jadi Tersangka',KDA+'nasional/6b2783f23be89/kejagung-ott-kasus-korupsi-pengadaan-alkes-adik-gubernur-kaltim-jadi-tersangka'),
  a(R,'Kejagung Periksa 10 Saksi dan Geledah Empat Lokasi Terkait Kasus Korupsi di Kaltim',REP+'tqc7p6487/kejagung-periksa-10-saksi-dan-geledah-empat-lokasi-terkait-kasus-korupsi-di-kaltim')])

topic('esports','Indonesia juara umum IESF World Esports Championship 2026, sapu gelar MLBB dan Dota 2','id','olahraga','umum',[],
 ['WEC 2026'],
 'Tim nasional Indonesia menjadi juara umum IESF World Esports Championship 2026 setelah memborong tiga emas, termasuk gelar MLBB putra dan putri serta Dota 2. Tuan rumah kejuaraan berikutnya pada 2027 berpindah ke Kazakhstan.',
 [a(A,'Borong tiga emas, Indonesia juara umum WEC 2026',ANT+'5929868/borong-tiga-emas-indonesia-juara-umum-wec-2026'),
  a(A,'Tekuk Myanmar 3-1, Indonesia sapu bersih gelar juara dunia MLBB',ANT+'5929841/tekuk-myanmar-3-1-indonesia-sapu-bersih-gelar-juara-dunia-mlbb'),
  a(A,'Timnas DOTA 2 Indonesia juara IESF WEC 2026',ANT+'5929598/timnas-dota-2-indonesia-juara-iesf-wec-2026'),
  a(A,'Tuan rumah WEC berpindah dari Indonesia ke Kazakhstan untuk edisi 2027',ANT+'5930033/tuan-rumah-wec-berpindah-dari-indonesia-ke-kazakhstan-untuk-edisi-2027'),
  a(A,'Indonesia sapu bersih gelar juara dunia MLBB putra dan putri pada WEC 2026','https://megapolitan.antaranews.com/berita/570701/indonesia-sapu-bersih-gelar-juara-dunia-mlbb-putra-dan-putri-pada-wec-2026'),
  a(L,'Indonesia Juara Dota 2 Kejuaraan Dunia Esports 2026',L6+'bola/read/8357393/indonesia-juara-dota-2-kejuaraan-dunia-esports-2026'),
  a(KT,'Hasil Timnas Indonesia WEC26: PUBG Juara 3, MLBB dan Dota 2 ke Babak Final','https://lifestyle.kontan.co.id/news/hasil-timnas-indonesia-wec26-pubg-juara-3-mlbb-dan-dota-2-ke-babak-final'),
  a(B,'Indonesia Buka Peluang Tambah Dua Emas di IESF World Esports Championship 2026','https://teknologi.bisnis.com/read/20261220/564/2030955/indonesia-buka-peluang-tambah-dua-emas-di-iesf-world-esports-championship-2026'),
  a(KD,'Jadwal IESF WEC 2026 MLBB Hari Ini: Final Putri dan Link Live Streaming','https://katadata.co.id/lifestyle/varia/6b24e5f34441e/jadwal-iesf-wec-2026-mlbb-hari-ini-final-putri-dan-link-live-streaming')])

topic('persib','Persib bangkit dan hajar Arema FC 6-3 di Kanjuruhan','id','olahraga','umum',[],
 ['Super League'],
 'Dalam laga Super League yang diwarnai sembilan gol, Persib Bandung yang sempat tertinggal hingga menit ke-81 berbalik menang 6-3 atas Arema FC di Kanjuruhan. Laga dijaga 2.198 personel gabungan.',
 [a(A,'Drama sembilan gol, Persib bangkit dan hajar Arema 6-3',ANT+'5929859/drama-sembilan-gol-persib-bangkit-dan-hajar-arema-6-3'),
  a(CN,'Hasil Super League: Hujan 9 Gol, Persib Comeback Memikat Sikat Arema',CNI+'olahraga/20261220172904-142-1441139/hasil-super-league-hujan-9-gol-persib-comeback-memikat-sikat-arema'),
  a(CN,'Klasemen Super League usai Persib Hajar Arema 6-3 di Kanjuruhan',CNI+'olahraga/20261220175214-142-1441140/klasemen-super-league-usai-persib-hajar-arema-6-3-di-kanjuruhan'),
  a(R,'Sempat Tertinggal Hingga Menit 81, Persib Ungguli Arema FC dengan Skor 6-3',REP+'tqcj12377/sempat-tertinggal-hingga-menit-81-persib-ungguli-arema-fc-dengan-skor-63'),
  a(B,'2.198 Personel Gabungan Amankan Laga Arema FC vs Persib',BIS+'398/2031026/2198-personel-gabungan-amankan-laga-arema-fc-vs-persib'),
  a(K,'Jadwal Super League Hari Ini: Arema Vs Persib, Bhayangkara Vs Borneo','https://bola.kompas.com/read/2026/12/20/10345898/jadwal-super-league-hari-ini-arema-vs-persib-bhayangkara-vs-borneo')])

topic('amran','Wapres Amran kumpulkan tokoh agama, pastikan Natal dan Tahun Baru aman','id','politik','politik',['politik'],
 ['Amran Sulaiman','Nataru'],
 'Wakil Presiden Amran Sulaiman mengumpulkan tokoh dan ormas Islam pada Minggu pagi dan menyatakan pengamanan Natal serta Tahun Baru sudah diantisipasi TNI-Polri. Ia juga memuji penanganan banjir Jakarta oleh Gubernur Pramono Anung.',
 [a(K,'Wapres Amran Pastikan Natal dan Tahun Baru Tanpa Gangguan',KOM+'15325241/wapres-amran-pastikan-natal-dan-tahun-baru-tanpa-gangguan'),
  a(L,'Kumpulkan Tokoh Agama, Wapres Amran Bahas Hal Ini',L6+'news/read/8357392/kumpulkan-tokoh-agama-wapres-amran-bahas-hal-ini'),
  a(L,'Meski Jakarta Sempat Banjir, Amran Justru Puji Pramono',L6+'news/read/8357447/meski-jakarta-sempat-banjir-amran-justru-puji-pramono'),
  a(KD,'Wapres Amran Kumpulkan Tokoh dan Ormas Islam pada Minggu Pagi, Bahas Apa?',KDA+'nasional/6b276818c3bc9/wapres-amran-kumpulkan-tokoh-dan-ormas-islam-pada-minggu-pagi-bahas-apa'),
  a(A,'Wapres: Pengamanan Natal-Tahun Baru sudah diantisipasi TNI-Polri','https://jogja.antaranews.com/berita/876668/wapres-pengamanan-natal-tahun-baru-sudah-diantisipasi-tni-polri')])

topic('banjirjkt','Pramono jelaskan penyebab banjir Jakarta, sisa genangan masih terlihat','id','sosial','umum',[],
 ['Jakarta','Pramono Anung','Hujan lebat'],
 'Sehari setelah hujan deras merendam sejumlah kawasan, Gubernur Jakarta Pramono Anung menjelaskan penyebab banjir. Beberapa RT dan ruas jalan masih tergenang dan sisa banjir terlihat di Kebon Pala.',
 [a(L,'Pramono Ungkap Penyebab Banjir Jakarta Kemarin',L6+'news/read/8357430/pramono-ungkap-penyebab-banjir-jakarta-kemarin'),
  a(L,'Meski Jakarta Sempat Banjir, Amran Justru Puji Pramono',L6+'news/read/8357447/meski-jakarta-sempat-banjir-amran-justru-puji-pramono'),
  a(KU,'Foto: Sisa-sisa Banjir di Kebon Pala, Jakarta',KUM+'syawal-darisman/foto-sisa-sisa-banjir-di-kebon-pala-jakarta-28ndbr5w2TC'),
  a(T,'Jakarta Flooding Inundates Four Roads and Eight Neighborhood Units','https://en.tempo.co/amp/2125997/jakarta-flooding-inundates-four-roads-and-eight-neighborhood-units')])

topic('beras','Pemerintah jamin stok beras aman: proyeksi 13,85 juta ton di akhir 2026','id','ekonomi','ekonomi',['ekonomi'],
 ['Bapanas','Bulog','Amran Sulaiman'],
 'Wapres Amran memastikan stok beras aman dan meminta Bulog bergerak cepat menjaga harga, sementara Bapanas memproyeksikan stok akhir 2026 mencapai 13,85 juta ton atau cukup untuk lebih dari lima bulan. Beras SPHP juga disalurkan lewat koperasi desa.',
 [a(A,'Amran pastikan stok beras aman, minta Bulog bergerak cepat jaga harga',ANT+'5929577/amran-pastikan-stok-beras-aman-minta-bulog-bergerak-cepat-jaga-harga'),
  a(T,'Amran Sulaiman Jamin Stok Beras Aman',TMP+'ekonomi/amran-sulaiman-jamin-stok-beras-aman-2311046'),
  a(KU,'Bapanas: Stok Beras Akhir 2026 Diproyeksi 13,85 Juta Ton, Cukup untuk 5 Bulan Lebih',KUM+'muhammadhardiyon/bapanas-stok-beras-akhir-2026-diproyeksi-13-85-juta-ton-cukup-untuk-5-bulan-lebih-28nkYY8pdyn'),
  a(KU,'Populer: 176 Ribu Kendaraan Tinggalkan Jabotabek Jelang Nataru; Stok Beras Capai 13,85 Juta Ton',KUM+'tim-kumparan/populer-176-ribu-kendaraan-tinggalkan-jabotabek-jelang-nataru-stok-beras-capai-13-85-juta-ton-28nmNGOxcAC'),
  a(KD,'Wali Kota Bogor Yakinkan Beras SPHP di KDKMP Berkualitas Baik',KDA+'daerah/6b27255a508c5/wali-kota-bogor-yakinkan-beras-sphp-di-kdkmp-berkualitas-baik')])

topic('bnn','BNN tetapkan tersangka baru kasus perintangan penyidikan narkoba Adly Fairuz','id','hukum','umum',[],
 ['BNN','Adly Fairuz'],
 'BNN menetapkan dua tersangka baru dalam kasus perintangan penyidikan narkoba yang menyeret aktor Adly Fairuz. Salah satunya, DD, diduga menyimpan uang Rp1 miliar milik Adly dan menjanjikan akses ke pejabat BNN.',
 [a(A,'BNN duga DD simpan uang Rp1 M milik AF hingga bertemu penyidik TPPU',ANT+'5929856/bnn-duga-dd-simpan-uang-rp1-m-milik-af-hingga-bertemu-penyidik-tppu'),
  a(R,'BNN Duga DD Simpan Uang AF Rp 1 M Hingga Bertemu Penyidik TPPU','https://rejabar.republika.co.id/berita/tqchlr328/bnn-duga-dd-simpan-uang-af-rp-1-m-hingga-bertemu-penyidik-tppu'),
  a(L,'Adly Fairuz Diduga Tertipu Janji Akses ke Pejabat BNN',L6+'news/read/8357319/adly-fairuz-diduga-tertipu-janji-akses-ke-pejabat-bnn'),
  a(CN,'BNN Tetapkan 2 Tersangka Baru Kasus Perintangan Narkoba Adly Fairuz',CNI+'nasional/20261220154519-12-1441114/bnn-tetapkan-2-tersangka-baru-kasus-perintangan-narkoba-adly-fairuz')])

topic('emas','Harga emas Antam dan Pegadaian akhir pekan: stabil hingga turun','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian'],
 'Harga emas Antam pada Minggu bertahan di sekitar Rp2,45 juta per gram, sementara harga emas Galeri 24 dan UBS di Pegadaian dilaporkan stabil oleh sebagian media dan turun oleh media lain.',
 [a(K,'Harga Emas Hari Ini di Pegadaian 20 Desember 2026: Galeri 24-UBS','https://money.kompas.com/read/2026/12/20/091939626/harga-emas-hari-ini-di-pegadaian-20-desember-2026-galeri-24-ubs'),
  a(C,'Harga Emas Galeri 24, UBS, Antam & Antam Retro Hari Ini Jatuh Semua',CNB+'research/20261220074831-128-795699/harga-emas-galeri-24-ubs-antam-antam-retro-hari-ini-jatuh-semua'),
  a(KT,'Update Harga Emas Antam Minggu (20/12): Per Gram Rp 2.458.000, Ini Daftar Lengkapnya','https://investasi.kontan.co.id/news/update-harga-emas-antam-minggu-2012-per-gram-rp-2458000-ini-daftar-lengkapnya'),
  a(L,'Harga Emas Pegadaian Hari Ini 20 Desember 2026 Kompak Stabil',L6+'bisnis/read/8357325/harga-emas-pegadaian-hari-ini-20-desember-2026-kompak-stabil'),
  a(L,'Harga Emas Antam 20 Desember 2026 Stabil di Rp 2,45 Juta',L6+'bisnis/read/8357306/harga-emas-antam-20-desember-2026-stabil-di-rp-245-juta')])

topic('ligainggris','Liga Inggris: Liverpool tundukkan Tottenham, Man City tempel Arsenal, MU terpuruk di dasar klasemen','world','olahraga','umum',[],
 ['Liga Inggris'],
 'Dua gol Cody Gakpo membawa Liverpool menang 2-1 atas Tottenham, Manchester City menekuk Hull 2-1 untuk terus menempel Arsenal, sedangkan Manchester United jatuh ke dasar klasemen Liga Inggris.',
 [a(B,'Liverpool Tundukkan Tottenham 2-1, Brace Cody Gakpo Antar The Reds ke Tiga Besar',BIS+'393/2030980/liverpool-tundukkan-tottenham-2-1-brace-cody-gakpo-antar-the-reds-ke-tiga-besar'),
  a(B,'Man City Tekuk Hull 2-1, The Citizens Terus Tempel Arsenal',BIS+'393/2030981/man-city-tekuk-hull-2-1-the-citizens-terus-tempel-arsenal'),
  a(B,'Preview Arsenal vs Man United: Duel Taktik Arteta vs Pochettino, Head to Head dan Prediksi Susunan Pemain',BIS+'393/2031038/preview-arsenal-vs-man-united-duel-taktik-arteta-vs-pochettino-head-to-head-dan-prediksi-susunan-pemain'),
  a(CN,'Hasil Liga Inggris: Gakpo Dua Gol, Liverpool Kalahkan Tottenham',CNI+'olahraga/20261220041103-142-1440983/hasil-liga-inggris-gakpo-dua-gol-liverpool-kalahkan-tottenham'),
  a(CN,'MU Juru Kunci Liga Inggris usai Crystal Palace Petik Hasil Imbang',CNI+'olahraga/20261220231453-142-1441183/mu-juru-kunci-liga-inggris-usai-crystal-palace-petik-hasil-imbang'),
  a(CN,'5 Fakta Jelang Duel Arsenal vs Manchester United di Liga Inggris',CNI+'olahraga/20261220122555-142-1441064/5-fakta-jelang-duel-arsenal-vs-manchester-united-di-liga-inggris'),
  a(AJ,'Manchester United go bottom of Premier League table after defeat to Arsenal','https://www.aljazeera.com/sports/2026/12/20/manchester-united-go-bottom-of-premier-league-table-after-defeat-to-arsenal')])

topic('bbm','Harga BBM di seluruh SPBU per 20 Desember 2026','id','energi','energi',['energi','ekonomi'],
 ['Pertamina'],
 'Daftar harga BBM terbaru di SPBU Pertamina dan swasta yang berlaku per 20 Desember 2026 menjelang libur akhir tahun.',
 [a(C,'Harga BBM Terbaru di Seluruh SPBU RI, Berlaku 20 Desember 2026',CNB+'news/20261220065914-4-795696/harga-bbm-terbaru-di-seluruh-spbu-ri-berlaku-20-desember-2026'),
  a(B,'Update Harga BBM di Seluruh SPBU, Berlaku 20 Desember 2026','https://ekonomi.bisnis.com/read/20261220/44/2030967/update-harga-bbm-di-seluruh-spbu-berlaku-20-desember-2026')])

topic('kelasmenengah','Pemerintah siapkan program khusus penguatan kelas menengah pada 2027','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Pemerintah'],
 'Pemerintah menyiapkan program penguatan bagi kelompok kelas menengah di desil 5 hingga 8 yang akan dijalankan mulai tahun depan.',
 [a(KT,'Pemerintah Siapkan Program Penguatan Kelas Menengah yang Masuk Desil 5-8','https://nasional.kontan.co.id/news/pemerintah-siapkan-program-penguatan-kelas-menengah-yang-masuk-desil-5-8'),
  a(R,'Tahun Depan Pemerintah Siapkan Program Khusus bagi Kelas Menengah','https://ekonomi.republika.co.id/berita/tqckkl328/tahun-depan-pemerintah-siapkan-program-khusus-bagi-kelas-menengah')])

topic('papua','Pemerintah targetkan pemulihan konflik Papua rampung setahun, anggaran Rp1,2 triliun','id','politik','politik',['politik'],
 ['Papua','Amran Sulaiman'],
 'Wapres Amran menyatakan Papua mulai aman dan pemerintah beralih ke pendekatan kesejahteraan, dengan target pemulihan pascakonflik rampung dalam satu tahun dan anggaran Rp1,2 triliun.',
 [a(KT,'Pemulihan Konflik Papua Ditargetkan Rampung 1 Tahun, Siapkan Anggaran Rp 1,2 triliun','https://nasional.kontan.co.id/news/pemulihan-konflik-papua-ditargetkan-rampung-1-tahun-siapkan-anggaran-rp-12-triliun'),
  a(KD,'Amran Pastikan Papua Mulai Aman, Pemerintah Fokus Pendekatan Kesejahteraan',KDA+'nasional/6b27637c6ecde/amran-pastikan-papua-mulai-aman-pemerintah-fokus-pendekatan-kesejahteraan')])

topic('hksn','Hari Kesetiakawanan Sosial Nasional 20 Desember diperingati','id','sosial','umum',[],
 ['HKSN'],
 'Tanggal 20 Desember diperingati sebagai Hari Kesetiakawanan Sosial Nasional; Pemprov DKI memakai momen ini untuk menegaskan target perlindungan sosial dan menambah dua Sekolah Rakyat.',
 [a(D,'Tanggal 20 Desember Memperingati Apa? Ada Hari Kesetiakawanan Sosial Nasional','https://www.detik.com/sulsel/berita/d-8805646/tanggal-20-desember-memperingati-apa-ada-hari-kesetiakawanan-sosial-nasional'),
  a(KU,'HKSN 2026, Pemprov DKI Komitmen Capai Target Perlinsos, Tambah Dua Sekolah Rakyat',KUM+'tim-kumparan/hksn-2026-pemprov-dki-komitmen-capai-target-perlinsos-tambah-dua-sekolah-rakyat-28no3k7WAtF')])

topic('israel','Demo terbesar di Israel menentang pemerintahan baru, puluhan terluka','world','geopolitik','umum',[],
 ['Israel','Benjamin Netanyahu'],
 'Ribuan warga Israel menggelar demonstrasi terbesar sejauh ini menentang pemerintahan baru; aksi di Tel Aviv berujung ricuh dan puluhan orang terluka, sementara Netanyahu mengajak warga menggulingkan pemerintahan tersebut.',
 [a(KD,'Demo Ricuh di Tel Aviv, Netanyahu Ajak Warga Israel Gulingkan Pemerintahan Baru',KDA+'internasional/6b2750c0c7c56/demo-ricuh-di-tel-aviv-netanyahu-ajak-warga-israel-gulingkan-pemerintahan-baru'),
  a(AJ,"Dozens injured at Israel's biggest protest yet against new government",'https://www.aljazeera.com/news/2026/12/20/thousands-join-israels-biggest-protest-yet-against-new-government')])

topic('gaza','Eisenkot lanjutkan kebijakan Netanyahu, serangan Israel di Gaza tewaskan 4 orang','world','geopolitik','umum',[],
 ['Israel','Gadi Eisenkot','Gaza'],
 'Serangan Israel di Gaza kembali menewaskan empat orang, sementara pemimpin baru Gadi Eisenkot menyatakan pendudukan Israel di Gaza akan berlangsung lama, melanjutkan kebijakan pendahulunya.',
 [a(R,'Eisenkot: Penjajahan Israel di Gaza Bakal Panjang',REP+'tqd731393/eisenkot-penjajahan-israel-di-gaza-bakal-panjang'),
  a(AJ,"Israeli attacks kill 4 in Gaza as Eisenkot continues Netanyahu's policies",'https://www.aljazeera.com/news/2026/12/20/israeli-attacks-kill-4-in-gaza-as-eisenkot-continues-netanyahus-policies')])

radar = [
 {"o":"Republika","t":"Teknologi Jadi Penentu Pengembangan Shale Oil Rokan, Potensi Produksi 39 Ribu Barel per Hari","u":"https://ekonomi.republika.co.id/berita/tqckmb522/teknologi-jadi-penentu-pengembangan-shale-oil-rokan-potensi-produksi-39-ribu-barel-per-hari"},
 {"o":"Kontan","t":"PLN Kembangkan PLTS 910 MWp di Bali-Madura, Investasi Capai Rp 26,7 Triliun","u":"https://industri.kontan.co.id/news/pln-kembangkan-plts-910-mwp-di-bali-madura-investasi-capai-rp-267-triliun"},
 {"o":"CNBC Indonesia","t":"Harga Batu Bara Mengamuk, Kian \"Panas\" Jelang Akhir Tahun","u":"https://www.cnbcindonesia.com/research/20261220054739-128-795691/harga-batu-bara-mengamuk-kian-panas-jelang-akhir-tahun"},
 {"o":"Al Jazeera","t":"Who is Iran's new oil minister, Hamid Bovard?","u":"https://aljazeera.com/news/2026/12/20/who-is-irans-new-oil-minister-hamid-bovard"},
]

outlets = old['outlets']
def gen(extra=''):
    return 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak tersedia); diganti dua pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik ("berita 20 Desember 2026" dan "Minggu (20/12/2026)")'+extra
vias = {k:(gen(), False, False) for k in ['antara','cnbc','liputan6','cnn','kumparan','katadata','republika']}
vias.update({
 'detik':(gen('; ditambah satu pencarian gabungan "Senin (21/12/2026)" untuk dini hari 21 Des'),False,False),
 'kompas':('Dua pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik ("berita 20 Desember 2026" dan "Minggu (20/12/2026)")',False,False),
 'tempo':('Dua pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik; sebagian hasil berasal dari Tempo English',False,False),
 'tirto':('Pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik (pencarian kedua hanya menghasilkan halaman jadwal salat)',False,False),
 'kontan':('Dua pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':('Dua pencarian khusus situs per tanggal 20 Des tanpa kata kunci topik; URL bertanggal 20261220',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti dua pencarian khusus situs per tanggal 20 dan 21 Des (URL bertanggal 2026/12/20)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti dua pencarian khusus situs per tanggal 20 Des (hanya URL bertanggal 2026-12-20 yang dipakai)',False,False),
 'nikkei':('Pencarian khusus situs per tanggal 20 Des; judul tanpa tanggal di URL',False,False),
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
 {"label":"Rupiah spot","value":"Rp18.413","unit":"/US$","change":"+0,19%","dir":"up","note":"Penutupan Jumat 18 Des (pasar libur akhir pekan); Kontan memproyeksikan rupiah cenderung melemah pada pembukaan Senin 21 Des","src":"https://investasi.kontan.co.id/news/rupiah-menguat-ke-rp-18413-di-akhir-pekan-ini-proyeksi-untuk-senin-21122026"},
 {"label":"IHSG","value":"5.191","unit":"","change":"+2,57%","dir":"up","note":"Penutupan Jumat 18 Des; tidak ada perdagangan pada akhir pekan. Kontan menilai IHSG berpotensi technical rebound pada Senin 21 Des","src":"https://www.cnbcindonesia.com/market/20261218162102-17-795456/ihsg-ditutup-menguat-257-ke-level-5191"},
 {"label":"Brent","value":"±US$89,5","unit":"/barel","change":"naik","dir":"up","note":"Penutupan Jumat 18 Des; pasar minyak tutup akhir pekan. Liputan6 dan Kontan melaporkan harga minyak ditutup menguat karena serangan kapal tanker di Timur Tengah, tetapi angka penutupan persisnya tidak dapat dibaca karena halaman berita tidak bisa dibuka pada run ini. Angka terakhir yang terbaca: US$89,54 pada perdagangan Jumat (Tirto)","src":"https://www.liputan6.com/bisnis/read/8356910/harga-minyak-menguat-serangan-kapal-tanker-picu-kekhawatiran"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%); tidak ada RDG dalam jendela ini. Liputan6 menulis tekanan ke rupiah belum selesai setelah kenaikan BI-Rate","src":"https://www.liputan6.com/bisnis/read/8355457/bi-rate-naik-tekanan-ke-rupiah-belum-akan-selesai"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 (10 judul) + 13 pencarian putaran 2 (10 judul) + 3 pencarian tambahan per tanggal (Al Jazeera 21 Des, Bloomberg Minggu, gabungan Senin 21/12) (10 judul)
headlinesRead = 16*10 + 13*10 + 3*10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-21T06:15:00+07:00",
 "updatedLabel":"Senin, 21 Desember 2026 · 06.15 WIB",
 "window":"Jendela berita: 20 Des 2026 00.00 – 21 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-20T00:00:00+07:00","end":"2026-12-21T05:30:00+07:00","researched":"21 Desember 2026, 05.23–06.15 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":old['method'],
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
