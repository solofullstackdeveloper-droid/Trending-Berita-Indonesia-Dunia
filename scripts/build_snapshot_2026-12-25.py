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
AJZ='https://www.aljazeera.com/news/2026/12/24/'

topic('mudiknatal','Puncak arus mudik Natal: Tol MBZ dan Japek macet, one way ke Puncak, penumpang Soetta tembus 1 juta, penyeberangan Ketapang–Gilimanuk padat','id','sosial','umum',[],
 ['Nataru','Jasa Marga','ASDP','Kapolri'],
 'Kamis (24/12) menjadi puncak arus mudik Natal: Tol Layang MBZ macet hingga belasan kilometer, contraflow diberlakukan di Tol Japek, volume kendaraan ke Puncak naik 27% dan penumpang Bandara Soekarno-Hatta selama periode Nataru melewati 1 juta orang. Penyeberangan Ketapang–Gilimanuk dan Merak–Bakauheni juga padat, sehingga Kapolri, Panglima TNI dan Menko PMK meninjau pelabuhan.',
 [a(CN,'H-1 Natal, Volume Kendaraan Arah Puncak Bogor Meningkat 27 Persen',CNI+'nasional/20261224114602-20-1442603/h-1-natal-volume-kendaraan-arah-puncak-bogor-meningkat-27-persen'),
  a(CN,'Periode Mudik Nataru, Penumpang Bandara Soetta Tembus 1 Juta Orang',CNI+'nasional/20261224194909-20-1442754/periode-mudik-nataru-penumpang-bandara-soetta-tembus-1-juta-orang'),
  a(CN,'Jasa Marga Ungkap Penyebab Macet Parah Tol MBZ Kamis Pagi',CNI+'nasional/20261224124041-20-1442621/jasa-marga-ungkap-penyebab-macet-parah-tol-mbz-kamis-pagi'),
  a(CN,'Puncak Arus Mudik Nataru di Bandara Hasanuddin Capai 32.846 Penumpang',CNI+'ekonomi/20261224211243-92-1442770/puncak-arus-mudik-nataru-di-bandara-hasanuddin-capai-32846-penumpang'),
  a(CN,'Mudik Nataru, Kapolri Tinjau Ketapang-Kabasarnas di Gilimanuk',CNI+'nasional/20261224205047-20-1442765/mudik-nataru-kapolri-tinjau-ketapang-kabasarnas-di-gilimanuk'),
  a(K,'Puncak Arus Natal 24 Desember, Cek Jam One Way Puncak Bogor','https://travel.kompas.com/read/2026/12/24/120100727/puncak-arus-natal-24-desember-cek-jam-one-way-puncak-bogor'),
  a(KU,'Foto: Puncak Arus Mudik Natal, Tol Layang MBZ Macet',KUM+'magang-foto/foto-puncak-arus-mudik-natal-tol-layang-mbz-macet-28pHbPQ4niT'),
  a(KU,'Ada Kecelakaan, Tol Layang MBZ Arah Bandung Macet 15 Km Pagi Ini',KUM+'zahit-arofat/ada-kecelakaan-tol-layang-mbz-arah-bandung-macet-15-km-pagi-ini-28pCrcq0BoB'),
  a(KU,'Tol Japek Mulai Padat H-1 Nataru, Contraflow Diberlakukan di KM 55-65',KUM+'mirsan-simamora/tol-japek-mulai-padat-h-1-nataru-contraflow-diberlakukan-di-km-55-65-28pEilGgsrh'),
  a(KU,'18 Ribu Kendaraan Melintas di Tol Cipali Arah Cirebon pada H-1 Natal',KUM+'mirsan-simamora/18-ribu-kendaraan-melintas-di-tol-cipali-arah-cirebon-pada-h-1-natal-28pJOLQYQ4j'),
  a(KU,'Pergerakan Pemudik Nataru di Sumut: 82 Ribu Penumpang Kereta, 199 Penerbangan',KUM+'zahit-arofat/pergerakan-pemudik-nataru-di-sumut-82-ribu-penumpang-kereta-199-penerbangan-28pKUYEL4iN'),
  a(KU,'Kemenhub Berangkatkan Angkutan Motor Gratis Nataru 2026, Perdana Angkut 404 Unit',KUM+'ema-fitriyani1510392503160/kemenhub-berangkatkan-angkutan-motor-gratis-nataru-2026-perdana-angkut-404-unit-28pHxpO6LIR'),
  a(KU,'Kapolri-Panglima TNI Tinjau Pelabuhan Ketapang, Cek Pengamanan Libur Nataru',KUM+'muhammad-lutfan-darmawan/kapolri-panglima-tni-tinjau-pelabuhan-ketapang-cek-pengamanan-libur-nataru-28pMJcFWErw'),
  a(KU,'Foto: Arus Penyeberangan Merak-Sumatera Mulai Ramai Jelang Libur Nataru',KUM+'dzaki-fadilah-1769404930948412040/foto-arus-penyeberangan-merak-sumatera-mulai-ramai-jelang-libur-nataru-28pDJ13yw9c'),
  a(L,'Tol MBZ Macet Sejak Pagi, Arus Kendaraan Belum Terurai',L6+'news/read/8359612/tol-mbz-macet-sejak-pagi-arus-kendaraan-belum-terurai'),
  a(R,'H-1 Natal, Arus Kendaraan di Tol Cipali Melonjak','https://news.republika.co.id/berita/tqjhwb416/h1-natal-arus-kendaraan-di-tol-cipali-melonjak'),
  a(R,'Puncak Arus Mudik Natal, Kendaraan Padati Tol Jakarta-Cikampek','https://visual.republika.co.id/berita/tqjd95375/puncak-arus-mudik-natal-kendaraan-padati-tol-jakartacikampek'),
  a(A,'KAI Cirebon layani 91.422 pelanggan jelang perayaan Natal',ANT+'5936057/kai-cirebon-layani-91422-pelanggan-jelang-perayaan-natal'),
  a(A,'Menko PMK: Penguatan koordinasi urai kepadatan Ketapang-Gilimanuk',ANT+'5936456/menko-pmk-penguatan-koordinasi-urai-kepadatan-ketapang-gilimanuk'),
  a(A,'ASDP sebut ada tren kenaikan penumpang di penyeberangan Jawa-Bali',ANT+'5936018/asdp-sebut-ada-tren-kenaikan-penumpang-di-penyeberangan-jawa-bali'),
  a(A,'Dirut ASDP: Penumpang Nataru rute Jawa–Sumatera naik 22,1 persen',ANT+'5936708/dirut-asdp-penumpang-nataru-rute-jawa-sumatera-naik-221-persen'),
  a(D,'Libur Natal Dimulai, Cek Rekayasa Lalu Lintas di Jatim Hari Ini','https://www.detik.com/jatim/berita/d-8811792/libur-natal-dimulai-cek-rekayasa-lalu-lintas-di-jatim-hari-ini'),
  a(B,'Antisipasi Kepadatan Tol Tangerang-Merak Saat Nataru, BPJT Siapkan Zona Penyangga','https://ekonomi.bisnis.com/read/20261224/98/2031974/antisipasi-kepadatan-tol-tangerang-merak-saat-nataru-bpjt-siapkan-zona-penyangga')])

