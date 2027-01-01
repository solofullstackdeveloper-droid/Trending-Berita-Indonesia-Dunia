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
AJN='https://www.aljazeera.com/news/2027/1/1/'
BE='https://ekonomi.bisnis.com/read/20270101/'
BF='https://foto.bisnis.com/view/20270101/'
KAT='https://katadata.co.id/'
TMP='https://www.tempo.co/'
RE='https://ekonomi.republika.co.id/berita/'
RV='https://visual.republika.co.id/berita/'

# Artikel yang judulnya jelas membahas dua topik
CNN_3ATURAN = a(CN,'3 Peraturan Mulai Berlaku 1 Januari 2027: Zero ODOL hingga UMP',CNI+'ekonomi/20270101074042-532-1445110/3-peraturan-mulai-berlaku-1-januari-2027-zero-odol-hingga-ump')
KAT_6KEB = a(KD,'6 Kebijakan Berlaku Mulai 2027: Ekspor Wajib via Portal NADI, Tarif Transportasi',KAT+'berita/industri/6b37319eb6737/6-kebijakan-berlaku-mulai-2027-ekspor-wajib-via-portal-nadi-tarif-transportasi')

topic('wisata','Libur hari pertama 2027: Ragunan, Ancol, Monas dan TMII diserbu pengunjung, warga berburu matahari terbit pertama','id','sosial','umum',[],
 ['Pemprov DKI','Ragunan','Ancol'],
 'Hari pertama 2027 dipakai warga untuk berwisata: Taman Margasatwa Ragunan yang menggratiskan tiket dipadati lebih dari 100 ribu pengunjung, ratusan ribu orang berburu tiket gratis Ancol, Monas dan TMII ramai, sementara wisatawan menyambut matahari terbit pertama di Mandalika, Borobudur, dan sejumlah daerah lain.',
 [a(CN,'Tiket Gratis, Ragunan Diserbu 101 Ribu Pengunjung saat Tahun Baru',CNI+'gaya-hidup/20270101152500-269-1445221/tiket-gratis-ragunan-diserbu-101-ribu-pengunjung-saat-tahun-baru'),
  a(CN,'Yuk Jalan-jalan, Ini Daftar Tempat Wisata Gratis di Jakarta 1 Januari',CNI+'gaya-hidup/20270101100544-269-1445133/yuk-jalan-jalan-ini-daftar-tempat-wisata-gratis-di-jakarta-1-januari'),
  a(CN,'FOTO: Ratusan Ribu Orang Buru Tiket Gratis Ancol di Hari Pertama 2027','https://cnnindonesia.com/gaya-hidup/20270101160304-272-1445232/foto-ratusan-ribu-orang-buru-tiket-gratis-ancol-di-hari-pertama-2027'),
  a(L,'Hari Pertama 2027, Hampir 16 Ribu Orang Serbu Monas',L6+'news/read/8363183/hari-pertama-2027-hampir-16-ribu-orang-serbu-monas'),
  a(L,'Diprediksi Tembus 100.000 Pengunjung, Begini Rekayasa Parkir di Ragunan',L6+'news/read/8363202/diprediksi-tembus-100000-pengunjung-begini-rekayasa-parkir-di-ragunan'),
  a(L,'Ragunan Dipadati 101 Ribu Pengunjung pada Hari Pertama 2027',L6+'photo/read/8363120/ragunan-dipadati-101-ribu-pengunjung-pada-hari-pertama-2027'),
  a(KU,'Masuk Gratis di Hari Pertama 2027, Ragunan Dipadati Hampir 82 Ribu Pengunjung',KUM+'zamachsyari-chawarazmi/masuk-gratis-di-hari-pertama-2027-ragunan-dipadati-hampir-82-ribu-pengunjung-28sS5q9NSfC'),
  a(KU,'Foto: Libur Tahun Baru, 81 Ribu Pengunjung Padati Ragunan',KUM+'dzaki-fadilah-1769404930948412040/foto-libur-tahun-baru-81-ribu-pengunjung-padati-ragunan-28sVWezkcFZ'),
  a(KU,'Foto: Menyambut Matahari Terbit Pertama 2027 di Sejumlah Daerah',KUM+'aditia-noviansyah/foto-menyambut-matahari-terbit-pertama-2027-di-sejumlah-daerah-28sO35Xs8sY'),
  a(B,'Libur Tahun Baru 2027, Taman Margasatwa Ragunan Dipadati 147.757 Pengunjung','https://regional.bisnis.com/read/20270102/382/2033514/libur-tahun-baru-2027-taman-margasatwa-ragunan-dipadati-147757-pengunjung'),
  a(B,'Wisatawan Sambut Sunrise Pertama 2027 di Pantai Mandalika, Lombok',BF+'2033411/wisatawan-sambut-sunrise-pertama-2027-di-pantai-mandalika-lombok'),
  a(K,'Khusus Hari Ini, Atlantis Ancol Buka hingga Jam 8 Malam','https://travel.kompas.com/read/2027/01/01/130517527/khusus-hari-ini-atlantis-ancol-buka-hingga-jam-8-malam'),
  a(A,'Taman Mini suguhkan wisata budaya dan konser musik liburan Tahun Baru',ANT+'5946399/taman-mini-suguhkan-wisata-budaya-dan-konser-musik-liburan-tahun-baru'),
  a(T,'Warga Jakarta Nikmati Libur Akhir Tahun di Mal',TMP+'foto/arsip/warga-jakarta-nikmati-libur-akhir-tahun-di-mal-2313111'),
  a(R,'Sambut Tahun Baru, Wisatawan Nikmati Sunrise Pertama di Borobudur',RV+'tqyk0c375/sambut-tahun-baru-wisatawan-nikmati-sunrise-pertama-di-borobudur')])

