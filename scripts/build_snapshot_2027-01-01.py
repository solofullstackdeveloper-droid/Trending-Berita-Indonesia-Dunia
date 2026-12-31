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
AJN='https://www.aljazeera.com/news/2026/12/31/'
BLN='https://www.bloomberg.com/news/articles/2026-12-31/'
NKA='https://asia.nikkei.com/'
DTK='https://www.detik.com/'
NDT='https://news.detik.com/berita/'
TMP='https://www.tempo.co/'
KTI='https://internasional.kontan.co.id/news/'
KTV='https://investasi.kontan.co.id/news/'
KTN='https://nasional.kontan.co.id/news/'
KAT='https://katadata.co.id/'
TIR='https://tirto.id/'
RB='https://regional.bisnis.com/read/20261231/'
KB='https://kabar24.bisnis.com/read/20261231/15/'

# Artikel yang dipakai di dua topik (judul jelas membahas keduanya)
INTERVENSI = a(L,'Intervensi BI Angkat Rupiah ke 18.470 per Dolar AS',L6+'bisnis/read/8362680/intervensi-bi-angkat-rupiah-ke-18470-per-dolar-as')

topic('gempa','Gempa M6,8 (dimutakhirkan BMKG jadi M6,4) di tenggara Trenggalek: terasa hingga Yogyakarta, Bali dan NTB, bangunan rusak di tiga provinsi, perjalanan kereta sempat dihentikan','id','sosial','umum',[],
 ['BMKG','BNPB','Trenggalek','KAI'],
 'Gempa kuat dari dasar laut di tenggara Trenggalek mengguncang selatan Jawa pada pagi hari terakhir 2026 dan terasa hingga Yogyakarta, Bali, dan NTB. BMKG menjelaskan pemicunya, BNPB mencatat kerusakan bangunan di tiga provinsi dengan satu korban luka berat, sementara puluhan perjalanan kereta di Daop 5, Daop 9, dan KRL Jogja–Solo sempat berhenti atau terlambat.',
 [a(K,'BNPB: Gempa Trenggalek Akibatkan Kerusakan Bangunan di 3 Provinsi','https://nasional.kompas.com/read/2026/12/31/11443511/bnpb-gempa-trenggalek-akibatkan-kerusakan-bangunan-di-3-provinsi'),
  a(K,'Terekam CCTV Berdurasi 1 Menit 6 Detik, Detik-detik Pasien Puskesmas Panik Saat Gempa Trenggalek Mengguncang Ponorogo','https://surabaya.kompas.com/read/2026/12/31/141209378/terekam-cctv-berdurasi-1-menit-6-detik-detik-detik-pasien-puskesmas-panik'),
  a(K,'Gempa Trenggalek, 14 Perjalanan KA di Daop 5 Purwokerto Sempat Berhenti','https://regional.kompas.com/read/2026/12/31/113013578/gempa-trenggalek-14-perjalanan-ka-di-daop-5-purwokerto-sempat-berhenti'),
  a(B,'Gempa M6,8 Guncang Tenggara Trenggalek, BMKG Sebut Imbas Aktivitas Lempeng Dasar Laut',RB+'526/2033233/gempa-m68-guncang-tenggara-trenggalek-bmkg-sebut-imbas-aktivitas-lempeng-dasar-laut'),
  a(B,'Dampak Gempa Trenggalek: 13 Rumah dan 6 Fasum Rusak di 5 Daerah Jatim, Korban Nihil',RB+'526/2033267/dampak-gempa-trenggalek-13-rumah-dan-6-fasum-rusak-di-5-daerah-jatim-korban-nihil'),
  a(C,'Trenggalek Gempa M6,8, Terasa Sampai Blitar & Cilacap',CNB+'news/20261231094937-4-798676/trenggalek-gempa-m68-terasa-sampai-blitar-cilacap'),
  a(C,'Gempa M 6,8 Guncang Trenggralek, Terasa Sampai Bali-Yogyakarta',CNB+'tech/20261231095749-37-798681/gempa-m-68-guncang-trenggralek-terasa-sampai-bali-yogyakarta'),
  a(KT,'Gempa Bumi M 6,8 Guncang Jatim, Getaran Terasa Hingga Yogyakarta dan NTB',KTN+'gempa-bumi-m-68-guncang-jatim-getaran-terasa-hingga-yogyakarta-dan-ntb'),
  a(L,'Gempa Trenggalek, 24 Bangunan di 6 Kecamatan Rusak',L6+'regional/read/8362889/gempa-trenggalek-24-bangunan-di-6-kecamatan-rusak'),
  a(CN,'Gempa Magnitudo 6,8 Guncang Trenggalek Jatim',CNI+'nasional/20261231092812-20-1444727/gempa-magnitudo-68-guncang-trenggalek-jatim'),
  a(CN,'BMKG Ungkap Pemicu Gempa M6,4 Trenggalek Jelang Tutup Tahun 2026',CNI+'teknologi/20261231101509-199-1444742/bmkg-ungkap-pemicu-gempa-m64-trenggalek-jelang-tutup-tahun-2026'),
  a(CN,'BNPB: Gempa Trenggalek Berdampak di 3 Provinsi, Satu Orang Luka Berat',CNI+'nasional/20261231141041-20-1444871/bnpb-gempa-trenggalek-berdampak-di-3-provinsi-satu-orang-luka-berat'),
  a(KU,'Foto: Gempa Magnitudo 6,4 Rusak Bangunan Sekolah di Tulungagung',KUM+'dzaki-fadilah-1769404930948412040/foto-gempa-magnitudo-6-4-rusak-bangunan-sekolah-di-tulungagung-28s3ogcxVxH'),
  a(KU,'Kota-Kota yang Rasakan Gempa 6,8 M di Selatan Jawa: Malang, Bantul, Wonosobo hingga Denpasar',KUM+'nurul-hidayati/kota-kota-yang-rasakan-gempa-6-8-m-di-selatan-jawa-malang-bantul-wonosobo-hingga-denpasar-28s0DuYSObI'),
  a(KU,'Perjalanan 7 KA Daop 9 Jember Sempat Berhenti Imbas Gempa Trenggalek, AMUS Disiagakan di 9 Stasiun',KUM+'zahit-arofat/perjalanan-7-ka-daop-9-jember-sempat-berhenti-imbas-gempa-trenggalek-amus-disiagakan-di-9-stasiun-28s33DqTSyf'),
  a(TI,'Gempa M 6,8 Pagi Ini Guncang Trenggalek, Terasa hingga Jogja',TIR+'gempa-m68-pagi-ini-guncang-trenggalek-hingga-yogyakarta-iffn'),
  a(T,'14 Kereta Api di Purwokerto Sempat Berhenti Akibat Gempa',TMP+'ekonomi/14-kereta-api-di-purwokerto-sempat-berhenti-akibat-gempa-2312955'),
  a(D,'KRL Jogja-Solo Molor 24 Menit Imbas Gempa Trenggalek',DTK+'jogja/bisnis/d-8821650/krl-jogja-solo-molor-24-menit-imbas-gempa-trenggalek')])