topic('misanatal','Misa Malam Natal di Katedral Jakarta dan pengamanan gereja: Menko Polkam, Kapolri dan Panglima TNI meninjau, Istiqlal siapkan parkir','id','sosial','umum',['politik'],
 ['Katedral Jakarta','Masjid Istiqlal','Polri','Kapolri','Natal'],
 'Umat memadati Gereja Katedral Jakarta yang menyiapkan 5.000 kursi untuk Misa Malam Natal, sementara Masjid Istiqlal menyediakan kantong parkir dan berkoordinasi karena Natal bertepatan dengan salat Jumat. Menko Polkam, Kapolri dan Panglima TNI meninjau misa, dan polisi di berbagai daerah mensterilkan gereja.',
 [a(KU,'Menko Polkam, Kapolri hingga Panglima TNI Tinjau Misa Malam Natal di Gereja Immanuel dan Katedral',KUM+'muhammad-lutfan-darmawan/menko-polkam-kapolri-hingga-panglima-tni-tinjau-misa-malam-natal-di-gereja-immanuel-dan-katedral-28pRHpTfQTN'),
  a(KU,'Foto: Penuh Khidmat Misa Malam Natal di Gereja Katedral',KUM+'syawal-darisman/foto-penuh-khidmat-misa-malam-natal-di-gereja-katedral-28pNy0zgjoh'),
  a(KU,'Tinjau Pengamanan Natal di Bandung, Wamendagri Bima Arya Minta Kepala Daerah Siaga Jaga Keamanan',KUM+'tim-kumparan/tinjau-pengamanan-natal-di-bandung-wamendagri-bima-arya-minta-kepala-daerah-siaga-jaga-keamanan-28pPNT8PSZe'),
  a(KU,'Natal dan Salat Jumat Bersamaan, Katedral-Istiqlal Koordinasi soal Pembukaan Terowongan Silaturahmi',KUM+'muhammad-lutfan-darmawan/natal-dan-salat-jumat-bersamaan-katedral-istiqlal-koordinasi-soal-pembukaan-terowongan-silaturahmi-28pMpy5fO0d'),
  a(A,'Katedral Jakarta siapkan 5.000 kursi untuk Misa Natal 2026',ANT+'5936171/katedral-jakarta-siapkan-5000-kursi-untuk-misa-natal-2026'),
  a(A,'Brimob sisir 10 gereja di Gorontalo jelang Natal',ANT+'5936141/brimob-sisir-10-gereja-di-gorontalo-jelang-natal'),
  a(A,'Polri jamin keamanan umat Kristiani jalankan ibadah Natal',ANT+'5936153/polri-jamin-keamanan-umat-kristiani-jalankan-ibadah-natal'),
  a(L,'Kapasitas Tembus 5.000 Kursi, Ini Persiapan Misa Natal Katedral Jakarta',L6+'news/read/8359727/kapasitas-tembus-5000-kursi-ini-persiapan-misa-natal-katedral-jakarta'),
  a(L,'Pesan Pramono Saat Kunjungi Gereja Jelang Malam Natal',L6+'news/read/8359801/pesan-pramono-saat-kunjungi-gereja-jelang-malam-natal'),
  a(K,'Umat Mulai Padati Katedral Jakarta Jelang Misa Malam Natal','https://megapolitan.kompas.com/read/2026/12/24/16070061/umat-mulai-padati-katedral-jakarta-jelang-misa-malam-natal'),
  a(D,'Masjid Istiqlal Siapkan Kantong Parkir untuk Jemaat Katedral Saat Natal','https://news.detik.com/berita/d-8811651/masjid-istiqlal-siapkan-kantong-parkir-untuk-jemaat-katedral-saat-natal'),
  a(B,'Tema & Jadwal Ibadah Misa Natal 2026 di Gereja Katedral Jakarta','https://kabar24.bisnis.com/read/20261224/15/2031976/tema-jadwal-ibadah-misa-natal-2026-di-gereja-katedral-jakarta')])