topic('perayaan','Malam pergantian tahun 2027: lautan manusia di Bundaran HI, Tugu Yogya dan Bandung, 2.027 drone dan kembang api, KRL catat rekor 1,3 juta penumpang','id','sosial','umum',[],
 ['Pemprov DKI','KAI Commuter'],
 'Detik-detik pergantian tahun dirayakan dengan kerumunan besar di Bundaran HI, Tugu Yogyakarta, Asia Afrika Bandung, dan Solo, dengan atraksi 2.027 drone serta kembang api di berbagai kota hingga IKN. Commuter Line Jabodetabek mencatat rekor 1,3 juta pengguna pada malam tahun baru, dan pagi harinya jalan-jalan protokol Jakarta tampak lengang.',
 [a(C,'Jadi Lautan Manusia, Momen Detik-Detik Tahun Baru 2027 di Bundaran HI',CNB+'news/20270101021450-7-798998/jadi-lautan-manusia-momen-detik-detik-tahun-baru-2027-di-bundaran-hi'),
  a(B,'Ribuan Warga Padati Bundaran HI, 2.027 Drone dan Pesta Kembang Api Meriahkan Tahun Baru 2027',BF+'2033409/ribuan-warga-padati-bundaran-hi-2027-drone-dan-pesta-kembang-api-meriahkan-tahun-baru-2027'),
  a(B,'Tahun Baru 2027, Pesta Kembang Api dan Atraksi Cahaya Meriahkan Sejumlah Kota di Indonesia',BF+'2033420/tahun-baru-2027-pesta-kembang-api-dan-atraksi-cahaya-meriahkan-sejumlah-kota-di-indonesia'),
  a(K,'Kembang Api Hiasi Langit Solo Saat Tahun Baru 2027, Warga Sampai Berhenti di Tengah Jalan','https://regional.kompas.com/read/2027/01/01/054129878/kembang-api-hiasi-langit-solo-saat-tahun-baru-2027-warga-sampai-berhenti-di'),
  a(KU,'Momen Lautan Manusia Padati Tugu Yogya Sambut Tahun Baru 2027',KUM+'kumparannews/momen-lautan-manusia-padati-tugu-yogya-sambut-tahun-baru-2027-28sFxhncO0t'),
  a(KU,'Detik-Detik Pergantian Tahun di Asia Afrika Bandung, Damkar Semprotkan Air Diiringi Lighting Show',KUM+'kumparannews/detik-detik-pergantian-tahun-di-asia-afrika-bandung-damkar-semprotkan-air-diiringi-lighting-show-28sG3kWd0Am'),
  a(KU,'Jalan Sudirman-Thamrin Lengang usai Perayaan Tahun Baru 2027',KUM+'raga-imam1510129690512/jalan-sudirman-thamrin-lengang-usai-perayaan-tahun-baru-2027-28sNpxfrGLT'),
  a(CN,'FOTO: Gemerlap Tahun Baru 2027, Jam Gadang hingga IKN Bermandi Cahaya','https://cnnindonesia.com/nasional/20270101092907-22-1445119/foto-gemerlap-tahun-baru-2027-jam-gadang-hingga-ikn-bermandi-cahaya'),
  a(R,'Rekor Baru, Commuter Line Jabodetabek Layani 1,3 Juta Pengguna Malam Tahun Baru',RE+'tqydin370/rekor-baru-commuter-line-jabodetabek-layani-13-juta-pengguna-malam-tahun-baru'),
  a(R,'Jakarta Lengang pada Hari Pertama Tahun 2027',RV+'tqyht0375/jakarta-lengang-pada-hari-pertama-tahun-2027'),
  a(D,'Tahun Baruan di Jakarta, 3 Hal Ini yang Perlu Diketahui','https://news.detik.com/berita/d-8822686/tahun-baruan-di-jakarta-3-hal-ini-yang-perlu-diketahui')])

topic('sampah','Sampah sisa perayaan Tahun Baru: 102,4 ton diangkut di Jakarta, 19,41 ton di Solo, 6 ton di Surabaya, tanaman Bundaran HI rusak','id','sosial','umum',[],
 ['Pemprov DKI','DLH DKI'],
 'Dinas Lingkungan Hidup DKI mengerahkan 2.350 petugas dan mengangkut 102,4 ton sampah sisa perayaan malam tahun baru di Jakarta. Kota lain juga mencatat lonjakan sampah, antara lain 19,41 ton yang masuk TPA Putri Cempo Solo dan 6 ton di Surabaya, sementara sejumlah tanaman di Bundaran HI ditemukan rusak.',
 [a(B,'Jakarta Bersihkan 102,4 Ton Sampah Tahun Baru, DLH DKI Kerahkan 2.350 Petugas','https://regional.bisnis.com/read/20270101/382/2033428/jakarta-bersihkan-1024-ton-sampah-tahun-baru-dlh-dki-kerahkan-2350-petugas'),
  a(T,'Perayaan Tahun Baru di Jakarta Sisakan 102,4 Ton Sampah',TMP+'politik/perayaan-tahun-baru-di-jakarta-sisakan-102-4-ton-sampah-2313065'),
  a(CN,'Dinas LH Angkut 102,4 Ton Sampah Perayaan Tahun Baru di Jakarta',CNI+'nasional/20270101092129-20-1445116/dinas-lh-angkut-1024-ton-sampah-perayaan-tahun-baru-di-jakarta'),
  a(CN,'FOTO: Tumpukan Sampah dalam Hening Jakarta Usai Pesta','https://cnnindonesia.com/nasional/20270101115418-22-1445158/foto-tumpukan-sampah-dalam-hening-jakarta-usai-pesta'),
  a(K,'19,41 Ton Sampah Masuk TPA Putri Cempo Pascaperayaan Malam Tahun Baru 2027 di Solo','https://regional.kompas.com/read/2027/01/01/162900078/1941-ton-sampah-masuk-tpa-putri-cempo-pascaperayaan-malam-tahun-baru-2027'),
  a(L,'Sampah Perayaan Tahun Baru 2027 di Surabaya Capai 6 Ton',L6+'news/read/8363254/sampah-perayaan-tahun-baru-2027-di-surabaya-capai-6-ton'),
  a(KU,'Foto: Usai Perayaan Tahun Baru, Sejumlah Tanaman di Bundaran HI Rusak',KUM+'aditia-noviansyah/foto-usai-perayaan-tahun-baru-sejumlah-tanaman-di-bundaran-hi-rusak-28sRX4O11C3')])