topic('pengamanan','Pengamanan dan rekayasa lalu lintas malam Tahun Baru 2027: Kapolri tinjau titik keramaian, 30 ruas jalan Jakarta ditutup, warga diminta tak konvoi','id','sosial','umum',['politik'],
 ['Polri','Kapolri','Pemprov DKI','Dishub DKI','Paspampres'],
 'Kapolri meninjau pos pengamanan di Ancol dan Bundaran HI serta menyatakan situasi Aceh hingga Papua kondusif, sementara ribuan personel disiagakan di Jakarta. Dishub DKI menutup 30 ruas jalan untuk car free night mulai pukul 17.00 WIB, ratusan ribu kendaraan meninggalkan Jakarta, arus ke Puncak naik, dan Polri meminta warga merayakan tanpa konvoi atau balap liar.',
 [a(A,'Kapolri tinjau Pos Pengamanan Ancol jelang malam tahun baru',ANT+'5945003/kapolri-tinjau-pos-pengamanan-ancol-jelang-malam-tahun-baru'),
  a(A,'Kapolri tinjau kesiapan pengamanan Tahun Baru di Bundaran HI',ANT+'5945119/kapolri-tinjau-kesiapan-pengamanan-tahun-baru-di-bundaran-hi'),
  a(A,'Kapolri: Situasi kamtibmas kondusif jelang perayaan Tahun Baru',ANT+'5945279/kapolri-situasi-kamtibmas-kondusif-jelang-perayaan-tahun-baru'),
  a(L,'Polri Minta Warga Rayakan Tahun Baru Tanpa Konvoi dan Balap Liar',L6+'news/read/8362783/polri-minta-warga-rayakan-tahun-baru-tanpa-konvoi-dan-balap-liar'),
  a(L,'Kapolri Pantau Malam Tahun Baru, Aceh dan Papua Jadi Perhatian',L6+'news/read/8362914/kapolri-pantau-malam-tahun-baru-aceh-dan-papua-jadi-perhatian'),
  a(L,'Jelang Malam Tahun Baru, Kendaraan ke Puncak Naik 25 Persen',L6+'regional/read/8362810/jelang-malam-tahun-baru-kendaraan-ke-puncak-naik-25-persen'),
  a(L,'331 Ribu Kendaraan Tinggalkan Jakarta Jelang Tahun Baru',L6+'news/read/8362962/331-ribu-kendaraan-tinggalkan-jakarta-jelang-tahun-baru'),
  a(K,'Catat! Rekayasa Lalu Lintas Malam Tahun Baru Jakarta Mulai Pukul 17.00 WIB','https://megapolitan.kompas.com/read/2026/12/31/09411871/catat-rekayasa-lalu-lintas-malam-tahun-baru-jakarta-mulai-pukul-1700-wib'),
  a(B,'Malam Tahun Baru 2027, Dishub DKI Tutup 30 Jalan dan Ubah Rute TransJakarta',RB+'382/2033209/malam-tahun-baru-2027-dishub-dki-tutup-30-jalan-dan-ubah-rute-transjakarta'),
  a(B,'Cegah Anak Terpisah dari Orang Tua, Satpol PP Beri Imbauan saat Tahun Baru',RB+'382/2033332/cegah-anak-terpisah-dari-orang-tua-satpol-pp-beri-imbauan-saat-tahun-baru'),
  a(C,'30 Jalan Jakarta Ditutup Saat Malam Tahun Baru 2027, Cek Alternatifnya',CNB+'lifestyle/20261231075935-33-798607/30-jalan-jakarta-ditutup-saat-malam-tahun-baru-2027-cek-alternatifnya'),
  a(CN,'Kapolri: Kamtibmas Aceh hingga Papua Jelang Tahun Baru 2027 Kondusif',CNI+'nasional/20261231210957-12-1445068/kapolri-kamtibmas-aceh-hingga-papua-jelang-tahun-baru-2027-kondusif'),
  a(KU,'Perayaan Malam Tahun Baru 2027, 30 Ruas Jalan di Jakarta Ditutup Mulai Pukul 17.00 WIB',KUM+'kumparannews/perayaan-malam-tahun-baru-2027-30-ruas-jalan-di-jakarta-ditutup-mulai-pukul-17-00-wib-28rzFBcsK9d'),
  a(KU,'Polda Metro Jaya Kerahkan 2.000 Polantas Amankan Perayaan Malam Tahun Baru di Monas-HI',KUM+'zahit-arofat/polda-metro-jaya-kerahkan-2-000-polantas-amankan-perayaan-malam-tahun-baru-di-monas-hi-28s4fCbcdXN'),
  a(TI,'Polisi Siapkan 3.357 Personel Kawal Malam Tahun Baru 2027 di DKI',TIR+'polisi-siapkan-3357-personel-kawal-malam-tahun-baru-2027-di-dki-iffH'),
  a(KD,'Ada Car Free Night Tahun Baru 2027 di Jakarta, 30 Jalan Ditutup','https://otomotif.katadata.co.id/news/ada-car-free-night-tahun-baru-2027-di-jakarta-30-jalan-ditutup-25887'),
  a(D,'Yang Perlu Diketahui soal Perayaan Malam Tahun Baru di Jakarta',NDT+'d-8820885/yang-perlu-diketahui-soal-perayaan-malam-tahun-baru-di-jakarta'),
  a(R,'Paspampres Gelar Serah Terima Kawal Istana Malam Tahun Baru 2027','https://news.republika.co.id/berita/tqxdje1430000/paspampres-gelar-serah-terima-kawal-istana-malam-tahun-baru-2027')])

topic('habibie','Putra bungsu BJ Habibie, Thareq Kemal Habibie, meninggal dunia; tokoh dan pejabat melayat, pemakaman menunggu kepulangan keluarga','id','sosial','umum',['politik'],
 ['Thareq Kemal Habibie','BJ Habibie','Didit Prabowo'],
 'Thareq Kemal Habibie, putra bungsu Presiden ketiga BJ Habibie yang dikenal menekuni teknologi hijau, meninggal dunia pada 31 Desember. Sejumlah tokoh dan pejabat, termasuk Didit Prabowo, melayat ke rumah duka di Patra Kuningan; keluarga menyebut pemakaman digelar setelah anggota keluarga tiba di Indonesia.',
 [a(K,'Putra BJ Habibie, Thareq Kemal Habibie Meninggal Dunia','https://nasional.kompas.com/read/2026/12/31/12473981/putra-bj-habibie-thareq-kemal-habibie-meninggal-dunia'),
  a(B,'Putra Bungsu Habibie, Thareq Kemal Habibie Meninggal Dunia',KB+'2033271/putra-bungsu-habibie-thareq-kemal-habibie-meninggal-dunia'),
  a(B,'Sejumlah Tokoh RI Sambangi Rumah Duka Thareq Kemal Habibie',KB+'2033310/sejumlah-tokoh-ri-sambangi-rumah-duka-thareq-kemal-habibie'),
  a(B,'Thareq Habibie Dimakamkan Besok, Tunggu Kepulangan Keluarga ke RI',KB+'2033351/thareq-habibie-dimakamkan-besok-tunggu-kepulangan-keluarga-ke-ri'),
  a(KT,'Thareq Kemal, Putra BJ Habibie Meninggal Dunia, Dikenal Lewat Teknologi Hijau',KTN+'thareq-kemal-habibie-putra-bj-habibie-meninggal-dunia-tekuni-teknologi-hijau'),
  a(CN,'Karangan Bunga dan Doa di Rumah Duka Thareq Kemal Habibie',CNI+'nasional/20261231151640-20-1444900/karangan-bunga-dan-doa-di-rumah-duka-thareq-kemal-habibie'),
  a(KU,'Didit Prabowo Takziah ke Rumah Duka Thareq Habibie, Keluarga Ungkap Rencana Pemakaman Besok',KUM+'fadjar-hadi/didit-prabowo-takziah-ke-rumah-duka-thareq-habibie-keluarga-ungkap-rencana-pemakaman-besok-28sAfADzj1A'),
  a(KU,'Sejumlah Tokoh-Pejabat Melayat ke Rumah Duka Thareq Kemal Habibie di Patra Kuningan',KUM+'fadjar-hadi/sejumlah-tokoh-pejabat-melayat-ke-rumah-duka-thareq-kemal-habibie-di-patra-kuningan-28s6cjEMWI3'),
  a(D,'Riwayat Sakit Putra Bungsu BJ Habibie Thareq Kemal Sebelum Meninggal','https://health.detik.com/berita-detikhealth/d-8821807/riwayat-sakit-putra-bungsu-bj-habibie-thareq-kemal-sebelum-meninggal')])