topic('hambalang','Malam Natal, Prabowo kumpulkan Wapres dan menteri di Hambalang bahas ekonomi dan rencana kerja 2027','id','politik','politik',['politik','ekonomi'],
 ['Prabowo Subianto','Wakil Presiden','Kabinet'],
 'Presiden Prabowo menggelar pertemuan dengan Wakil Presiden, menteri-menteri bidang ekonomi hingga Kapolri di Hambalang pada malam Natal. Rapat itu membahas kondisi ekonomi dan evaluasi Rencana Kerja Pemerintah 2027.',
 [a(D,'Prabowo Rapat Bareng Wapres-Menteri di Hambalang, Bahas Rencana Kerja 2027','https://news.detik.com/berita/d-8812802/prabowo-rapat-bareng-wapres-menteri-di-hambalang-bahas-rencana-kerja-2027'),
  a(L,'Prabowo Kumpulkan Wapres hingga Kapolri di Hambalang',L6+'news/read/8359877/prabowo-kumpulkan-wapres-hingga-kapolri-di-hambalang'),
  a(TI,'Prabowo Kumpulkan Menteri Ekonomi di Hambalang, Bahas RKP 2027','https://tirto.id/prabowo-kumpulkan-menteri-ekonomi-di-hambalang-bahas-rkp-2027-ie8o'),
  a(A,'Malam Natal, Prabowo gelar pertemuan dengan Wapres dan menteri-menteri',ANT+'5936399/malam-natal-prabowo-gelar-pertemuan-dengan-wapres-dan-menteri-menteri'),
  a(A,'Prabowo gelar rapat ekonomi di Hambalang evaluasi rencana kerja 2027',ANT+'5936606/prabowo-gelar-rapat-ekonomi-di-hambalang-evaluasi-rencana-kerja-2027'),
  a(CN,'Prabowo Kumpulkan Menteri di Hambalang, Bahas Ekonomi dan Agenda 2027',CNI+'nasional/20261224214700-32-1442772/prabowo-kumpulkan-menteri-di-hambalang-bahas-ekonomi-dan-agenda-2027'),
  a(KU,'Prabowo Gelar Pertemuan dengan Wapres dan Sejumlah Menteri di Hambalang',KUM+'muhammad-lutfan-darmawan/prabowo-gelar-pertemuan-dengan-wapres-dan-sejumlah-menteri-di-hambalang-28pPgJ1lB6D')])

topic('emas','Harga emas jelang Natal: Antam dan produk Pegadaian bergerak beragam, emas dunia menguat tipis setelah tiga pekan turun','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian','Emas'],
 'Harga emas Antam dan produk Galeri24/UBS di Pegadaian kembali bergerak menjelang Natal, dengan sebagian media mencatat penurunan dan lainnya penguatan tipis. Emas dunia menguat setelah rilis data inflasi AS, tetapi masih dibayangi penurunan tiga pekan beruntun.',
 [a(A,'Harga tiga produk emas di Pegadaian turun pada Kamis (24/12/2026) hari ini','https://megapolitan.antaranews.com/berita/571310/harga-tiga-produk-emas-di-pegadaian-turun-pada-kamis-24-12-2026-hari-ini'),
  a(C,'Jelang Natal, Harga Emas Antam Bikin Kejutan',CNB+'research/20261224071223-128-796970/jelang-natal-harga-emas-antam-bikin-kejutan'),
  a(C,'Harga Emas di Pegadaian Kompak Turun, Kesempatan atau Sinyal Bahaya?',CNB+'research/20261224072249-128-796971/harga-emas-di-pegadaian-kompak-turun-kesempatan-atau-sinyal-bahaya'),
  a(C,'Emas Cuma Naik "Seujung Kuku", Sepanjang Tahun Masih Babak Belur',CNB+'research/20261224065513-128-796968/emas-cuma-naik-seujung-kuku-sepanjang-tahun-masih-babak-belur'),
  a(B,'Harga Emas Antam di Pegadaian Hari Ini Kamis, 24 Desember 2026','https://market.bisnis.com/read/20261224/235/2031915/harga-emas-antam-di-pegadaian-hari-ini-kamis-24-desember-2026'),
  a(K,'Harga Emas Hari Ini di Pegadaian 24 Desember 2026: Galeri 24-UBS Turun','https://money.kompas.com/read/2026/12/24/083201226/harga-emas-hari-ini-di-pegadaian-24-desember-2026-galeri-24-ubs-turun'),
  a(L,'Harga Emas Pegadaian Jelang Natal 2026: Galeri24 hingga Antam Kompak Menguat',L6+'bisnis/read/8359660/harga-emas-pegadaian-jelang-natal-2026-galeri24-hingga-antam-kompak-menguat'),
  a(L,'Daftar Harga Emas 24 Karat Jelang Natal 2026 di Antam, Pegadaian hingga Hartadinata',L6+'bisnis/read/8359732/daftar-harga-emas-24-karat-jelang-natal-2026-di-antam-pegadaian-hingga-hartadinata'),
  a(L,'Harga Emas Hari Ini Menguat Terdampak Data Inflasi AS',L6+'bisnis/read/8359539/harga-emas-hari-ini-menguat-terdampak-data-inflasi-as'),
  a(KT,'Harga Emas Dunia Menguat, tapi Masih Dibayangi Penurunan Tiga Pekan Beruntun','https://internasional.kontan.co.id/news/harga-emas-dunia-menguat-tapi-masih-dibayangi-penurunan-tiga-pekan-beruntun')])

topic('pelitaair','Asap di kabin Pelita Air rute Surabaya–Jakarta, pesawat putar balik ke Juanda; Kemenhub pastikan refund penuh','id','sosial','umum',[],
 ['Pelita Air','Kemenhub','Bandara Juanda'],
 'Pesawat Pelita Air rute Surabaya–Jakarta kembali ke Bandara Juanda setelah asap muncul di kabin, yang menurut laporan dipicu baterai lithium. Maskapai menyebut penanganan sesuai prosedur, sementara Kemenhub memastikan penumpang mendapat opsi pengembalian dana penuh.',
 [a(C,'Geger Kabin Pelita Air Surabaya-Jakarta Terbakar, Manajemen Buka Suara',CNB+'news/20261224100611-4-796987/geger-kabin-pelita-air-surabaya-jakarta-terbakar-manajemen-buka-suara'),
  a(C,'Kabin Pelita Air Berasap, Kemenhub Ungkap Biang Kerok-Nasib Penumpang',CNB+'news/20261224130632-4-797029/kabin-pelita-air-berasap-kemenhub-ungkap-biang-kerok-nasib-penumpang'),
  a(KD,'Kronologi Pelita Air Rute Surabaya-Jakarta Putar Balik Usai Muncul Asap di Kabin','https://katadata.co.id/berita/nasional/6b2c8efa6dc2b/kronologi-pelita-air-rute-surabaya-jakarta-putar-balik-usai-muncul-asap-di-kabin'),
  a(TI,'Pelita Air Balik ke Bandara Juanda Imbas Ledakan Baterai Lithium','https://tirto.id/pelita-air-balik-ke-bandara-juanda-imbas-ledakan-baterai-lithium-ie7r'),
  a(TI,'Pelita Air Penuhi Hak Penumpang usai Insiden Kabin Berasap','https://tirto.id/pelita-air-penuhi-hak-penumpang-usai-insiden-kabin-berasap-ie7V'),
  a(R,'Asap di Kabin, Pelita Air Sebut Penanganan Sesuai Prosedur Keselamatan','https://ekonomi.republika.co.id/berita/tqjk8g522/asap-di-kabin-pelita-air-sebut-penanganan-sesuai-prosedur-keselamatan'),
  a(KT,'Insiden Asap di Kabin Pelita Air, Kemenhub Pastikan Opsi Refund 100% bagi Penumpang','https://industri.kontan.co.id/news/insiden-asap-di-kabin-pelita-air-kemenhub-pastikan-opsi-refund-100-bagi-penumpang')])