topic('emas','Harga emas Antam dan Pegadaian di hari pertama 2027: Antam naik ke Rp2,427 juta per gram, Galeri24 dan UBS bervariasi','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian'],
 'Harga emas batangan Antam dibuka naik pada hari pertama 2027 ke sekitar Rp2,427 juta per gram, sementara harga emas di Pegadaian (Galeri24, UBS) bergerak bervariasi dan harga perak Antam stabil. Pergerakan ini terjadi setelah emas dunia mencatat kinerja tahunan yang buruk pada 2026.',
 [a(A,'Hari pertama 2027 harga emas Antam kini dibanderol Rp2,427 juta/gram','https://antaranews.com/berita/5945815/hari-pertama-2027-harga-emas-antam-kini-dibanderol-rp2427-juta-gram'),
  a(A,'Daftar harga lengkap emas Galeri24-Antam-UBS di Pegadaian awal 2027',ANT+'5945811/daftar-harga-lengkap-emas-galeri24-antam-ubs-di-pegadaian-awal-2027'),
  a(K,'Harga Emas Antam Hari Ini 1 Januari 2027 Naik Tipis, Ini Rinciannya','https://money.kompas.com/read/2027/01/01/102258326/harga-emas-antam-hari-ini-1-januari-2027-naik-tipis-ini-rinciannya'),
  a(C,'Pesta Awal 2027! Harga Emas Antam Logam Mulia Hari Ini Melesat',CNB+'research/20270101084209-128-799039/pesta-awal-2027-harga-emas-antam-logam-mulia-hari-ini-melesat'),
  a(L,'Harga Emas Antam 1 Januari 2027 Naik, Ini Rincian Terbarunya',L6+'bisnis/read/8363025/harga-emas-antam-1-januari-2027-naik-ini-rincian-terbarunya'),
  a(L,'Harga Emas Pegadaian Turun pada Awal 2027, Cek Rinciannya','https://liputan6.com/bisnis/read/8363064/harga-emas-pegadaian-turun-pada-awal-2027-cek-rinciannya'),
  a(L,'Harga Perak Antam Stabil pada Awal 2027, Ini Daftar Terbarunya',L6+'bisnis/read/8363028/harga-perak-antam-stabil-pada-awal-2027-ini-daftar-terbarunya')])

topic('bbm','Harga BBM Pertamina, Shell, BP dan Vivo per 1 Januari 2027 tidak berubah','id','energi','energi',['energi','ekonomi'],
 ['Pertamina','Shell','BP-AKR','Vivo'],
 'Pertamina dan operator SPBU swasta (Shell, BP-AKR, Vivo) mempertahankan harga BBM nonsubsidi pada awal Januari 2027, sehingga tidak ada penyesuaian harga di pergantian tahun. Sejumlah media memuat daftar harga lengkap per SPBU di seluruh Indonesia.',
 [a(A,'Harga BBM terpantau tak berubah di awal tahun 2027','https://antaranews.com/berita/5945807/harga-bbm-terpantau-tak-berubah-di-awal-tahun-2027'),
  a(D,'Resmi! Ini Harga BBM Pertamina 1 Januari 2027','https://oto.detik.com/berita/d-8822699/resmi-ini-harga-bbm-pertamina-1-januari-2027'),
  a(D,'Selamat Tahun Baru, Ini Daftar Harga BBM Pertamina 1 Januari 2027','https://www.detik.com/bali/berita/d-8822746/selamat-tahun-baru-ini-daftar-harga-bbm-pertamina-1-januari-2027'),
  a(KD,'Harga BBM Pertamina, Shell, BP, Vivo Tidak Naik pada 1 Januari 2027',KAT+'berita/energi/6b370ba651784/harga-bbm-pertamina-shell-bp-vivo-tidak-naik-pada-1-januari-2027'),
  a(B,'Daftar Harga BBM di Seluruh SPBU Berlaku 1 Januari 2027',BE+'44/2033417/daftar-harga-bbm-di-seluruh-spbu-berlaku-1-januari-2027')])

topic('nadi','Ekspor batu bara, CPO dan ferroalloy wajib lewat satu pintu PT DSI/portal NADI mulai 1 Januari; ekspor perdana 58.000 ton batu bara PTBA ke Bangladesh','id','ekonomi','ekonomi',['ekonomi','energi','politik'],
 ['DSI','Danantara','PTBA','Kemendag'],
 'Mulai 1 Januari 2027 ekspor batu bara, minyak sawit, dan ferroalloy wajib melalui PT DSI dengan portal NADI; hampir 500 eksportir disebut sudah terdaftar. Pada hari pertama DSI mengawal pengiriman perdana 58.000 ton batu bara PTBA ke Bangladesh.',
 [a(C,'Resmi! Ekspor Batu Bara, CPO-Ferroalloy Via DSI Berlaku 1 Januari 2027',CNB+'news/20270101075824-4-799022/resmi-ekspor-batu-bara-cpo-ferroalloy-via-dsi-berlaku-1-januari-2027'),
  a(C,'Ekspor Satu Pintu via NADI Resmi Berlaku, DSI Cek 58.000 Ton Batu Bara',CNB+'market/20270101121203-17-799063/ekspor-satu-pintu-via-nadi-resmi-berlaku-dsi-cek-58000-ton-batu-bara'),
  a(C,'Perdana Dikawal DSI, 58.000 Ton Batu Bara PTBA Diekspor ke Bangladesh',CNB+'news/20270101154232-4-799101/perdana-dikawal-dsi-58000-ton-batu-bara-ptba-diekspor-ke-bangladesh'),
  a(B,'Resmi Berlaku 1 Januari 2027, Ekspor Batu Bara hingga Sawit Wajib Lewat Satu Pintu',BE+'12/2033407/resmi-berlaku-1-januari-2027-ekspor-batu-bara-hingga-sawit-wajib-lewat-satu-pintu'),
  a(B,'Portal NADI Mulai Beroperasi, DSI: Hampir 500 Eksportir Sudah Terdaftar',BE+'12/2033442/portal-nadi-mulai-beroperasi-dsi-hampir-500-eksportir-sudah-terdaftar'),
  KAT_6KEB])