topic('transportasi','Layanan transportasi umum malam Tahun Baru: tarif Rp1, jam operasi diperpanjang, kereta jarak jauh berhenti di Jatinegara','id','sosial','umum',['ekonomi'],
 ['TransJakarta','KAI','KRL','MRT'],
 'Operator transportasi di Jakarta menerapkan tarif Rp1 pada malam pergantian tahun dan memperpanjang jam operasi TransJakarta, MRT, dan LRT. KAI menambah pemberhentian kereta jarak jauh di Jatinegara, sementara penumpang KRL pada hari terakhir 2026 masih hampir 500 ribu orang dan tiga stasiun di sekitar Bundaran HI diperkirakan padat.',
 [a(K,'Hari Ini Naik Transjakarta Cuma Rp 1','https://otomotif.kompas.com/read/2026/12/31/062200415/hari-ini-naik-transjakarta-cuma-rp-1'),
  a(KD,'Jadwal Transjakarta, LRT dan MRT Diperpanjang di Tahun Baru 2027','https://otomotif.katadata.co.id/news/jadwal-transjakarta-lrt-dan-mrt-diperpanjang-di-tahun-baru-2027-25888'),
  a(KU,'Penumpang KRL Jabodetabek Masih Nyaris Capai 500 Ribu Orang pada Hari Terakhir 2026',KUM+'muhammad-darisman/penumpang-krl-jabodetabek-masih-nyaris-capai-500-ribu-orang-pada-hari-terakhir-2026-28s6dQJxWpv'),
  a(TI,'Ramai Tahun Baru di Bundaran HI, 3 Stasiun KRL Diprediksi Padat',TIR+'ramai-tahun-baru-di-bundaran-hi-3-stasiun-krl-diprediksi-padat-ifgQ'),
  a(D,'21 KA Berhenti di Stasiun Jatinegara Saat Malam Tahun Baru, Ini Daftarnya',NDT+'d-8820941/21-ka-berhenti-di-stasiun-jatinegara-saat-malam-tahun-baru-ini-daftarnya')])

topic('rupiah','Rupiah menutup 2026 di Rp18.476 per dolar AS, menguat di hari terakhir setelah intervensi BI','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','Bank Indonesia','Dolar AS'],
 'Rupiah dibuka di sekitar Rp18.440, sempat bergerak di Rp18.490 pada tengah hari, lalu ditutup menguat ke Rp18.476 per dolar AS pada perdagangan terakhir 2026, dibantu intervensi Bank Indonesia saat mata uang Asia terkoreksi.',
 [a(CN,'Rupiah Gagah ke Rp18.476 per Dolar AS Menutup 2026',CNI+'ekonomi/20261231161349-78-1444932/rupiah-gagah-ke-rp18476-per-dolar-as-menutup-2026'),
  a(KT,'Rupiah Ditutup Menguat ke Rp 18.476 Per Dolar AS Hari Ini (31/12), Asia Terkoreksi',KTV+'rupiah-ditutup-menguat-ke-rp-18476-per-dolar-as-hari-ini-3112-asia-terkoreksi'),
  a(KT,'Rupiah Bergerak Tipis ke Rp 18.490 Per Dolar AS di Tengah Hari Ini (31/12)',KTV+'rupiah-bergerak-tipis-ke-rp-18490-per-dolar-as-di-tengah-hari-ini-3112'),
  a(C,'Nilai Tukar Rupiah Tutup Tahun 2026 di Level Rp18.400/US$',CNB+'market/20261231144620-17-798838/nilai-tukar-rupiah-tutup-tahun-2026-di-level-rp18400-us-'),
  a(C,'Jelang Pergantian Tahun, Rupiah Dibuka di Rp18.440/US$',CNB+'market/20261231085838-17-798655/jelang-pergantian-tahun-rupiah-dibuka-di-rp18440-us-'),
  INTERVENSI,
  a(TI,'Kurs Rupiah Hari Ini: Berisiko Melemah di Penutupan Tahun 2026',TIR+'kurs-rupiah-hari-ini-melemah-di-penutupan-tahun-2026-iffi')])

topic('emas','Harga emas dunia jatuh ke level terendah lima pekan; emas Antam dan Galeri24 ikut turun jelang Tahun Baru','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Emas'],
 'Harga emas dunia melanjutkan koreksi hingga ke level terendah dalam lima pekan, dan harga emas batangan Antam, UBS, serta Galeri24 kompak turun pada hari terakhir 2026. Analis menilai peluang investasi emas pada 2027 tetap terbuka.',
 [a(C,'Harga Emas Makin Sekarat! Jatuh ke Level Terendah 5 Pekan',CNB+'research/20261231062227-128-798593/harga-emas-makin-sekarat-jatuh-ke-level-terendah-5-pekan'),
  a(L,'Harga Emas Dunia Terpuruk ke Level Terendah 5 Pekan',L6+'bisnis/read/8362605/harga-emas-dunia-terpuruk-ke-level-terendah-5-pekan'),
  a(L,'Harga Emas Antam 31 Desember 2026 Melemah, Buyback Turun Rp 7.000',L6+'bisnis/read/8362614/harga-emas-antam-31-desember-2026-melemah-buyback-turun-rp-7000'),
  a(K,'Harga Emas Antam di Pegadaian 31 Desember 2026, Cek Rinciannya','https://money.kompas.com/read/2026/12/31/092125426/harga-emas-antam-di-pegadaian-31-desember-2026-cek-rinciannya'),
  a(KT,'Koreksi Harga Emas Berlanjut, Peluang Investasi pada 2027 Masih Terbuka',KTV+'koreksi-harga-emas-berlanjut-peluang-investasi-pada-2027-masih-terbuka'),
  a(KD,'Harga Emas Antam, UBS, Galeri24 Kompak Turun Jelang Tahun Baru 2027',KAT+'finansial/keuangan/6b35ab00adfd2/harga-emas-antam-ubs-galeri24-kompak-turun-jelang-tahun-baru-2027')])

topic('pasarglobal','Bursa global menutup 2026 melemah: Wall Street dan bursa Asia tertekan risalah The Fed, yield US Treasury dan dolar melonjak','world','ekonomi','ekonomi',['ekonomi'],
 ['Wall Street','The Fed','Dolar AS'],
 'Wall Street dan mayoritas bursa Asia melemah pada sesi terakhir 2026, tertekan kekhawatiran prospek AI dan sikap ketat The Fed. Imbal hasil US Treasury naik ke atas 5% dan indeks dolar Bloomberg mencapai level tertinggi sejak Maret 2025, sementara harga minyak dan batu bara menguat.',
 [a(KT,'Indeks Wall Street Melemah di Perdagangan Akhir 2026, Terbebani Masa Depan AI',KTV+'indeks-wall-street-melemah-di-perdagangan-akhir-2026-terbebani-masa-depan-ai'),
  a(KT,'Yield US Treasury Melonjak ke 5,13% di Akhir 2026 di Tengah Risiko Geopolitik',KTI+'yield-us-treasury-melonjak-ke-513-di-akhir-2026-di-tengah-risiko-geopolitik'),
  a(BL,'S&P 500 Sinks Toward Key Options Level as Expiration Approaches',BLN+'s-p-500-sinks-toward-key-options-level-as-expiration-approaches'),
  a(BL,'Bloomberg Dollar Spot Index Climbs as Inflation Concerns Drive Gains',BLN+'dollar-extends-rally-to-reach-highest-level-since-march-2025'),
  a(BL,'Turbulent Year for European Stocks Hinged on Iran War and AI',BLN+'turbulent-year-for-european-stocks-hinged-on-iran-war-and-ai'),
  a(L,'Bursa Asia Tertekan di Penghujung 2026, The Fed Jadi Beban',L6+'bisnis/read/8362643/bursa-asia-tertekan-di-penghujung-2026-the-fed-jadi-beban'),
  a(C,'Video: Mayoritas Bursa Asia Melemah - Harga Minyak & Batu Bara Menguat',CNB+'market/20261231122838-19-798765/video-mayoritas-bursa-asia-melemah--harga-minyak-batu-bara-menguat')])