topic('supermoon','Supermoon terbesar 2026 menghiasi langit malam Natal','id','sosial','umum',[],
 ['Supermoon','BMKG'],
 'Supermoon terakhir sekaligus terbesar sepanjang 2026 muncul pada malam Natal, 24 Desember, dan media memuat jadwal serta cara mengamatinya dari berbagai kota.',
 [a(D,'Supermoon Terbesar 2026 Bertepatan dengan Ayyamul Bidh Rajab','https://www.detik.com/hikmah/khazanah/d-8811921/supermoon-terbesar-2026-bertepatan-dengan-ayyamul-bidh-rajab'),
  a(K,'Supermoon Terbesar Sepanjang 2026 Muncul Malam Ini, Bisa Diamati dari Jakarta, Catat Waktunya','https://megapolitan.kompas.com/read/2026/12/24/15214911/supermoon-terbesar-sepanjang-2026-muncul-malam-ini-bisa-diamati-dari'),
  a(C,'Fenomena Supermoon Malam Ini 24 Desember, Cek Jadwal-Cara Mengamati',CNB+'tech/20261224102548-37-796994/fenomena-supermoon-malam-ini-24-desember-cek-jadwal-cara-mengamati'),
  a(CN,'Supermoon Terakhir dan Terbesar Sepanjang 2026 di Langit Malam Natal',CNI+'teknologi/20261224162739-199-1442701/supermoon-terakhir-dan-terbesar-sepanjang-2026-di-langit-malam-natal')])

topic('cuacaekstrem','Peringatan cuaca ekstrem selama libur Nataru: BMKG beri peringatan, Basarnas siagakan 5 ribu personel, banjir rob di Jakarta Utara','id','sosial','umum',[],
 ['BMKG','Basarnas','Nataru'],
 'BMKG memperingatkan cuaca ekstrem selama libur Natal dan Tahun Baru, dan Basarnas menyiagakan sekitar 5.000 personel. Di Jakarta, banjir rob melanda dua wilayah Jakarta Utara dan ribuan kapal nelayan bersandar di Muara Angke karena cuaca buruk.',
 [a(C,'BMKG Warning Cuaca Ekstrem Intai Libur Natal dan Tahun Baru',CNB+'news/20261224191635-4-797080/bmkg-warning-cuaca-ekstrem-intai-libur-natal-dan-tahun-baru'),
  a(A,'Basarnas siagakan 5 ribu personel antisipasi cuaca ekstrem Nataru',ANT+'5936570/basarnas-siagakan-5-ribu-personel-antisipasi-cuaca-ekstrem-nataru'),
  a(KU,'Foto: Ribuan Kapal Nelayan Bersandar di Muara Angke Akibat Cuaca Buruk',KUM+'dzaki-fadilah-1769404930948412040/foto-ribuan-kapal-nelayan-bersandar-di-muara-angke-akibat-cuaca-buruk-28pIClI1wSh'),
  a(L,'Dua Wilayah di Jakarta Utara Dilanda Banjir Rob Hari Ini',L6+'news/read/8359804/dua-wilayah-di-jakarta-utara-dilanda-banjir-rob-hari-ini')])

topic('papua','Pascakerusuhan Papua: Wapres ingatkan bahaya hoaks, Natal di Enarotali singgung konflik, Pelindo dukung pemulihan','id','politik','politik',['politik'],
 ['Papua','Wakil Presiden'],
 'Setelah kerusuhan di Papua, Wakil Presiden mengingatkan bahaya hoaks di media sosial, dan khotbah Natal di Gereja Enarotali menyinggung konflik yang masih berlangsung. Tempo menelaah apakah proyek pembangunan rumah bisa meredam konflik, sementara Pelindo menyatakan mendukung pemulihan sosial dan logistik Papua.',
 [a(K,'Pasca-Kerusuhan Papua, Wapres Amran Ingatkan Bahaya Hoaks di Media Sosial','https://money.kompas.com/read/2026/12/24/153738626/pasca-kerusuhan-papua-wapres-amran-ingatkan-bahaya-hoaks-di-media-sosial'),
  a(T,'Bisakah Proyek Pembangunan Rumah Meredam Konflik di Papua','https://www.tempo.co/politik/bisakah-proyek-pembangunan-rumah-meredam-konflik-di-papua-2311771'),
  a(R,'Sukacita Natal di Gereja Enarotali, Pendeta Ortisan Singgung Konflik Papua','https://news.republika.co.id/berita/tqk1i9484/sukacita-natal-di-gereja-enarotali-pendeta-ortisan-singgung-konflik-papua'),
  a(A,'Pelindo dukung pemulihan sosial dan konektivitas logistik Papua',ANT+'5936696/pelindo-dukung-pemulihan-sosial-dan-konektivitas-logistik-papua')])