topic('odol','Kebijakan Zero ODOL berlaku serentak 1 Januari: truk kelebihan muatan dan dimensi mulai ditindak, Sumsel larang truk ODOL di jalan umum','id','politik','politik',['politik','ekonomi'],
 ['Kemenhub','Kementerian PU','Korlantas'],
 'Larangan truk kelebihan dimensi dan muatan (Zero ODOL) mulai berlaku serentak pada 1 Januari 2027. Kementerian PU menyebut kebijakan ini untuk menekan kerusakan jalan nasional dan tol, sementara Sumatera Selatan langsung melarang truk ODOL melintas di jalan umum.',
 [a(A,'Kementerian PU: Zero ODOL tekan laju kerusakan jalan nasional dan tol',ANT+'5945975/kementerian-pu-zero-odol-tekan-laju-kerusakan-jalan-nasional-dan-tol'),
  a(B,'Sumsel Larang Truk ODOL Melintasi Jalan Umum Mulai Hari Ini','https://regional.bisnis.com/read/20270101/527/2033495/sumsel-larang-truk-odol-melintasi-jalan-umum-mulai-hari-ini'),
  CNN_3ATURAN])

topic('aturan','Aturan baru berlaku awal 2027: UMP 2027 di seluruh provinsi, tarif baru transportasi Jakarta, dan rangkaian kebijakan lain','id','politik','politik',['politik','ekonomi'],
 ['Pemprov DKI','Kemnaker','Transjakarta'],
 'Sejumlah kebijakan mulai berlaku pada pergantian tahun, di antaranya upah minimum provinsi 2027 dan tarif baru angkutan umum Jakarta yang bisa dicek melalui simulator JakLingko. Beberapa media merangkum daftar aturan yang berlaku sejak 1 Januari, dari ekspor satu pintu hingga tarif transportasi.',
 [a(B,'Lengkap! Daftar UMP 2027 & Kenaikannya di Seluruh Indonesia, Berlaku per 1 Januari 2027',BE+'12/2033392/lengkap-daftar-ump-2027-kenaikannya-di-seluruh-indonesia-berlaku-per-1-januari-2027'),
  a(R,'Pengguna Transportasi Jakarta Bisa Cek Kesesuaian Tarif Melalui Simulator JakLingko','https://news.republika.co.id/berita/tqytu4487/pengguna-transportasi-jakarta-bisa-cek-kesesuaian-tarif-melalui-simulator-jaklingko'),
  CNN_3ATURAN, KAT_6KEB])

topic('jkn','BPJS Kesehatan uji coba tiga perubahan layanan JKN mulai 2027, termasuk KRIS di empat daerah','id','politik','politik',['politik'],
 ['BPJS Kesehatan','Kemenkes'],
 'BPJS Kesehatan memulai uji coba tiga perubahan sistem layanan JKN pada awal 2027, termasuk penerapan kelas rawat inap standar (KRIS) di empat daerah. Media menjelaskan dampak perubahan itu bagi peserta.',
 [a(C,'4 Daerah Ini Jadi Lokasi Uji Coba Kris JKN per 1 Januari 2027',CNB+'news/20270101055648-4-799010/4-daerah-ini-jadi-lokasi-uji-coba-kris-jkn-per-1-januari-2027'),
  a(L,'BPJS Kesehatan Uji Coba 3 Perubahan dalam Sistem Layanan JKN','https://kesehatan.liputan6.com/info-sehat/read/8363168/bpjs-kesehatan-uji-coba-3-perubahan-dalam-sistem-layanan-jkn'),
  a(KD,'Ada Tiga Perubahan Besar JKN Mulai 2027, Ini Dampak bagi Peserta BPJS Kesehatan',KAT+'berita/nasional/6b3719669578b/ada-tiga-perubahan-besar-jkn-mulai-2027-ini-dampak-bagi-peserta-bpjs-kesehatan')])

topic('pupuk','Penebusan pupuk subsidi 2027 dibuka 1 Januari, alokasi 9,8 juta ton dan penebusan disesuaikan periode tanam','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Pupuk Indonesia','Kementan'],
 'Petani sudah bisa menebus pupuk bersubsidi sejak 1 Januari 2027 untuk mengejar musim tanam, dengan alokasi 9,8 juta ton. Kementan memperketat tata kelola sehingga penebusan disesuaikan dengan periode tanam.',
 [a(CN,'Kejar Musim Tanam, Penebusan Pupuk Subsidi Resmi Dibuka 1 Januari 2027',CNI+'ekonomi/20270101150904-97-1445217/kejar-musim-tanam-penebusan-pupuk-subsidi-resmi-dibuka-1-januari-2027'),
  a(R,'Pergantian Tahun, Petani di Tiga Wilayah Waktu Indonesia Tebus Pupuk Bersubsidi',RE+'tqyiu5483/pergantian-tahun-petani-di-tiga-wilayah-waktu-indonesia-tebus-pupuk-bersubsidi'),
  a(R,'Alokasi Pupuk Subsidi 9,8 Juta Ton pada 2027, Pupuk Indonesia: Petani Bisa Tebus Mulai 1 Januari',RE+'tqyeph416/alokasi-pupuk-subsidi-98-juta-ton-pada-2027-pupuk-indonesia-petani-bisa-tebus-mulai-1-januari'),
  a(R,'Pupuk Subsidi 2027 Bisa Ditebus Mulai 1 Januari, Ini Ketentuannya',RE+'tqya99416/pupuk-subsidi-2027-bisa-ditebus-mulai-1-januari-ini-ketentuannya'),
  a(R,'Kementan Perketat Tata Kelola Pupuk Subsidi 2027, Penebusan Disesuaikan Periode Tanam',RE+'tqycag416/kementan-perketat-tata-kelola-pupuk-subsidi-2027-penebusan-disesuaikan-periode-tanam')])