topic('kpu','Seleksi calon anggota KPU dan Bawaslu dibuka 7 Januari 2027; August Mellaz ditetapkan Ketua KPU definitif','id','politik','politik',['politik'],
 ['KPU','Bawaslu','August Mellaz'],
 'Pemerintah mengumumkan pendaftaran calon anggota KPU dan Bawaslu dibuka mulai 7 Januari 2027, dengan tahapan yang dinilai berpacu dengan waktu menjelang pemilu berikutnya. Pada hari yang sama August Mellaz ditetapkan sebagai Ketua KPU definitif.',
 [a(KD,'Pemerintah Buka Pendaftaran Calon Anggota KPU dan Bawaslu mulai 7 Januari 2027',KAT+'berita/nasional/6b3617e6e7925/pemerintah-buka-pendaftaran-calon-anggota-kpu-dan-bawaslu-mulai-7-januari-2027'),
  a(KD,'Pendaftaran Calon Anggota KPU Dibuka Hari Ini, Begini Tahapannya hingga Terpilih',KAT+'berita/nasional/6b35f15b68178/pendaftaran-calon-anggota-kpu-dibuka-hari-ini-begini-tahapannya-hingga-terpilih'),
  a(TI,'Seleksi Calon Anggota KPU dan Bawaslu Dibuka 7 Januari 2027',TIR+'seleksi-calon-anggota-kpu-dan-bawaslu-dibuka-7-januari-2027-ifgd'),
  a(CN,'August Mellaz Ditetapkan Jadi Ketua KPU Definitif',CNI+'nasional/20261231183656-32-1445014/august-mellaz-ditetapkan-jadi-ketua-kpu-definitif'),
  a(T,'Seleksi Penyelenggara Pemilu Berpacu dengan Waktu',TMP+'politik/seleksi-penyelenggara-pemilu-berpacu-waktu-2312853')])

topic('epl','Liga Inggris pekan ke-18: MU tutup tahun dengan menang 2-0 atas Sunderland, Liverpool comeback 5-2 di Villa Park','world','olahraga','umum',[],
 ['Liga Inggris','Manchester United','Liverpool'],
 'Pekan ke-18 Liga Inggris menutup 2026 dengan kemenangan 2-0 Manchester United atas Sunderland dan comeback 5-2 Liverpool di kandang Aston Villa, sehingga klasemen akhir tahun berubah.',
 [a(D,'Man Utd Vs Sunderland: King MU Tutup Tahun dengan Kemenangan 2-0','https://sport.detik.com/sepakbola/liga-inggris/d-8820828/man-utd-vs-sunderland-king-mu-tutup-tahun-dengan-kemenangan-2-0'),
  a(K,'Hasil Lengkap dan Klasemen Pekan ke-18 Liga Inggris 2026-2027','https://bola.kompas.com/read/2026/12/31/05594808/hasil-lengkap-dan-klasemen-pekan-ke-18-liga-inggris-2026-2027'),
  a(B,'Liverpool Comeback Spektakuler 5-2 di Villa Park, Kartu Merah Mings Jadi Petaka','https://sport.bisnis.com/read/20261231/669/2033240/liverpool-comeback-spektakuler-5-2-di-villa-park-kartu-merah-mings-jadi-petaka'),
  a(CN,'Klasemen Liga Inggris Akhir 2026: MU Terus Menjauh dari Zona Merah',CNI+'olahraga/20261231055558-142-1444674/klasemen-liga-inggris-akhir-2026-mu-terus-menjauh-dari-zona-merah')])

topic('rishel','KMP Rishel kandas hampir 19 jam di Lampung; Pelindo kerahkan dua kapal tunda untuk evakuasi 327 orang','id','sosial','umum',[],
 ['KMP Rishel','Pelindo','Lampung'],
 'Kapal penyeberangan KMP Rishel kandas di perairan Lampung dengan 327 orang di dalamnya. Pelindo mengerahkan dua kapal tunda dan kapal akhirnya berhasil dievakuasi setelah tertahan hampir 19 jam.',
 [a(KD,'Bantu Evakuasi KMP Rishel di Lampung, Pelindo Kerahkan Dua Kapal Tunda',KAT+'berita/nasional/6b35d1b80c893/bantu-evakuasi-kmp-rishel-di-lampung-pelindo-kerahkan-dua-kapal-tunda'),
  a(B,'KMP Rishel Kandas di Lampung, Pelindo Kerahkan 2 Kapal Tunda untuk Evakuasi 327 Orang','https://ekonomi.bisnis.com/read/20261231/98/2033238/kmp-rishel-kandas-di-lampung-pelindo-kerahkan-2-kapal-tunda-untuk-evakuasi-327-orang'),
  a(T,'Pelindo Kirim 2 Kapal Bantu Evakuasi KMP Rishel',TMP+'ekonomi/pelindo-kirim-2-kapal-bantu-evakuasi-kmp-rishel-2312963'),
  a(L,'Kandas Hampir 19 Jam, KMP Rishel Akhirnya Dievakuasi',L6+'regional/read/8362804/kandas-hampir-19-jam-kmp-rishel-akhirnya-dievakuasi')])

topic('cuaca','BMKG prediksi hujan dan petir saat malam pergantian tahun di Jakarta, Surabaya, Semarang hingga Kalimantan; Pemprov DKI modifikasi cuaca','id','sosial','umum',[],
 ['BMKG','Pemprov DKI'],
 'BMKG memperkirakan hujan disertai petir di sejumlah kota saat malam pergantian tahun, termasuk Jakarta, Surabaya, Semarang, Sumatera Utara, dan Kalimantan, dan warga diminta menjauhi pohon besar serta baliho. Hujan sudah turun di Jakarta menjelang tengah malam meski Pemprov DKI melakukan modifikasi cuaca.',
 [a(D,'BMKG: Malam Tahun Baru Boleh Freekitiew tapi Langit Belum Tentu Free Hujan',NDT+'d-8820898/bmkg-malam-tahun-baru-boleh-freekitiew-tapi-langit-belum-tentu-free-hujan'),
  a(D,'Siap-Siap, Hujan Petir Diprakirakan Landa Surabaya Saat Pergantian Tahun',DTK+'jatim/berita/d-8820454/siap-siap-hujan-petir-diprakirakan-landa-surabaya-saat-pergantian-tahun'),
  a(D,'Prakiraan Cuaca Malam Tahun Baru di Kalimantan, Cek di Sini!',DTK+'kalimantan/berita/d-8820637/prakiraan-cuaca-malam-tahun-baru-di-kalimantan-cek-di-sini'),
  a(D,'Jakarta Hujan Jelang Tahun Baru 2027',NDT+'d-8822109/jakarta-hujan-jelang-tahun-baru-2027'),
  a(K,'BMKG Prediksi Hujan Petir Guyur Jakarta pada Malam Tahun Baru','https://megapolitan.kompas.com/read/2026/12/31/17475091/bmkg-prediksi-hujan-petir-guyur-jakarta-pada-malam-tahun-baru'),
  a(K,'BMKG Prediksi Malam Pergantian Tahun di Semarang Diguyur Hujan, Warga Diminta Jauhi Pohon Besar dan Baliho!','https://regional.kompas.com/read/2026/12/31/143402878/bmkg-prediksi-malam-pergantian-tahun-di-semarang-diguyur-hujan-warga'),
  a(KT,'Sumatera Utara Berpotensi Hujan pada Hari Terakhir 2026, Ini Prediksi Cuacanya','https://momsmoney.kontan.co.id/news/sumatera-utara-berpotensi-hujan-pada-hari-terakhir-2026-ini-prediksi-cuacanya')])