topic('banjirsidoarjo','Banjir rendam enam desa di Sidoarjo, ribuan rumah terdampak dan rel kereta tergenang','id','sosial','umum',[],
 ['Sidoarjo','Banjir'],
 'Banjir merendam enam desa di kawasan Trosobo, Sidoarjo, berdampak pada lebih dari 13 ribu jiwa dan sekitar 4.500 rumah, serta menggenangi rel kereta api.',
 [a(B,'Banjir Rendam Enam Desa di Trosobo Sidoarjo, 13.148 Jiwa dan 4.496 Rumah Terdampak','https://foto.bisnis.com/view/20261224/2032007/banjir-rendam-enam-desa-di-trosobo-sidoarjo-13148-jiwa-dan-4496-rumah-terdampak'),
  a(KU,'Foto: Banjir Rendam 4.496 Rumah di Trosobo Sidoarjo, Rel Kereta Api Tergenang',KUM+'dzaki-fadilah-1769404930948412040/foto-banjir-rendam-4-496-rumah-di-trosobo-sidoarjo-rel-kereta-api-tergenang-28pLAqFn9Zf'),
  a(KU,'Banjir Terjang Sidoarjo, Ribuan Warga Terdampak',KUM+'muhammad-lutfan-darmawan/banjir-terjang-sidoarjo-ribuan-warga-terdampak-28pP2JxwIXK'),
  a(CN,'Banjir Kepung Sidoarjo, 1.924 KK Terdampak di Empat Kecamatan',CNI+'nasional/20261224182638-20-1442744/banjir-kepung-sidoarjo-1924-kk-terdampak-di-empat-kecamatan')])

topic('natalprabowo','Prabowo ucapkan selamat Natal 2026, ajak perkuat persatuan dan solidaritas','id','politik','politik',['politik'],
 ['Prabowo Subianto','Natal'],
 'Presiden Prabowo menyampaikan ucapan selamat Natal 2026 dan mengajak masyarakat menjadikan Natal momentum memperkokoh persatuan serta solidaritas bangsa.',
 [a(A,'Prabowo ucapkan selamat Natal 2026, ajak perkokoh persatuan bangsa',ANT+'5936453/prabowo-ucapkan-selamat-natal-2026-ajak-perkokoh-persatuan-bangsa'),
  a(A,'Presiden ajak rakyat jadikan Natal 2026 momentum perkuat persatuan','https://antaranews.com/video/5936663/presiden-ajak-rakyat-jadikan-natal-2026-momentum-perkuat-persatuan'),
  a(TI,'Pesan Natal 2026 Prabowo: Perkuat Solidaritas & Persatuan','https://tirto.id/pesan-natal-2026-prabowo-perkuat-solidaritas-persatuan-ie8m'),
  a(C,'Prabowo Ucapkan Selamat Natal 2026, Beri Pesan Ini',CNB+'news/20261224211610-4-797118/prabowo-ucapkan-selamat-natal-2026-beri-pesan-ini')])

topic('ganjilgenap','Ganjil-genap Jakarta ditiadakan selama libur Natal 24–25 Desember','id','sosial','umum',[],
 ['Jakarta','Nataru'],
 'Pemberlakuan ganjil-genap di Jakarta ditiadakan pada 24 dan 25 Desember selama libur Natal.',
 [a(D,'Libur Natal, Ganjil Genap Jakarta Ditiadakan Hari Ini dan Besok','https://news.detik.com/berita/d-8811641/libur-natal-ganjil-genap-jakarta-ditiadakan-hari-ini-dan-besok'),
  a(K,'Ganjil Genap Jakarta Ditiadakan Hari Ini sampai Besok Selama Libur Natal 2026','https://megapolitan.kompas.com/read/2026/12/24/09503851/ganjil-genap-jakarta-ditiadakan-hari-ini-sampai-besok-selama-libur-natal'),
  a(CN,'Daftar Tanggal Ganjil-Genap di Jakarta Tak Berlaku',CNI+'nasional/20261224125557-20-1442623/daftar-tanggal-ganjil-genap-di-jakarta-tak-berlaku')])

topic('ascina','AS dan China sepakat perpanjang gencatan perang dagang, Wall Street reli jelang Natal','world','ekonomi','ekonomi',['ekonomi'],
 ['Amerika Serikat','China','Wall Street'],
 'Amerika Serikat dan China sepakat memperpanjang gencatan perang dagang, mendorong Wall Street menguat menjelang Natal dengan saham megacap memimpin. Sengketa cip AI tetap disebut sebagai ancaman bagi kesepakatan itu.',
 [a(KT,'Wall Street Dibuka Menguat, AS-China Sepakat Perpanjang Gencatan Dagang','https://investasi.kontan.co.id/news/wall-street-dibuka-menguat-as-china-sepakat-perpanjang-gencatan-dagang'),
  a(KT,'Wall Street Reli Jelang Natal, Saham Megacap Bersinar Usai Kesepakatan AS-China','https://investasi.kontan.co.id/news/wall-street-reli-jelang-natal-saham-megacap-bersinar-usai-kesepakatan-as-china'),
  a(KT,'Wall Street Menguat pada Malam Natal, Ditopang Optimisme Perdagangan & Saham Megacap','https://investasi.kontan.co.id/news/wall-street-menguat-pada-malam-natal-ditopang-optimisme-perdagangan-saham-megacap'),
  a(T,'AS-Cina Perpanjang Gencatan Perang Dagang, Sengketa Cip AI Mengancam','https://www.tempo.co/internasional/dw/as-cina-perpanjang-gencatan-perang-dagang-sengketa-cip-ai-mengancam-12793'),
  a(BL,'S&P 500 Set for Second Weekly Gain; US, China Extend Trade Truce; US Diesel Falls Below $5/Gallon','https://www.bloomberg.com/news/videos/2026-12-24/bloomberg-brief-12-24-2026-video')])

topic('ukraina','Gencatan senjata Natal Rusia–Ukraina mulai berlaku, kedua pihak saling tuduh melanggar','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina'],
 'Gencatan senjata Natal antara Rusia dan Ukraina mulai berlaku setelah sehari serangan mematikan, tetapi kedua pihak segera saling menuduh melanggarnya.',
 [a(KT,'Gencatan Senjata Natal Ukraina-Rusia Dimulai, Kedua Pihak Saling Tuduh Melanggar','https://internasional.kontan.co.id/news/gencatan-senjata-natal-ukraina-rusia-dimulai-kedua-pihak-saling-tuduh-melanggar'),
  a(T,'Gencatan Senjata Natal Rusia-Ukraina Mulai Berlaku','https://www.tempo.co/internasional/dw/gencatan-senjata-natal-rusia-ukraina-mulai-berlaku-12797'),
  a(AJ,'Ukraine and Russia accuse each other of violating Christmas ceasefire',AJZ+'russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes')])