topic('parimo','Banjir bandang di Parigi Moutong, Sulawesi Tengah: 4 tewas dan belasan hilang di awal tahun','id','sosial','umum',[],
 ['BPBD','Parigi Moutong'],
 'Banjir bandang menerjang Kabupaten Parigi Moutong, Sulawesi Tengah, pada hari pertama 2027; sedikitnya empat orang tewas dan 12–14 orang dilaporkan hilang. BPBD mendirikan posko induk sebagai pusat informasi penanganan.',
 [a(KT,'Banjir Bandang Terjang Sulawesi Tengah, 4 Orang Tewas dan 14 Hilang','https://nasional.kontan.co.id/news/banjir-bandang-terjang-sulawesi-tengah-4-orang-tewas-dan-14-hilang'),
  a(C,'Potret Dampak Banjir Bandang Parigi Moutong! 4 Tewas, 12 Hilang','https://cnbcindonesia.com/news/20270101175233-7-799107/potret-dampak-banjir-bandang-parigi-moutong-4-tewas-12-hilang'),
  a(A,'BPBD Parigi Moutong dirikan posko induk sebagai pusat informasi','https://antaranews.com/berita/5946703/bpbd-parigi-moutong-dirikan-posko-induk-sebagai-pusat-informasi'),
  a(AJ,'At least 4 killed in flash flooding on Indonesia’s Sulawesi',AJN+'at-least-4-killed-in-flash-flooding-on-indonesias-sulawesi')])

topic('banjir','Banjir dan longsor di sejumlah daerah lain: Luwu Utara, Bekasi, Tanah Datar dan Kerinci','id','sosial','umum',[],
 ['BPBD'],
 'Selain Parigi Moutong, banjir merendam ratusan rumah dan lahan di Luwu Utara dan Kerinci, longsor serta banjir bandang menerjang permukiman di Tanah Datar, sedangkan banjir di Kota Bekasi surut pada Jumat pagi.',
 [a(K,'Banjir Rendam Desa Beringin Jaya Luwu Utara, 300 KK dan Ratusan Hektare Lahan Terdampak','https://regional.kompas.com/read/2027/01/01/204656378/banjir-rendam-desa-beringin-jaya-luwu-utara-300-kk-dan-ratusan-hektare'),
  a(K,'Banjir di Kota Bekasi Surut pada Jumat Pagi, Kondisi Kembali Normal','https://megapolitan.kompas.com/read/2027/01/01/10043201/banjir-di-kota-bekasi-surut-pada-jumat-pagi-kondisi-kembali-normal'),
  a(R,'Longsor dan Banjir Bandang Terjang Permukiman di Tanah Datar',RV+'tqyk7h375/longsor-dan-banjir-bandang-terjang-permukiman-di-tanah-datar'),
  a(R,'Tahun Baru, Ratusan Rumah di Kerinci Terendam Banjir',RV+'tqyjlq375/tahun-baru-ratusan-rumah-di-kerinci-terendam-banjir')])

topic('cuaca','BMKG peringatkan hujan lebat di 15 wilayah pada hari pertama 2027','id','sosial','umum',[],
 ['BMKG'],
 'BMKG memperingatkan potensi hujan lebat di 15 wilayah pada 1 Januari 2027, termasuk hujan ringan di puluhan daerah Jawa Timur, dan warga di sejumlah kota diminta waspada.',
 [a(C,'BMKG Ungkap 15 Wilayah Berpotensi Diguyur Hujan Lebat 1 Januari 2027',CNB+'news/20270101081622-4-799024/bmkg-ungkap-15-wilayah-berpotensi-diguyur-hujan-lebat-1-januari-2027'),
  a(L,'Hujan Berpotensi di Sejumlah Kota, Warga Diminta Waspada',L6+'news/read/8363004/hujan-berpotensi-di-sejumlah-kota-warga-diminta-waspada'),
  a(D,'Hari Pertama Tahun Baru 2027, 28 Wilayah Jatim Berpotensi Hujan Ringan','https://www.detik.com/jatim/berita/d-8822325/hari-pertama-tahun-baru-2027-28-wilayah-jatim-berpotensi-hujan-ringan')])

topic('arus','Arus libur Tahun Baru: one way ke Puncak dan Anyer, kendaraan ke Palimanan dominasi Tol Cikampek, Korlantas rilis data kecelakaan Operasi Lilin','id','sosial','umum',[],
 ['Korlantas','Polri','Jasa Marga'],
 'Polisi menerapkan sistem satu arah menuju Puncak Bogor dan Pantai Anyer pada 1 Januari, sementara arus ke arah Palimanan mendominasi Gerbang Tol Cikampek Utama. Korlantas Polri merilis data kecelakaan selama Operasi Lilin, dan kecelakaan di Tol Gempas menewaskan dua penumpang.',
 [a(CN,'Pagi 1 Januari 2027, Polisi Terapkan One Way Arah Puncak Bogor',CNI+'nasional/20270101104948-20-1445147/pagi-1-januari-2027-polisi-terapkan-one-way-arah-puncak-bogor'),
  a(L,'One Way Diterapkan, Begini Kondisi Lalu Lintas Menuju Pantai Anyer',L6+'regional/read/8363157/one-way-diterapkan-begini-kondisi-lalu-lintas-menuju-pantai-anyer'),
  a(L,'Korlantas Ungkap Data Kecelakaan Selama Operasi Lilin',L6+'news/read/8363251/korlantas-ungkap-data-kecelakaan-selama-operasi-lilin'),
  a(L,'Xpander Hantam Kendaraan di Tol Gempas, 2 Penumpang Tak Selamat',L6+'regional/read/8363086/xpander-hantam-kendaraan-di-tol-gempas-2-penumpang-tak-selamat'),
  a(B,'Arus Kendaraan ke Palimanan Dominasi Tol Cikampek Utama',BF+'2033481/arus-kendaraan-ke-palimanan-dominasi-tol-cikampek-utama')])