topic('perayaan','Warga padati Monas, Ancol dan Kuta; dunia sambut 2027 dengan kembang api dan upacara tradisional','world','sosial','umum',[],
 ['Tahun Baru 2027'],
 'Pantai Ancol, Monas, dan Pantai Kuta mulai dipadati warga dan wisatawan sejak sore hari terakhir 2026, sementara Pemprov Jawa Barat memilih tidak menggelar acara di Gedung Sate. Di berbagai negara, pergantian tahun disambut dengan kembang api, musik, dan upacara tradisional.',
 [a(KU,'Pantai Ancol Mulai Ramai Jelang Malam Tahun Baru 2027: Ada Kembang Api, Pengunjung Dirikan Tenda',KUM+'kumparannews/pantai-ancol-mulai-ramai-jelang-malam-tahun-baru-2027-ada-kembang-api-pengunjung-dirikan-tenda-28s6zQgKKfk'),
  a(KU,'Wisatawan Asing Mulai Padati Pantai Kuta Jelang Malam Tahun Baru: Nikmati Ombak hingga Berselancar',KUM+'kumparannews/wisatawan-asing-mulai-padati-pantai-kuta-jelang-malam-tahun-baru-nikmati-ombak-hingga-berselancar-28s6PU5mVPT'),
  a(KU,'Tahun Berganti, Luka Belum Pergi hingga Harapan Baru: Cerita Warga Menyambut 2027 di Monas',KUM+'zamachsyari-chawarazmi/tahun-berganti-luka-belum-pergi-hingga-harapan-baru-cerita-warga-menyambut-2027-di-monas-28sCdXiH3AV'),
  a(AJ,'World welcomes 2027 with fireworks, music and traditional ceremonies',AJN+'world-welcomes-2027-with-fireworks-music-and-traditional-ceremonies'),
  a(C,'Ada Pemujaan Dewi Laut, Intip Persiapan Malam Tahun Baru Banyak Negara',CNB+'news/20261231064936-7-798611/ada-pemujaan-dewi-laut-intip-persiapan-malam-tahun-baru-banyak-negara'),
  a(B,'Tak Ada Acara Tahun Baru di Gedung Sate, KDM Resmikan Jembatan Badami Karawang',RB+'548/2033257/tak-ada-acara-tahun-baru-di-gedung-sate-kdm-resmikan-jembatan-badami-karawang')])

topic('bps','BPS: ekonomi 2026 ditopang konsumsi rumah tangga yang tumbuh 5,21% dan ekonomi daerah; angka harapan hidup naik ke 74,7 tahun','id','ekonomi','ekonomi',['ekonomi'],
 ['BPS'],
 'Badan Pusat Statistik menyebut konsumsi rumah tangga yang tumbuh 5,21% masih menjadi penopang utama ekonomi 2026, bersama kinerja ekonomi daerah dan kawasan ekonomi khusus. BPS juga mencatat angka harapan hidup penduduk Indonesia naik menjadi 74,7 tahun.',
 [a(KT,'BPS: Pertumbuhan Ekonomi Nasional 2026 Ditopang Ekonomi Daerah hingga KEK',KTN+'bps-pertumbuhan-ekonomi-nasional-2026-ditopang-ekonomi-daerah-hingga-kek'),
  a(KD,'BPS Klaim Daya Beli Masyarakat Masih Kuat, Konsumsi Rumah Tangga Tumbuh 5,21%',KAT+'finansial/makro/6b35f5010dc43/bps-klaim-daya-beli-masyarakat-masih-kuat-konsumsi-rumah-tangga-tumbuh-5-21'),
  a(KD,'BPS: Angka Harapan Hidup WNI Makin Panjang, Capai 74,7 Tahun pada 2026',KAT+'finansial/makro/6b360c60a5a70/bps-angka-harapan-hidup-wni-makin-panjang-capai-74-7-tahun-pada-2026'),
  a(T,'BPS Sebut Konsumsi Masih Jadi Penopang Utama Ekonomi 2026',TMP+'ekonomi/bps-sebut-konsumsi-masih-jadi-penopang-utama-ekonomi-2026-2313008')])

topic('silva','Empat terdakwa anak dalam kasus pembunuhan Silva dituntut 20 tahun penjara','id','hukum','umum',[],
 ['Silva'],
 'Sidang kasus kematian Silva digelar dengan pemeriksaan terdakwa, dan jaksa menuntut empat terdakwa anak berhadapan dengan hukum masing-masing 20 tahun penjara.',
 [a(B,'Sidang Kasus Kematian Silva Digelar Hari Ini, 3 Terdakwa Diperiksa',RB+'526/2033270/sidang-kasus-kematian-silva-digelar-hari-ini-3-terdakwa-diperiksa'),
  a(L,'4 Terdakwa Kasus Pembunuhan Silva Dituntut 20 Tahun Penjara',L6+'regional/read/8362936/4-terdakwa-kasus-pembunuhan-silva-dituntut-20-tahun-penjara'),
  a(TI,'4 Terdakwa ABH Kasus Pembunuhan Silva Dituntut 20 Tahun Penjara',TIR+'4-terdakwa-abh-kasus-pembunuhan-silva-dituntut-20-tahun-penjara-ifgT')])

topic('mobilchina','Trump teken undang-undang yang melarang teknologi kendaraan buatan China masuk pasar AS','world','geopolitik','ekonomi',['ekonomi','politik'],
 ['Amerika Serikat','Donald Trump','China'],
 'Presiden Donald Trump menandatangani undang-undang yang melarang mobil dan teknologi kendaraan buatan China dengan alasan keamanan nasional, langkah yang dinilai menguntungkan produsen mobil AS tetapi menambah ketegangan dagang.',
 [a(AJ,'Trump signs law targeting Chinese vehicle technology over US security fears','https://www.aljazeera.com/economy/2026/12/31/trump-signs-law-targeting-chinese-vehicle-technology-over-us-security-fears'),
  a(BL,'Trump Signs Chinese Car Ban Bill in Major Win for US Automakers',BLN+'trump-signs-chinese-car-ban-bill-in-fresh-threat-to-trade-ties'),
  a(T,'Trump tanda tangani undang-undang yang larang mobil buatan China masuk ke pasar AS',TMP+'internasional/bbc/trump-tanda-tangani-undang-undang-yang-larang-mobil-buatan-china-masuk-ke-pasar-as-12644')])

topic('ledi','Jaringan narkoba Ledi: perputaran uang Rp2,6 triliun, anggota Polda Sumsel jadi tersangka, istri disebut ikut menikmati hasil','id','hukum','umum',[],
 ['Polri','Ledi'],
 'Polisi mengungkap perputaran uang jaringan narkoba Ledi mencapai Rp2,6 triliun dan menetapkan seorang anggota Polda Sumatera Selatan sebagai tersangka; istri Ledi juga disebut ikut menikmati hasil penjualan narkoba.',
 [a(L,'Perputaran Uang Jaringan Narkoba Ledi Capai Rp 2,6 T',L6+'news/read/8362865/perputaran-uang-jaringan-narkoba-ledi-capai-rp-26-t'),
  a(L,'Anggota Polda Sumsel Jadi Tersangka Jaringan Narkoba Ledi',L6+'news/read/8362846/anggota-polda-sumsel-jadi-tersangka-jaringan-narkoba-ledi'),
  a(K,'Penampilan Santi Istri Ledi yang Disebut Ikut Nikmati Penjualan Narkoba','https://nasional.kompas.com/read/2026/12/31/16550171/penampilan-santi-istri-ledi-yang-disebut-ikut-nikmati-penjualan-narkoba')])