topic('malaysia','Krisis pemerintahan Anwar: UMNO putuskan jadi oposisi, Raja Malaysia tahan menteri UMNO mundur','world','geopolitik','politik',['politik'],
 ['Malaysia','Anwar Ibrahim','UMNO'],
 'UMNO resmi memutuskan keluar dan menjadi oposisi pemerintahan Anwar Ibrahim, tetapi Raja Malaysia turun tangan dan menahan para menteri UMNO agar tidak mundur dari kabinet.',
 [a(TI,'UMNO Resmi Memutuskan Jadi Oposisi Pemerintahan Anwar Ibrahim','https://tirto.id/umno-resmi-memutuskan-jadi-oposisi-pemerintahan-anwar-ibrahim-ie8k'),
  a(T,'Raja Malaysia Intervensi di Tengah Krisis Pemerintahan Anwar','https://www.tempo.co/internasional/dw/raja-malaysia-intervensi-di-tengah-krisis-pemerintahan-anwar-12796'),
  a(BL,'Malaysia King Blocks UMNO Ministers From Quitting Anwar’s Cabinet','https://www.bloomberg.com/news/articles/2026-12-24/malaysia-king-blocks-umno-ministers-from-quitting-anwar-s-cabinet')])

topic('steven','Penyelidikan kematian bos showroom Steven: polisi ungkap isi chat dengan Enji dan percakapan ChatGPT','id','hukum','umum',[],
 ['Polda Metro Jaya','Steven','Enji'],
 'Penyelidikan kematian pengusaha showroom Steven di rumah Enji berlanjut dengan diungkapnya percakapan keduanya soal pembelian pistol Glock 26 dan percakapan korban dengan ChatGPT. Media juga melaporkan Enji sempat menonton siaran konferensi pers polisi.',
 [a(KU,'Chat Steven dan Enji soal Pembelian Glock 26 hingga Janji DP Rp 20 Juta',KUM+'kumparannews/chat-steven-dan-enji-soal-pembelian-glock-26-hingga-janji-dp-rp-20-juta-28p69eP82JN'),
  a(T,'Percakapan ChatGPT dalam Penyelidikan Kematian Steven','https://www.tempo.co/hukum/percakapan-chatgpt-dalam-penyelidikan-kematian-steven-2311878'),
  a(CN,'Enji Baskoro Sempat Tonton Siaran Preskon Kasus Tewas Bos Showroom',CNI+'nasional/20261224165301-12-1442708/enji-baskoro-sempat-tonton-siaran-preskon-kasus-tewas-bos-showroom')])

topic('suntikmati','Tiga warga Batam ajukan permohonan suntik mati: polisi selidiki, Yusril sebut bentuk protes','id','hukum','umum',['politik'],
 ['Batam','Yusril Ihza Mahendra','Kemensos'],
 'Kabar tiga warga Batam yang mengajukan permohonan suntik mati diselidiki polisi. Mensos menyebut ketiganya pernah menerima bantuan PKH, sedangkan Yusril menilai permohonan itu sebagai bentuk protes.',
 [a(R,'Mensos Ungkap Tiga Warga Batam yang Ajukan Permohonan Suntik Mati Pernah Terima Bantuan PKH','https://news.republika.co.id/berita/tqk1nn409/mensos-ungkap-tiga-warga-batam-yang-ajukan-permohonan-suntik-mati-pernah-terima-bantuan-pkh'),
  a(T,'Polisi Selidiki Kabar Warga Ajukan Permohonan Suntik Mati','https://www.tempo.co/hukum/polisi-selidiki-kabar-warga-ajukan-permohonan-suntik-mati-2311847'),
  a(T,'Yusril: Permohonan Suntik Mati Warga Batam Bentuk Protes','https://www.tempo.co/politik/yusril-permohonan-suntik-mati-warga-batam-bentuk-protes-2311895')])

topic('iran','Perang Iran: kapal kena ranjau di Hormuz, serangan tanker berlanjut; minyak bertahan di sekitar US$90','world','geopolitik','energi',['energi','politik'],
 ['Iran','Selat Hormuz','Amerika Serikat'],
 'Sebuah kapal menabrak ranjau di Selat Hormuz dan Iran mengklaim menembak jatuh drone AS, sementara serangan terhadap kapal tanker berlanjut. Harga minyak bertahan di sekitar US$90 per barel di tengah gangguan itu.',
 [a(AJ,'Iran war live: Vessel hits mine in Hormuz as Iran claims downed US drones','https://www.aljazeera.com/news/liveblog/2026/12/24/iran-war-live-houthi-drones-target-riyadh-four-tankers-ablaze-in-hormuz'),
  a(KT,'Harga Minyak Bertahan di US$ 90, Serangan Kapal Tanker di Selat Hormuz Berlanjut','https://internasional.kontan.co.id/news/harga-minyak-bertahan-di-us-90-serangan-kapal-tanker-di-selat-hormuz-berlanjut')])

topic('lebanon','Lebanon: Hizbullah hentikan sementara protes saat Natal, PM kecam perusuh','world','geopolitik','politik',['politik'],
 ['Lebanon','Hizbullah'],
 'Demonstrasi pendukung Hizbullah di Beirut sempat meningkat hingga memunculkan kekhawatiran perang saudara, sebelum Hizbullah menghentikan sementara protes untuk Natal dan Perdana Menteri Lebanon mengecam para perusuh.',
 [a(AJ,'Hezbollah pauses protests for Christmas as Lebanon’s PM condemns rioters',AJZ+'hezbollah-pauses-protests-for-christmas-as-lebanons-pm-condemns-rioters'),
  a(R,'Demonstasi Pendukung Hizbullah di Beirut Meningkat, Lebanon di Ambang Perang Saudara?','https://news.republika.co.id/berita/tqjwg8320/demonstasi-pendukung-hizbullah-di-beirut-meningkat-lebanon-di-ambang-perang-saudara')])