topic('pesan','Pesan awal tahun pejabat: Prabowo ajak jaga keselamatan, Wapres Amran soal kunci Indonesia maju, surat Menkeu Suahasil, Menag serukan syukur','id','politik','politik',['politik'],
 ['Prabowo','Amran','Suahasil','Menag'],
 'Presiden Prabowo berpesan agar masyarakat menjaga keselamatan dan membantu sesama di tahun baru, Wapres Amran menyampaikan kunci Indonesia maju pada 2027, Menkeu Suahasil menulis surat kepada seluruh pegawai Kemenkeu tentang APBN 2026, dan Menag mengajak umat memperkuat syukur, sabar, dan doa.',
 [a(B,'Pesan Prabowo pada Tahun Baru 2027: Jaga Keselamatan dan Bantu Sesama','https://kabar24.bisnis.com/read/20270101/15/2033405/pesan-prabowo-pada-tahun-baru-2027-jaga-keselamatan-dan-bantu-sesama'),
  a(L,'Amran Ungkap Kunci Indonesia Maju dan Sejahtera pada 2027',L6+'news/read/8363058/amran-ungkap-kunci-indonesia-maju-dan-sejahtera-pada-2027'),
  a(C,'Menkeu Suahasil Tulis Surat Buat Semua Pegawai, Ungkit APBN 2026',CNB+'news/20270101065810-4-799015/menkeu-suahasil-tulis-surat-buat-semua-pegawai-ungkit-apbn-2026'),
  a(K,'Pesan Menag di Awal Tahun 2027: Perkuat Syukur, Sabar, dan Doa','https://cahaya.kompas.com/aktual/27A01083100290/pesan-menag-di-awal-tahun-2027--perkuat-syukur-sabar-dan-doa')])

topic('ibadah','Ibadah hari pertama 2027: misa Tahun Baru di Katedral, salat Jumat pertama di Istiqlal, pesan Tahun Baru Paus Leo','id','sosial','umum',[],
 ['Gereja Katedral','Istiqlal','Paus Leo'],
 'Jemaat memadati Gereja Katedral dan GPIB Immanuel Jakarta dalam misa Tahun Baru yang digelar tiga sesi, dan Masjid Istiqlal menggelar salat Jumat pertama 2027. Di Vatikan, Paus Leo menyampaikan pesan Tahun Baru yang berisi peringatan bagi dunia.',
 [a(KU,'Jemaat Padati Gereja Katedral dan GPIB Immanuel Jakarta di Hari Pertama 2027',KUM+'zamachsyari-chawarazmi/jemaat-padati-gereja-katedral-dan-gpib-immanuel-jakarta-di-hari-pertama-2027-28sOcLzjDUm'),
  a(KU,'Suasana Salat Jumat Pertama 2027 di Masjid Istiqlal Jakarta',KUM+'zamachsyari-chawarazmi/suasana-salat-jumat-pertama-2027-di-masjid-istiqlal-jakarta-28sRjganctQ'),
  a(K,'Ada Tiga Sesi, Ini Jadwal Misa Tahun Baru 1 Januari 2027 di Gereja Katedral','https://megapolitan.kompas.com/read/2027/01/01/08282241/ada-tiga-sesi-ini-jadwal-misa-tahun-baru-1-januari-2027-di-gereja'),
  a(C,'Sampaikan Pesan Tahun Baru 2027, Paus Leo Beri Peringatan Ini',CNB+'news/20270101181208-4-799115/sampaikan-pesan-tahun-baru-2027-paus-leo-beri-peringatan-ini')])

topic('gaza','Serangan Israel di Gaza menewaskan hingga 20 warga Palestina di awal tahun, serangan pemukim di Tepi Barat','world','geopolitik','politik',['politik'],
 ['Israel','Palestina','Hamas'],
 'Serangan Israel di Jalur Gaza pada hari pertama 2027 menewaskan 15–20 warga Palestina, termasuk anak-anak dan tujuh kerabat seorang reporter Al Jazeera; Kontan menyebutnya jumlah korban tertinggi sejak Eisenkot menjabat. Di Tepi Barat, dua anak Palestina terluka dalam serangan pemukim.',
 [a(KT,'Serangan Israel di Gaza Tewaskan 18 Orang, Tertinggi Sejak Eisenkot Menjabat','https://internasional.kontan.co.id/news/serangan-israel-di-gaza-tewaskan-18-orang-tertinggi-sejak-eisenkot-menjabat'),
  a(AJ,'Israeli attacks kill 20 Palestinians in deadly start to new year in Gaza',AJN+'israeli-attacks-in-gaza-kill-13-including-two-children'),
  a(AJ,'New Year attacks kill seven relatives of Al Jazeera reporter in Gaza','https://www.aljazeera.com/video/newsfeed/2027/1/1/new-year-attacks-kill-seven-relatives-of-al-jazeera-reporter-in-gaza'),
  a(AJ,'Two Palestinian children injured during Israeli settler attack in West Bank',AJN+'two-palestinian-children-injured-during-israeli-settler-attack-in-west-bank'),
  a(KU,'Awal Tahun Berdarah di Gaza, 15 Orang Tewas Diserang Israel',KUM+'muhammad-lutfan-darmawan/awal-tahun-berdarah-di-gaza-15-orang-tewas-diserang-israel-28se1xIJWOX')])