topic('kripto','Bitcoin kembali di atas US$50.000; peta RUU kripto berubah setelah Demokrat kuasai Kongres AS','world','ekonomi','ekonomi',['ekonomi'],
 ['Bitcoin','Kongres AS'],
 'Bitcoin kembali menembus US$50.000 di akhir tahun, sementara analis menilai pergeseran kendali Kongres AS ke Partai Demokrat mengubah peluang RUU kripto dan bisa menekan harga pada 2027.',
 [a(KT,'Pergeseran Kongres AS Ubah Peta RUU Kripto, Simak Nasib Bitcoin di Tahun 2027',KTV+'pergeseran-kongres-as-ubah-peta-ruu-kripto-simak-nasib-bitcoin-di-tahun-2027'),
  a(KT,'Demokrat Kuasai Kongres AS, Bitcoin Diprediksi Hadapi Tekanan Jual di 2027',KTV+'demokrat-kuasai-kongres-as-bitcoin-diprediksi-hadapi-tekanan-jual-di-2027'),
  a(BL,'Bitcoin Reclaims $50,000 on Signs of Consensus on New Security',BLN+'bitcoin-reclaims-50-000-on-signs-of-consensus-on-new-security')])

topic('siber','Serangan siber meluas: ransomware Dukcapil disorot, bank global batasi layanan digital, Virginia umumkan darurat','world','teknologi','umum',['politik'],
 ['Dukcapil','Ransomware'],
 'Tempo menyoroti lubang keamanan digital nasional dan mendesak polisi mengusut serangan ransomware ke Dukcapil, sementara di luar negeri bank dan bisnis membatasi layanan digital dan negara bagian Virginia menetapkan status darurat setelah serangan siber ke lembaga pemerintah.',
 [a(T,'Kenapa Polisi Harus Mengusut Serangan Ransomware Dukcapil',TMP+'hukum/kenapa-polisi-harus-mengusut-serangan-ransomware-dukcapil-2312886'),
  a(T,'Bolong-bolong Keamanan Digital Nasional',TMP+'kolom/bolong-bolong-keamanan-digital-nasional-2312878'),
  a(T,'Serangan Siber Meluas, Bank dan Bisnis Global Batasi Layanan Digital',TMP+'internasional/dw/serangan-siber-meluas-bank-dan-bisnis-global-batasi-layanan-digital-12845'),
  a(T,'Serangan Siber di Prancis Kian Masif, Peran AI Menjadi Sorotan',TMP+'internasional/dw/serangan-siber-di-prancis-kian-masif-peran-ai-menjadi-sorotan-12842'),
  a(BL,'Virginia Declares Emergency After Cyberattacks Hit State Agencies',BLN+'virginia-is-fifth-state-to-declare-emergency-after-cyberattacks')])

topic('cilamaya','Ledakan dan kebakaran di kilang LPG Pertamina Cilamaya, Karawang','id','energi','energi',['energi'],
 ['Pertamina','Cilamaya'],
 'Ledakan memicu kebakaran di fasilitas kilang LPG Cilamaya, Karawang, dan Pertamina memberikan penjelasan mengenai insiden tersebut.',
 [a(L,'Ledakan Picu Kebakaran di Kilang Minyak Cilamaya Karawang',L6+'regional/read/8362868/ledakan-picu-kebakaran-di-kilang-minyak-cilamaya-karawang'),
  a(T,'Pertamina Jelaskan soal Kilang LPG Cilamaya yang Terbakar','https://tempo.co/ekonomi/pertamina-jelaskan-soal-kilang-lpg-cilamaya-yang-terbakar--2313002')])

topic('bi','Gubernur BI paparkan catatan dan tantangan menjaga ketahanan ekonomi sepanjang 2026','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank Indonesia','Gubernur BI'],
 'Gubernur Bank Indonesia menyampaikan catatan akhir tahun soal tantangan ekonomi 2026 dan upaya BI menjaga ketahanan ekonomi, termasuk intervensi untuk menahan pelemahan rupiah.',
 [a(T,'Gubernur BI Ungkap Tantangan Ekonomi Sepanjang Tahun',TMP+'ekonomi/gubernur-bi-ungkap-tantangan-ekonomi-sepanjang-tahun--2312980'),
  a(R,'Bos BI Sampaikan Catatan Upaya Jaga Ketahanan Ekonomi Indonesia di 2026','https://ekonomi.republika.co.id/berita/tqwc43423/bos-bi-sampaikan-catatan-upaya-jaga-ketahanan-ekonomi-indonesia-di-2026'),
  INTERVENSI])

topic('investasi','Prabowo perintahkan percepatan investasi Rp17.000 triliun; urgensi satgas percepatan investasi disorot','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Prabowo Subianto','BUMN','Satgas Percepatan Investasi'],
 'Presiden Prabowo memerintahkan percepatan investasi hingga Rp17.000 triliun dan meminta BUMN ikut bergerak, sementara Tempo menyoroti urgensi dan tantangan satuan tugas percepatan investasi.',
 [a(KD,'Prabowo Perintahkan Percepatan Investasi Rp17 000 Triliun, BUMN Diminta Bergerak',KAT+'video/news/6b35ea1b50a47/prabowo-perintahkan-percepatan-investasi-rp17-000-triliun-bumn-diminta-bergerak'),
  a(T,'Urgensi Satgas Percepatan Investasi',TMP+'ekonomi/urgensi-satgas-percepatan-investasi-2312867')])

topic('nikel','Ekspor olahan nikel melonjak tujuh kali lipat; Bahlil siapkan moratorium smelter produk setengah jadi','id','energi','ekonomi',['ekonomi','energi'],
 ['Nikel','Bahlil Lahadalia','Smelter'],
 'Ekspor produk olahan nikel tercatat melonjak tujuh kali lipat, sementara Menteri ESDM Bahlil menyiapkan moratorium smelter produk setengah jadi agar investasi diarahkan ke hilirisasi bernilai tambah lebih tinggi.',
 [a(L,'Ekspor Olahan Nikel Melonjak 7 Kali Lipat',L6+'bisnis/read/8362820/ekspor-olahan-nikel-melonjak-7-kali-lipat'),
  a(R,'Moratorium Smelter Setengah Jadi, Ini Strategi Bahlil Dorong Investasi Bernilai Tambah Tinggi','https://ekonomi.republika.co.id/berita/tqwlcb490/moratorium-smelter-setengah-jadi-ini-strategi-bahlil-dorong-investasi-bernilai-tambah-tinggi')])

topic('pasarmodal2027','Prospek pasar modal 2027: outflow asing diprediksi berlanjut, yield SBN bertahan tinggi, reformasi bursa ditunggu','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','SBN','BEI'],
 'Analis memperkirakan arus keluar dana asing dari pasar saham masih berlanjut pada semester I 2027 dan imbal hasil SBN bertahan tinggi, sementara pelaku pasar menanti hasil reformasi bursa untuk mendorong IHSG.',
 [a(KT,'Outflow Asing dari Pasar Saham Diprediksi Masih Berlanjut di Semester I 2027',KTV+'outflow-asing-dari-pasar-saham-diprediksi-masih-berlanjut-di-semester-i-2027'),
  a(KT,'Yield SBN Bertahan Tinggi di Akhir 2026, Intip Prospek Obligasi pada 2027',KTV+'yield-sbn-bertahan-tinggi-di-akhir-2026-intip-prospek-obligasi-pada-2027'),
  a(B,'Menanti Buah Reformasi Bursa, Ada Peluang IHSG Moncer di 2027?','https://premium.bisnis.com/read/20261231/656/2033119/menanti-buah-reformasi-bursa-ada-peluang-ihsg-moncer-di-2027')])