topic('pakistan','Bom di upacara pemakaman di barat laut Pakistan tewaskan sedikitnya 27 orang','world','geopolitik','umum',[],
 ['Pakistan'],
 'Ledakan bom bunuh diri di lokasi salat jenazah di Pakistan barat laut menewaskan sedikitnya 27 orang.',
 [a(AJ,'Bomb kills at least 27 people at funeral ceremony in northwestern Pakistan',AJZ+'bomb-kills-at-least-10-people-at-funeral-ceremony-in-northwestern-pakistan'),
  a(L,'Ledakan Bom di Lokasi Salat Jenazah di Pakistan Tewaskan Sedikitnya 27 Orang',L6+'global/read/8359875/ledakan-bom-di-lokasi-salat-jenazah-di-pakistan-tewaskan-sedikitnya-27-orang')])

topic('thrormas','Pemprov Jabar larang ormas minta THR Natal, warga diminta lapor ke 110','id','sosial','umum',['politik'],
 ['Dedi Mulyadi','Jawa Barat'],
 'Gubernur Jawa Barat Dedi Mulyadi melarang organisasi kemasyarakatan meminta THR Natal dan meminta warga melapor ke layanan 110 bila menemukan praktik tersebut.',
 [a(A,'Pemprov Jabar larang Ormas minta THR Natal, warga diminta lapor 110',ANT+'5936558/pemprov-jabar-larang-ormas-minta-thr-natal-warga-diminta-lapor-110'),
  a(R,'KDM Larang Ormas di Jabar Minta THR Natal, Warga Diminta Lapor ke 110','https://news.republika.co.id/berita/tqk1a6409/kdm-larang-ormas-di-jabar-minta-thr-natal-warga-diminta-lapor-ke-110')])

topic('asnjabar','Dedi Mulyadi akan potong tunjangan ASN Jabar yang berlibur ke luar negeri saat Nataru','id','politik','politik',['politik'],
 ['Dedi Mulyadi','Jawa Barat','ASN'],
 'Gubernur Jawa Barat Dedi Mulyadi menyatakan akan memotong tunjangan aparatur sipil negara yang berlibur ke luar negeri selama libur Natal dan Tahun Baru.',
 [a(TI,'Dedi Mulyadi akan Potong Tunjangan ASN yang Libur ke Luar Negeri','https://tirto.id/dedi-mulyadi-akan-potong-tunjangan-asn-yang-libur-ke-luar-negeri-ie7X'),
  a(A,'KDM ancam potong tunjangan ASN yang libur ke luar negeri saat Nataru',ANT+'5935979/kdm-ancam-potong-tunjangan-asn-yang-libur-ke-luar-negeri-saat-nataru')])

topic('bbmnataru','Pemerintah tambah stok BBM jelang Nataru, kebutuhan Pertalite naik 6%','id','energi','energi',['energi'],
 ['Pertamina','BBM','Nataru'],
 'Pemerintah menambah stok BBM menjelang Natal dan Tahun Baru setelah kebutuhan Pertalite diperkirakan naik sekitar 6%; penambahan stok disebut sudah dilakukan sejak November.',
 [a(L,'Jelang Natal dan Tahun Baru, Stok BBM Ditambah Sejak November 2026',L6+'bisnis/read/8359785/jelang-natal-dan-tahun-baru-stok-bbm-ditambah-sejak-november-2026'),
  a(KD,'Kebutuhan Pertalite Naik 6 Persen, Pemerintah Tambah Stok BBM Jelang Nataru','https://katadata.co.id/berita/energi/6b2cccd8e7c7f/kebutuhan-pertalite-naik-6-persen-pemerintah-tambah-stok-bbm-jelang-nataru')])

topic('superleague','Super League: Borneo FC libas Arema FC 4-0 dan naik ke peringkat 8','id','olahraga','umum',[],
 ['Super League','Borneo FC','Arema FC'],
 'Borneo FC menang telak 4-0 atas Arema FC dalam lanjutan Super League dan naik ke peringkat delapan klasemen.',
 [a(K,'Klasemen Super League 2026-2027: Libas Arema FC 4-0, Borneo FC ke Peringkat 8','https://bola.kompas.com/read/2026/12/24/17451718/klasemen-super-league-2026-2027-libas-arema-fc-4-0-borneo-fc-ke-peringkat-8'),
  a(CN,'Klasemen Super League setelah Borneo FC Bantai Arema FC 4-0',CNI+'olahraga/20261224202557-142-1442757/klasemen-super-league-setelah-borneo-fc-bantai-arema-fc-4-0')])