topic('tembaga','Trump berlakukan tarif 15% untuk impor tembaga olahan ke AS mulai awal 2027','world','ekonomi','ekonomi',['ekonomi'],
 ['Trump','AS'],
 'Presiden AS Donald Trump mengenakan tarif 15% atas impor tembaga olahan yang berlaku pada awal 2027, langkah yang disebut sebagai gebrakan dagang pertama tahun ini dan berpotensi memengaruhi negara pemasok tembaga.',
 [a(C,'Trump Bikin Gebrakan di Awal 2027, Tarif Tembaga AS Naik 15%',CNB+'news/20270101092324-4-799051/trump-bikin-gebrakan-di-awal-2027-tarif-tembaga-as-naik-15'),
  a(AJ,'Trump announces 15 percent tariff on copper imports to US','https://www.aljazeera.com/economy/2027/1/1/trump-announces-15-percent-tariff-on-copper-imports-to-us'),
  a(NK,'Trump hits refined copper imports with 15% tariff','https://asia.nikkei.com/economy/trade-war/trump-tariffs/trump-hits-refined-copper-imports-with-15-tariff')])

topic('rokok','Inggris resmi larang penjualan rokok seumur hidup bagi generasi kelahiran 2009 ke atas','world','sosial','umum',['politik'],
 ['Inggris'],
 'Larangan penjualan rokok bagi siapa pun yang lahir pada 2009 atau sesudahnya mulai berlaku di Inggris pada 1 Januari 2027, sehingga generasi tersebut tidak akan pernah bisa membeli rokok secara legal.',
 [a(KT,'Inggris Resmi Larang Penjualan Rokok bagi Generasi Kelahiran 2009 ke Atas','https://internasional.kontan.co.id/news/inggris-resmi-larang-penjualan-rokok-bagi-generasi-kelahiran-2009-ke-atas'),
  a(T,'UK Lifetime Tobacco Ban for Gen Alpha Takes Effect Jan. 1','https://en.tempo.co/amp/2126713/uk-lifetime-tobacco-ban-for-gen-alpha-takes-effect-jan-1')])

radar = [
 {"o":"Republika","t":"Tanggulangi Pencemaran akibat Tumpahan Minyak, PEL Siap Layani Pelabuhan se-Indonesia","u":"https://ekonomi.republika.co.id/berita/tqyrw3416/tanggulangi-pencemaran-akibat-tumpahan-minyak-pel-siap-layani-pelabuhan-seindonesia"},
 {"o":"Bisnis","t":"Rencana Moratorium Smelter Nikel, Ekonom Soroti Ketimpangan Bahan Baku","u":"https://ekonomi.bisnis.com/read/20270101/44/2033406/rencana-moratorium-smelter-nikel-ekonom-soroti-ketimpangan-bahan-baku"},
 {"o":"CNBC Indonesia","t":"Perang Timur Tengah Membara, Harga Minyak Dunia Mengamuk di Akhir 2026","u":"https://www.cnbcindonesia.com/research/20270101073236-128-799019/perang-timur-tengah-membara-harga-minyak-dunia-mengamuk-di-akhir-2026"},
 {"o":"Bloomberg","t":"Trump Says Nothing Imminent on Iran Amid Worries of New Strikes","u":"https://www.bloomberg.com/news/articles/2027-01-01/trump-says-nothing-imminent-iran-worries-new-strikes-middle-east"},
]