topic('denpasar','Tradisi Melepas Matahari 2026 di Denpasar: ribuan anak dan 300 seniman pentaskan simbol harapan 2027','id','hiburan','umum',[],
 ['Denpasar','Melepas Matahari'],
 'Pemkot Denpasar menggelar tradisi Melepas Matahari di akhir 2026 yang dimeriahkan ribuan anak dan 300 seniman dengan pertunjukan Gemah Ripah Loh Jinawi sebagai simbol harapan menyambut 2027.',
 [a(A,'Sebanyak 300 seniman meriahkan Melepas Matahari 2026 di Denpasar','https://antaranews.com/berita/5945555/sebanyak-300-seniman-meriahkan-melepas-matahari-2026-di-denpasar'),
  a(A,'Ribuan anak meriahkan Tradisi Melepas Matahari 2026 di Denpasar',ANT+'5944911/ribuan-anak-meriahkan-tradisi-melepas-matahari-2026-di-denpasar'),
  a(R,'300 Seniman Pentaskan Gemah Ripah Loh Jinawi di Denpasar, Simbol Harapan 2027','https://news.republika.co.id/berita/tqx6lh1730000/300-seniman-pentaskan-gemah-ripah-loh-jinawi-di-denpasar-simbol-harapan-2027')])

topic('semeru','Gunung Semeru kembali erupsi empat kali, kolom abu capai 1.100 meter; status Siaga','id','sosial','umum',[],
 ['Semeru','PVMBG'],
 'Gunung Semeru di Jawa Timur kembali meletus beberapa kali pada hari terakhir 2026 dengan kolom abu setinggi 1.100 meter di atas puncak; statusnya tetap Siaga.',
 [a(L,'Gunung Semeru Meletus Lagi, Kolom Abu Capai 1.100 Meter',L6+'regional/read/8362607/gunung-semeru-meletus-lagi-kolom-abu-capai-1100-meter'),
  a(TI,'Gunung Semeru Erupsi Hari Ini: 4 Kali Letusan, Status Siaga',TIR+'gunung-semeru-erupsi-hari-ini-31-desember-2026-status-siaga-ifft')])

topic('gempapapua','Gempa M5,4 guncang Mamberamo Tengah, Papua, tidak berpotensi tsunami','id','sosial','umum',[],
 ['BMKG','Papua'],
 'Gempa bermagnitudo 5,4 mengguncang Mamberamo Tengah, Papua, pada malam terakhir 2026; BMKG menyatakan gempa tidak berpotensi tsunami.',
 [a(L,'Gempa Magnitudo 5,4 Guncang Wilayah Papua',L6+'news/read/8362887/gempa-magnitudo-54-guncang-wilayah-papua'),
  a(CN,'Gempa M 5,4 Guncang Mamberamo Tengah Papua, Tak Berpotensi Tsunami',CNI+'nasional/20261231190650-20-1445026/gempa-m-54-guncang-mamberamo-tengah-papua-tak-berpotensi-tsunami')])

topic('chinapmi','Aktivitas pabrik China tutup 2026 dalam kontraksi, bulan ketiga berturut-turut','world','ekonomi','ekonomi',['ekonomi'],
 ['China'],
 'Data PMI menunjukkan aktivitas manufaktur China kembali berkontraksi pada Desember, penurunan bulan ketiga berturut-turut, karena permintaan melemah dan ledakan AI mendingin.',
 [a(BL,'China Factory Activity Ends 2026 in Contraction as AI Boom Cools',BLN+'china-s-factory-activity-ends-2026-with-third-monthly-decline'),
  a(NK,'China\u2019s factory slump persists in December as demand sags',NKA+'economy/china-s-factory-slump-persists-in-december-as-demand-sags')])

radar = [
 {"o":"Antara","t":"Pertamina siagakan 1.487 SPBU layani kebutuhan energi saat Tahun Baru","u":"https://www.antaranews.com/berita/5945395/pertamina-siagakan-1487-spbu-layani-kebutuhan-energi-saat-tahun-baru"},
 {"o":"Bisnis","t":"Menjelang Tahun Baru, Cek Daftar Harga BBM Pertamina, Shell, BP-AKR, dan Vivo 31 Desember 2026","u":"https://ekonomi.bisnis.com/read/20261231/44/2033212/menjelang-tahun-baru-cek-daftar-harga-bbm-pertamina-shell-bp-akr-dan-vivo-31-desember-2026"},
 {"o":"CNN Indonesia","t":"DEN Setujui RUEN 2026-2035, Siapkan Kajian Pengembangan Bioetanol E50","u":"https://www.cnnindonesia.com/ekonomi/20261231090420-90-1444711/den-setujui-ruen-2026-2035-siapkan-kajian-pengembangan-bioetanol-e50"},
 {"o":"Tempo","t":"Modus Penyelewengan BBM dan Gas Bersubsidi di Bali","u":"https://tempo.co/hukum/modus-penyelewengan-bbm-dan-gas-bersubsidi-di-bali-2312869"},
 {"o":"Katadata","t":"Bule Isi Bensin Melebihi Tangki, Pertamina Ungkap Faktanya","u":"https://otomotif.katadata.co.id/news/bule-isi-bensin-melebihi-tangki-pertamina-ungkap-faktanya-25899"},
 {"o":"Kontan","t":"Minyak Sawit Tembus MYR 4.800 per Ton, Sentimen Ekspor dan Mandat B50 Jadi Penopang","u":"https://investasi.kontan.co.id/news/minyak-sawit-tembus-myr-4800-per-ton-sentimen-ekspor-dan-mandat-b50-jadi-penopang"},
 {"o":"Bloomberg","t":"BP, ConocoPhillips Rejoin Western States Petroleum Association in US West","u":"https://www.bloomberg.com/news/articles/2026-12-31/bp-and-conocophillips-to-rejoin-oil-lobbying-group-in-us-west"},
 {"o":"Bloomberg","t":"Xcel Energy Signs $8 Billion Deal to Power Hyperscaler Data Center","u":"https://www.bloomberg.com/news/articles/2026-12-31/xcel-strikes-20-year-deal-to-power-data-center-for-hyperscaler"},
]