radar = [
 {"o":"Tempo","t":"PGN dan Pertagas Bakal Merger","u":"https://www.tempo.co/ekonomi/bp-bumn-dan-pertamina-akan-gabungkan-pgn-pertagas--2311717"},
 {"o":"CNBC Indonesia","t":"Resmi, Tarif Listrik 13 Golongan Pelanggan PLN per 24 Desember 2026","u":"https://www.cnbcindonesia.com/news/20261224063506-4-796967/resmi-tarif-listrik-13-golongan-pelanggan-pln-per-24-desember-2026"},
 {"o":"Katadata","t":"PLN Gandeng Bank Tanah Siapkan Lahan untuk Proyek Listrik dan PLTS 100 GWp","u":"https://katadata.co.id/berita/energi/6b2cd144093f5/pln-gandeng-bank-tanah-siapkan-lahan-untuk-proyek-listrik-dan-plts-100-gwp"},
 {"o":"Kontan","t":"PLN dan Pertamina Garap Pembangkit Panas Bumi 45 MW, Target Operasi Desember 2028","u":"https://industri.kontan.co.id/news/pln-dan-pertamina-garap-pembangkit-panas-bumi-45-mw-target-operasi-desember-2028"},
 {"o":"Republika","t":"Investasi Infrastruktur Energi Dinilai Topang Pertumbuhan Ekonomi Nasional","u":"https://ekonomi.republika.co.id/berita/tqk3im487/investasi-infrastruktur-energi-dinilai-topang-pertumbuhan-ekonomi-nasional"},
 {"o":"Kompas","t":"Pertamina Pastikan Pasokan BBM Terjaga Pascakebakaran Kendaraan di SPBU Kiniar Minahasa","u":"https://makassar.kompas.com/read/2026/12/24/172217878/pertamina-pastikan-pasokan-bbm-terjaga-pascakebakaran-kendaraan-di-spbu"},
 {"o":"Antara","t":"Pemprov Sumsel usulkan kredit SPBU berlanjut setelah Satgas","u":"https://www.antaranews.com/video/5936540/pemprov-sumsel-usulkan-kredit-spbu-berlanjut-setelah-satgas"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 24 Desember 2026" dan "Kamis (24/12/2026)")'
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 24 Desember 2026" dan "Kamis (24/12/2026)")'
JUM = '; ditambah pencarian "Jumat (25/12/2026)" untuk dini hari 25 Des (hasilnya sebagian besar artikel kalender lama dan diabaikan)'
NAS = '; ditambah pencarian "nasional Kamis 24 Desember 2026"'
vias = {
 'antara':(FETCH+JUM+NAS+'; artikel kanal daerah dipakai hanya bila judulnya merujuk hari ini',False,False),
 'detik':(FETCH+JUM+NAS+'; judul dengan ID artikel sebelum d-8811000 (23 Des atau lebih lama) diabaikan',False,False),
 'cnn':(FETCH+JUM+'; URL bertanggal sebelum 20261224 diabaikan',False,False),
 'liputan6':(FETCH+JUM,False,False),
 'kumparan':(FETCH+JUM+'; artikel kalender/jadwal lama diabaikan',False,False),
 'cnbc':(FETCH+JUM+'; URL bertanggal sebelum 20261224 diabaikan',False,False),
 'katadata':(FETCH+'; artikel kalender lama dan peringatan cuaca otomatis databoks diabaikan',False,False),
 'republika':(FETCH+'; artikel ber-ID lama (sebelum tqj) diabaikan',False,False),
 'kompas':(SRCH+JUM+NAS+'; URL bertanggal sebelum 2026/12/24 diabaikan',False,False),
 'tempo':(SRCH+'; artikel ber-ID lama diabaikan',False,False),
 'tirto':(SRCH+'; pencarian kedua sebagian besar menghasilkan halaman jadwal salat sehingga diabaikan',False,False),
 'kontan':(SRCH+'; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261224 diabaikan',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti pencarian khusus situs "news December 24 2026" dan "news December 25 2026" (URL bertanggal 2026/12/24)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 24 Des (URL bertanggal 2026-12-24)',False,False),
 'nikkei':('Satu pencarian khusus situs per tanggal 24 Des; judul tanpa tanggal di URL, tidak ada yang diberitakan media lain',False,False),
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
 {"label":"Rupiah spot","value":"Rp18.430","unit":"/US$","change":"menguat","dir":"up","note":"Penutupan Kamis 24 Des menurut judul berita Kontan (\"Rupiah Ditutup Menguat ke Rp 18.430 per Dolar AS\"); Kontan juga mencatat rupiah menguat dua hari beruntun di Rp18.427 pada siang hari. Persentase perubahan tidak tercantum di judul dan isi halaman tidak dapat dibuka pada run ini","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18430-per-dolar-as-kamis-2412-ini-gerak-valas-asia"},
 {"label":"IHSG","value":"5.189,2","unit":"","change":"+0,05%","dir":"up","note":"Penutupan Rabu 23 Des (CNBC Indonesia), hari bursa terakhir sebelum libur Natal; BEI libur 24–25 Des. Bisnis (24 Des) mencatat IHSG sepekan melemah 0,04% dengan net sell asing Rp697,8 miliar","src":"https://www.cnbcindonesia.com/market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892"},
 {"label":"Brent","value":"US$90,34","unit":"/barel","change":"-0,3%","dir":"down","note":"Harga terbaru Kamis 24 Des menurut judul berita Kontan (\"Brent ke US$ 90,34 per Barel\"), turun dari penutupan US$90,65 yang dilaporkan Kontan setelah Brent anjlok lebih dari 3%. Persentase dihitung dari kedua angka itu; isi halaman tidak dapat dibuka sehingga jam pencatatan persis belum terverifikasi","src":"https://internasional.kontan.co.id/news/harga-minyak-dunia-kembali-turun-kamis-2412-brent-ke-us-9034-per-barel"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia; tidak ada RDG dalam jendela ini dan RDG berikutnya pada Januari 2027. Kontan (24 Des) menulis kenaikan BI-Rate belum cukup mendongkrak rupiah","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 + 13 putaran 2 + 8 pencarian "Jumat (25/12/2026)"/"news December 25 2026" + 3 pencarian "nasional Kamis 24 Desember 2026"; masing-masing 10 judul
headlinesRead = 16*10 + 13*10 + 8*10 + 3*10
dropped = ['Gibran mundur dari jabatan Wapres dan diterima Prabowo — dalam judul yang terkumpul hanya CNBC Indonesia yang memberitakannya langsung; judul Kompas menyebut "Wapres Amran" dalam berita lain (masuk topik Papua), tetapi tidak jelas membahas pengunduran diri itu',
           'Koalisi partai nonparlemen desak pembahasan RUU Pemilu — hanya Kompas',
           'Rapat Menhan Sjafrie dengan Kabareskrim dan Jampidsus — hanya CNBC Indonesia',
           'Eks staf pribadi Kapolri terseret kasus makar dan perubahan UU TNI setelah putusan MK — hanya Tempo',
           'Tabrakan kapal di Pelabuhan Merak — hanya CNN Indonesia',
           'Gempa M5,4 Mentawai dan M5,6 Pulau Karatung — hanya Liputan6',
           'Pembicaraan kerja sama mesin Nissan–Toyota — hanya Nikkei Asia',
           'Ledakan mobil di Damaskus dan benda terbang ditembak jatuh Finlandia — hanya Al Jazeera']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

new=dict(old)
new.update({
 "updated":"2026-12-25T06:05:00+07:00",
 "updatedLabel":"Jumat, 25 Desember 2026 · 06.05 WIB",
 "window":"Jendela berita: 24 Des 2026 00.00 – 25 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-24T00:00:00+07:00","end":"2026-12-25T05.30:00+07:00".replace('05.30','05:30'),"researched":"25 Desember 2026, 05.23–06.05 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":old['method'],
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