outlets = old['outlets']
DT = '("berita 1 Januari 2027" dan "Jumat (1/1/2027)")'
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
NAS = '; ditambah pencarian "nasional Jumat 1 Januari 2027"'
FW = 'Halaman tidak dapat dibuka (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs "news January 1 2027" dan "January 1, 2027"'
vias = {
 'antara':(FETCH+NAS+'; hanya ID artikel 5945700 ke atas (1 Jan) yang dipakai; rekap "Kemarin", situs biro daerah dan artikel kalender diabaikan',False,False),
 'detik':(FETCH+NAS+'; hanya ID d-8822300 ke atas (1 Jan) yang dipakai; kalender, daftar libur dan renungan diabaikan',False,False),
 'cnn':(FETCH+'; hanya URL bertanggal 20270101 yang dipakai; jadwal siaran diabaikan',False,False),
 'liputan6':(FETCH+'; hanya ID artikel 8363000 ke atas (1 Jan) yang dipakai; kalender diabaikan',False,False),
 'kumparan':(FETCH+'; hanya artikel ber-ID 28sD ke atas (1 Jan) yang dipakai',False,False),
 'cnbc':(FETCH+'; hanya URL bertanggal 20270101 yang dipakai',False,False),
 'katadata':(FETCH+'; hanya artikel ber-ID 6b37 ke atas (1 Jan) yang dipakai; kalender dan peringatan cuaca otomatis databoks diabaikan',False,False),
 'republika':(FETCH+'; halaman kanal/tag diabaikan; hanya artikel ber-ID tqy* (1 Jan) yang dipakai, ID tqx* bertanggal 31 Des',False,False),
 'kompas':(SRCH+'; hanya URL bertanggal 2027/01/01 (dan kanal Cahaya bertanggal 27A01) yang dipakai; twibbon dan kalender diabaikan',False,False),
 'tempo':(SRCH+'; hanya artikel ber-ID di atas 2312960 (sesudah 31 Des) dan Tempo English bertanggal 1 Jan yang dipakai; edisi harian dan sindikasi tanpa tanggal diabaikan',False,False),
 'tirto':(SRCH+NAS+'; hasil pencarian hanya memuat artikel bertanggal sebelum 1 Jan (kode iff*/ifg* = 31 Des), kalender dan jadwal salat — tidak ada judul dalam jendela',False,True),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai hanya bila judul jelas merujuk peristiwa 1 Jan 2027',False,False),
 'bisnis':(SRCH+'; hanya URL bertanggal 20270101/20270102 yang dipakai',False,False),
 'aljazeera':(FW+'; hanya URL bertanggal 2027/1/1 yang dipakai',False,False),
 'bloomberg':(FW+'; hanya URL bertanggal 2027-01-01 yang dipakai',False,False),
 'nikkei':('Pencarian khusus situs "news January 1 2027" dan "January 1, 2027"; URL tanpa tanggal, dipakai hanya bila peristiwanya jelas terjadi 1 Jan',False,False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
}
assert set(vias)==set(outlets), set(outlets)^set(vias)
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
    assert not any(outlets[x['o']].get('failed') for x in t['articles']), t['id']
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
    sh=[e for e in x['entities'] if e in y['entities']]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={x['u'] for t in T_ for x in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.476","unit":"/US$","change":"menguat","dir":"up","note":"Penutupan spot Kamis 31 Des 2026, perdagangan terakhir sebelum libur Tahun Baru (pasar tutup 1 Jan), menurut Kontan (\"Rupiah Ditutup Menguat ke Rp 18.476 Per Dolar AS Hari Ini (31/12), Asia Terkoreksi\") dan CNN Indonesia. Belum ada perdagangan baru dalam jendela ini","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18476-per-dolar-as-hari-ini-3112-asia-terkoreksi"},
 {"label":"IHSG","value":"5.151,49","unit":"","change":"+0,60%","dir":"up","note":"Penutupan Rabu 30 Des, hari terakhir perdagangan BEI 2026 (CNBC Indonesia); bursa libur 31 Des dan 1 Jan, perdagangan 2027 dibuka Senin 4 Jan. Tempo (1 Jan) mencatat IHSG anjlok 41% sepanjang 2026","src":"https://www.cnbcindonesia.com/market/20261230154929-17-798508/ihsg-ditutup-menguat-060-ke-515149-di-hari-terakhir-bursa-2026"},
 {"label":"Brent","value":"naik ≈6%","unit":"harian","change":"naik","dir":"up","note":"Kontan: Brent \"melesat 6%\" pada perdagangan penutup 2026 (31 Des); CNBC Indonesia (1 Jan) menyebut harga minyak \"mengamuk\" di akhir 2026 karena perang Timur Tengah. Pasar minyak libur 1 Jan. Level penutupan per barel tidak tercantum di judul yang terbaca dan halaman berita tidak dapat dibuka pada run ini, sehingga angka absolut tidak ditampilkan","src":"https://internasional.kontan.co.id/news/tutup-tahun-2026-harga-minyak-brent-melesat-6"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des 2026 (naik dari 6,00%), dilaporkan Bisnis dan Kontan; tidak ada RDG dalam jendela ini. Bisnis (2 Jan) memuat jadwal RDG BI 2027; RDG pertama tahun ini berlangsung Januari 2027. Tidak ditemukan berita perubahan BI-Rate sesudah 16 Des","src":"https://ekonomi.bisnis.com/read/20261216/9/2030066/breaking-bi-naikkan-bi-rate-jadi-625-di-desember-2026"},
]
# judul dibaca: 16 pencarian "berita 1 Januari 2027"/"news January 1 2027" + 16 pencarian "Jumat (1/1/2027)"/"January 1, 2027"
# + 3 pencarian "nasional Jumat 1 Januari 2027" + 4 pencarian data pasar/BI-Rate (3 pencarian Reuters/AP/BBC ditolak); masing-masing 10 judul
headlinesRead = 39*10
dropped = ['Serangan siber sistem Dukcapil dan opsi gugatan warga, pemecatan Idham Holik, korupsi BUMN — hanya Tempo (edisi majalah)',
           'Satgas Percepatan Investasi dipimpin Wapres Amran dan investasi Rp17.000 triliun — Kontan (tanggal tidak pasti) dan Tempo; tidak dihitung karena tanggal Kontan tidak jelas',
           'Rusia dituduh langgar gencatan senjata Tahun Baru, IEU-CEPA mulai berlaku, kebakaran pemasok Maruti Suzuki, Bea Cukai Jakarta bidik Rp642,8 miliar — hanya Kontan',
           'Pemakaman Thareq Habibie di TPU Tanah Kusir — dalam jendela hanya CNN Indonesia (Bisnis bertanggal 31 Des)',
           'Aturan SIM binding WhatsApp di India, MotoGP 2027, penerbangan mendarat di 2026 — hanya CNN Indonesia',
           'Aturan baru berkunjung ke Malaysia — dalam jendela hanya CNBC Indonesia (Detik kemungkinan 31 Des)',
           'Pengeroyokan dua pria di Cilincing, PBSI umumkan 72 atlet Pelatnas 2027, Galeri Nasional dibuka setelah Idulfitri, Uzbekistan pimpin CIS, Jakarta kota global — hanya Antara',
           'Gunung Ibu erupsi, jembatan Kendal ambruk, Irish Bella melahirkan — hanya Kumparan',
           'Stasiun Ciomas layani libur Nataru — hanya Liputan6',
           'AI ancam lapangan kerja (Said Iqbal), Bea Cukai Tanjung Priok lampaui target — hanya Katadata',
           'Tarif AS untuk mobil Kanada naik ke 35%, aturan bahasa Mandarin di Xinjiang, badai California, Machado serukan protes di Venezuela, ledakan truk di New York — hanya Al Jazeera',
           'Lai Ching-te soal Tiongkok, RUU AI Tiongkok, Zahid keluar kabinet Malaysia, longsor salju Kashmir, vonis Martinelli, program sekolah California — hanya Bloomberg',
           'RUU larangan mobil Tiongkok di AS, PLTA Jepang, Subaru Impreza — Nikkei Asia, tanggal tidak pasti',
           'Tirto — tidak ada judul bertanggal 1 Jan dalam hasil pencarian',
           'Kalender, tanggal merah, twibbon, renungan harian dan jadwal salat — bukan berita, diabaikan']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik; judul dari pencarian data pasar tidak dihitung sebagai topik.')
new=dict(old)
new.update({
 "updated":"2027-01-02T06:00:00+07:00",
 "updatedLabel":"Sabtu, 2 Januari 2027 · 06.00 WIB",
 "window":"Jendela berita: 1 Jan 2027 00.00 – 2 Jan 2027 05.40 WIB",
 "cutoff":{"start":"2027-01-01T00:00:00+07:00","end":"2027-01-02T05:40:00+07:00","researched":"2 Januari 2027, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'].replace('16 media','15 media'),
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