outlets = old['outlets']
DT = '("berita 31 Desember 2026" dan "Kamis (31/12/2026)")'
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
NAS = '; ditambah pencarian "nasional Kamis 31 Desember 2026"'
FW = 'Halaman tidak dapat dibuka (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs "news December 31 2026" dan "December 31, 2026"'
vias = {
 'antara':(FETCH+NAS+'; ID artikel di bawah 5944700 (sebelum 31 Des), video, situs biro daerah dan artikel kalender diabaikan',False,False),
 'detik':(FETCH+NAS+'; ID di bawah d-8820400 (sebelum 31 Des), kalender, daftar libur dan jadwal diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261231 dan jadwal tayangan diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel di bawah 8362600 diabaikan',False,False),
 'kumparan':(FETCH+'; hanya artikel ber-ID 28ry, 28rz dan 28s* (31 Des) yang dipakai',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261231 diabaikan',False,False),
 'katadata':(FETCH+'; hanya artikel ber-ID 6b35d ke atas (31 Des) dan KatadataOTO ber-ID 25887 ke atas yang dipakai; kalender dan peringatan cuaca otomatis databoks diabaikan',False,False),
 'republika':(FETCH+'; halaman kanal diabaikan; hanya artikel ber-ID tqw/tqx yang dipakai karena ID tqv bisa bertanggal 30 Des',False,False),
 'kompas':(SRCH+'; URL bertanggal sebelum 2026/12/31 diabaikan',False,False),
 'tempo':(SRCH+NAS+'; artikel ber-ID di bawah 2312850 diabaikan karena tanggal tidak pasti; info-tempo (advertorial) diabaikan',False,False),
 'tirto':(SRCH+'; hanya artikel berkode iff*/ifg* (31 Des) dipakai; jadwal salat/imsakiyah dan jadwal olahraga diabaikan',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai bila judul atau hasil pencarian per tanggal jelas merujuk 31 Des/akhir 2026',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261231 diabaikan',False,False),
 'aljazeera':(FW+'; hanya URL bertanggal 2026/12/31 yang dipakai',False,False),
 'bloomberg':(FW+'; hanya URL bertanggal 2026-12-31 yang dipakai',False,False),
 'nikkei':('Pencarian khusus situs "news December 31 2026" dan "December 31, 2026"; URL tanpa tanggal, dipakai hanya bila peristiwanya jelas terjadi 31 Des',False,False),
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
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia','Tahun Baru 2027')]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={x['u'] for t in T_ for x in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.476","unit":"/US$","change":"menguat","dir":"up","note":"Penutupan spot Kamis 31 Des, hari terakhir perdagangan 2026, menurut Kontan (\"Rupiah Ditutup Menguat ke Rp 18.476 Per Dolar AS Hari Ini (31/12), Asia Terkoreksi\") dan CNN Indonesia (\"Rupiah Gagah ke Rp18.476 per Dolar AS Menutup 2026\"); Liputan6 mencatat intervensi BI mengangkat rupiah ke 18.470, CNBC Indonesia menyebut level Rp18.400-an. Besaran penguatan harian tidak tercantum di judul","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18476-per-dolar-as-hari-ini-3112-asia-terkoreksi"},
 {"label":"IHSG","value":"5.151,49","unit":"","change":"+0,60%","dir":"up","note":"Penutupan Rabu 30 Des, hari terakhir perdagangan BEI 2026; bursa libur pada 31 Des dan 1 Jan (CNBC Indonesia: \"IHSG Ditutup Menguat 0,60% ke 5.151,49 di Hari Terakhir Bursa 2026\"; Kontan: \"IHSG Ditutup di 5.151 di Akhir 2026\")","src":"https://www.cnbcindonesia.com/market/20261230154929-17-798508/ihsg-ditutup-menguat-060-ke-515149-di-hari-terakhir-bursa-2026"},
 {"label":"Brent","value":"naik ≈6%","unit":"harian","change":"naik","dir":"up","note":"Kontan memberitakan Brent \"melesat 6%\" pada perdagangan penutup 2026 (31 Des); Al Jazeera dan CNBC (AS) mengaitkan lonjakan dengan laporan bahwa Trump menimbang serangan baru ke Iran. Sehari sebelumnya (30 Des) harga minyak ditutup anjlok sekitar 3% karena persediaan AS naik (Kontan). Level penutupan per barel tidak tercantum di judul dan halaman berita tidak dapat dibuka pada run ini, sehingga angka absolut tidak ditampilkan","src":"https://internasional.kontan.co.id/news/tutup-tahun-2026-harga-minyak-brent-melesat-6"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan Bisnis dan CNBC Indonesia; tidak ada RDG dalam jendela ini. RDG berikutnya pada Januari 2027 sesuai jadwal RDG 2027 yang diumumkan BI (Kontan: \"Jadwal Lengkap Rapat Dewan Gubernur BI 2027\"; Antara; CNBC Indonesia). Tidak ditemukan berita perubahan BI-Rate sesudah 16 Des; Kontan memuat proyeksi analis BI-Rate naik dua kali pada kuartal I 2027 menjadi 6,75%","src":"https://ekonomi.bisnis.com/read/20261216/9/2030066/breaking-bi-naikkan-bi-rate-jadi-625-di-desember-2026"},
]
# judul dibaca: 16 pencarian "berita 31 Desember 2026"/"news December 31 2026" + 16 pencarian "Kamis (31/12/2026)"/"December 31, 2026"
# + 3 pencarian "nasional Kamis 31 Desember 2026" + 5 pencarian data pasar/BI-Rate (3 pencarian Reuters/AP/BBC ditolak); masing-masing 10 judul
headlinesRead = 40*10
dropped = ['Program hapus sanksi pajak hari terakhir (Rp7 triliun), PSA, Menkeu panggil eselon I, rapat PTKP — hanya CNBC Indonesia',
           'Ancaman serangan baru AS/Israel ke Iran dan lonjakan harga minyak — dari pencarian per tanggal hanya Bloomberg (judul serupa di media lain muncul lewat pencarian data pasar sehingga tidak dihitung)',
           'KBRI Kuba siaga 1, RI setop kirim pasukan UNIFIL, cungkup Candi Sukuh dibongkar — hanya CNN Indonesia',
           'Korupsi PKH Wonosobo, Rieke ajukan perlindungan keluarga Steven ke LPSK, ring road GBK dibuka usai konser BTS, tabrakan beruntun Puncak — hanya Kompas',
           'Kertajati diserahkan ke Kemhan 9 Januari, KemenHAM evaluasi 200 regulasi, CKG 132,4 juta penduduk, KPR MBR dan BTN — hanya Antara',
           'Pembunuhan perempuan dalam koper di Batam, bentrok Waihaong Ambon, 84 tahun Taufiq Kiemas — hanya Kumparan',
           'Kebakaran karaoke dan hotel di Bandungan — hanya Liputan6',
           'Pusri tutup produksi 1,88 juta ton urea — hanya Bisnis',
           'Papan digital sekolah, pasal kerugian negara, paham ekstrem anak, Kardinal Suharyo — hanya Tempo',
           'WIKA restrukturisasi utang, Gucci buang produk, manufaktur 2027 — hanya Kontan',
           'Bulog sidak Pasar Antasari dan transparansi beras — hanya Katadata',
           'IKI Desember turun ke 52,13, Israel masuk dewan UNICEF — hanya Tirto',
           'Dzikir Nasional dan imbauan Menag, Jepang siaga badai salju, krisis gelombang panas laut — hanya Republika',
           'Longsor salju Kashmir 65 tewas, Pakistan 23 tentara tewas, protes Hezbollah di Beirut, laporan Epstein, perang Sudan — hanya Al Jazeera',
           'MERS di China, Starcloud, Zeldin jadi dubes PBB sementara, larangan transfer ke Somalia, Taiwan, populasi AS menurun — hanya Bloomberg',
           'Tarif tembaga 15%, SMFG–Yes Bank, BYD, Pentagon soal China, perundingan Rusia–Ukraina Januari — hanya Nikkei Asia',
           'Jadwal libur bursa dan kalender 2027 — artikel lama/kalender, diabaikan']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik; judul dari pencarian data pasar tidak dihitung sebagai topik.')
new=dict(old)
new.update({
 "updated":"2027-01-01T06:00:00+07:00",
 "updatedLabel":"Jumat, 1 Januari 2027 · 06.00 WIB",
 "window":"Jendela berita: 31 Des 2026 00.00 – 1 Jan 2027 05.30 WIB",
 "cutoff":{"start":"2026-12-31T00:00:00+07:00","end":"2027-01-01T05:30:00+07:00","researched":"1 Januari 2027, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
