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
REP='https://news.republika.co.id/berita/'

topic('arusbalik','Puncak arus balik libur Natal 27 Desember: contraflow Tol Japek hingga KM 72 dan Jagorawi, one way di Puncak, kecelakaan selama Nataru turun','id','sosial','umum',['ekonomi'],
 ['Korlantas Polri','Polri','Jasa Marga','Nataru'],
 'Minggu 27 Desember menjadi puncak arus balik libur Natal. Korlantas memberlakukan contraflow di Tol Jakarta–Cikampek yang kemudian diperpanjang hingga KM 72 serta di Jagorawi, sementara jalur Puncak diatur satu arah ke Jakarta setelah dilalui sekitar 90 ribu kendaraan sehari. Puluhan ribu penumpang kereta tiba di Jakarta, dan Polri mencatat angka kecelakaan selama libur Natal menurun.',
 [a(A,'Arus balik Natal, Korlantas berlakukan rekayasa lalin di Puncak-Japek',ANT+'5939009/arus-balik-natal-korlantas-berlakukan-rekayasa-lalin-di-puncak-japek'),
  a(A,'Korlantas berlakukan "contraflow" KM 66 hingga KM 47 Tol Japek',ANT+'5938856/korlantas-berlakukan-contraflow-km-66-hingga-km-47-tol-japek'),
  a(A,'Polres Cianjur lakukan rekayasa arus antisipasi macet di Puncak',ANT+'5938901/polres-cianjur-lakukan-rekayasa-arus-antisipasi-macet-di-puncak'),
  a(A,'Petugas terapkan "contraflow" atasi kepadatan pada Minggu sore di Tol Jakarta-Cikampek','https://megapolitan.antaranews.com/berita/571751/petugas-terapkan-contraflow-atasi-kepadatan-pada-minggu-sore-di-tol-jakarta-cikampek'),
  a(A,'Korlantas Polri sebut kecelakaan menurun 12,77 persen selama Nataru','https://megapolitan.antaranews.com/berita/571721/korlantas-polri-sebut-kecelakaan-menurun-1277-persen-selama-nataru'),
  a(D,'Lalin Puncak Bogor Ramai Lancar, Jalur Masih Dibuka Dua Arah','https://news.detik.com/berita/d-8815353/lalin-puncak-bogor-ramai-lancar-jalur-masih-dibuka-dua-arah'),
  a(B,'1,4 Juta Kendaraan Tinggalkan Jakarta hingga Hari Natal 2026, Naik 16,7%','https://ekonomi.bisnis.com/read/20261227/98/2032246/14-juta-kendaraan-tinggalkan-jakarta-hingga-hari-natal-2026-naik-167'),
  a(L,'Puncak Arus Balik Libur Natal 2026 Diprediksi Hari Ini',L6+'news/read/8360681/puncak-arus-balik-libur-natal-2026-diprediksi-hari-ini'),
  a(L,'Kecelakaan Menurun saat Libur Natal, 36 Orang Meninggal',L6+'news/read/8360710/kecelakaan-menurun-saat-libur-natal-36-orang-meninggal'),
  a(L,'Arus Balik Natal, Contraflow Berlaku di Tol Cikampek dan Jagorawi',L6+'news/read/8360729/arus-balik-natal-contraflow-berlaku-di-tol-cikampek-dan-jagorawi'),
  a(L,'Contraflow Tol Jakarta-Cikampek Diperpanjang hingga KM 72',L6+'news/read/8360791/contraflow-tol-jakarta-cikampek-diperpanjang-hingga-km-72'),
  a(L,'Puncak Bogor Diserbu 90.300 Kendaraan dalam Sehari',L6+'regional/read/8360802/puncak-bogor-diserbu-90300-kendaraan-dalam-sehari'),
  a(CN,'Arus Balik Natal, 48 Ribu Penumpang KA Tiba di Jakarta',CNI+'nasional/20261227144807-20-1443337/arus-balik-natal-48-ribu-penumpang-ka-tiba-di-jakarta'),
  a(CN,'Korlantas Polri Prediksi Arus Balik Natal 2026 Terjadi Minggu Siang',CNI+'nasional/20261227143422-20-1443335/korlantas-polri-prediksi-arus-balik-natal-2026-terjadi-minggu-siang'),
  a(CN,'Puncak Bogor Macet Sore Ini, One Way Arah Jakarta Diberlakukan',CNI+'nasional/20261227155439-20-1443355/puncak-bogor-macet-sore-ini-one-way-arah-jakarta-diberlakukan'),
  a(KU,'Puncak Arus Balik Natal Diprediksi Hari Ini, Polisi Siapkan Contraflow-Antisipasi Cuaca Ekstrem',KUM+'abid-raihan-1721625947114507039/puncak-arus-balik-natal-diprediksi-hari-ini-polisi-siapkan-contraflow-antisipasi-cuaca-ekstrem-28qUwFealip'),
  a(KU,'Usai Puncak Arus Balik Natal Hari Ini, Kakorlantas Sebut Lalin Senin Besok Sudah Normal',KUM+'abid-raihan-1721625947114507039/usai-puncak-arus-balik-natal-hari-ini-kakorlantas-sebut-lalin-senin-besok-sudah-normal-28qbGM541lO'),
  a(KU,'Puncak Arus Balik Natal, Korlantas Berlakukan Contraflow di Tol Japek dan Jagorawi Arah Jakarta',KUM+'tri-vosa/puncak-arus-balik-natal-korlantas-berlakukan-contraflow-di-tol-japek-dan-jagorawi-arah-jakarta-28qWkkoGXSH'),
  a(TI,'Jasa Marga Prediksi Dua Puncak Arus Balik Nataru 2026/2027','https://tirto.id/jasa-marga-prediksi-dua-puncak-arus-balik-nataru-20262027-ie8M'),
  a(R,'Penampakan Gelombang Arus Balik Libur Natal di Stasiun Whoosh Padalarang','https://rejabar.republika.co.id/berita/tqpi4y282/penampakan-gelombang-arus-balik-libur-natal-di-stasiun-whoosh-padalarang')])

topic('bts','Konser BTS "Arirang" hari kedua di GBK: MRT dan KRL ramai ARMY, lalu lintas padat; polisi ungkap penipuan tiket dengan 118 korban dan kerugian Rp1,52 miliar','id','hiburan','umum',[],
 ['BTS','GBK','Polda Metro Jaya','Polri'],
 'Hari kedua konser BTS di Gelora Bung Karno membuat ARMY memadati MRT dan KRL yang menambah perjalanan, sementara jalan di sekitar GBK macet saat penonton pulang bersamaan. Polda Metro Jaya menerima 14 laporan penipuan tiket; korban dilaporkan mencapai 118 orang dengan kerugian Rp1,52 miliar, dan salah satu pelaku jasa titip diduga memakai uang korban untuk uang muka rumah dan jalan-jalan ke luar negeri.',
 [a(K,'Penonton Konser BTS Keluar Bersamaan, Jalan Sekitar GBK Macet dan Ojol Sulit Bergerak','https://megapolitan.kompas.com/read/2026/12/27/22591351/penonton-konser-bts-keluar-bersamaan-jalan-sekitar-gbk-macet-dan-ojol'),
  a(B,'Polda Metro Jaya Terima 14 Laporan Penipuan Tiket Konser BTS','https://kabar24.bisnis.com/read/20261227/16/2032274/polda-metro-jaya-terima-14-laporan-penipuan-tiket-konser-bts'),
  a(L,'Konser BTS, Perjalanan KRL dan LRT Ditambah',L6+'news/read/8360778/konser-bts-perjalanan-krl-dan-lrt-ditambah'),
  a(CN,'Penipu Tiket BTS Gunakan Uang untuk Jalan-jalan ke Luar Negeri',CNI+'nasional/20261227171502-12-1443375/penipu-tiket-bts-gunakan-uang-untuk-jalan-jalan-ke-luar-negeri'),
  a(CN,'Korban Penipuan Tiket BTS Capai 118 Orang, Total Kerugian Rp1,52 M',CNI+'nasional/20261227153102-12-1443350/korban-penipuan-tiket-bts-capai-118-orang-total-kerugian-rp152-m'),
  a(CN,'Luna Maya Pakai Kaus Nirvana di Hari Kedua Konser BTS',CNI+'hiburan/20261227183648-234-1443398/luna-maya-pakai-kaus-nirvana-di-hari-kedua-konser-bts'),
  a(CN,'Polisi Terima 14 Laporan Kasus Dugaan Penipuan Tiket Konser BTS',CNI+'nasional/20261227125135-12-1443323/polisi-terima-14-laporan-kasus-dugaan-penipuan-tiket-konser-bts'),
  a(CN,'Raup Rp858 Juta, Penipu Tiket BTS Pakai Buat DP dan Renovasi Rumah',CNI+'nasional/20261227174526-12-1443385/raup-rp858-juta-penipu-tiket-bts-pakai-buat-dp-dan-renovasi-rumah'),
  a(KU,'Ramainya Para ARMY Naik MRT Menuju Konser BTS di GBK',KUM+'kumparannews/ramainya-para-army-naik-mrt-menuju-konser-bts-di-gbk-28qYzWJwZgT'),
  a(KU,'Di Balik Panggung \u2018ARIRANG\u2019, Komdigi Perkuat Sekitar 70 Frekuensi Konser BTS di GBK',KUM+'kumparannews/di-balik-panggung-arirang-komdigi-perkuat-sekitar-70-frekuensi-konser-bts-di-gbk-28qTSDX22qU'),
  a(KU,'Hari Kedua Konser BTS World Tour ARIRANG, Lalu Lintas Sekitar GBK Padat',KUM+'kumparannews/hari-kedua-konser-bts-world-tour-arirang-lalu-lintas-sekitar-gbk-padat-28qWGla27gG'),
  a(KU,'Polisi Ungkap Modus Jastip Tiket BTS, NF Diduga Tipu 79 ARMY hingga Rp858 Juta',KUM+'caroline-pramantie/polisi-ungkap-modus-jastip-tiket-bts-nf-diduga-tipu-79-army-hingga-rp858-juta-28qX0kUEvwZ')])

topic('kmp','KMP Tribuana I kandas di perairan Bakauheni–Pulau Kelapa, ratusan penumpang dievakuasi Basarnas; ASDP pastikan penyeberangan lancar','id','sosial','umum',[],
 ['ASDP','Basarnas','Nataru'],
 'Kapal feri KMP Tribuana I yang membawa sekitar 666 penumpang kandas di perairan dekat Bakauheni pada masa arus balik. Basarnas dan petugas mengevakuasi seluruh penumpang (CNBC Indonesia menyebut 718 orang), sementara ASDP menyatakan layanan penyeberangan tetap berjalan lancar.',
 [a(K,'Cerita Penumpang saat KMP Tribuana 1 Kandas: Dengar Benturan, Panik hingga Pakai Pelampung','https://regional.kompas.com/read/2026/12/27/151308078/cerita-penumpang-saat-kmp-tribuana-1-kandas-dengar-benturan-panik-hingga'),
  a(A,'KMP Tribuana I kandas di Pulau Kelapa, sebanyak 666 penumpang berhasil diselamatkan','https://bali.antaranews.com/foto/422609/kmp-tribuana-i-kandas-di-pulau-kelapa-sebanyak-666-penumpang-berhasil-diselamatkan'),
  a(C,'718 Orang Berhasil Dievakuasi dari Insiden KMP Tribuana 1',CNB+'news/20261227114048-4-797487/718-orang-berhasil-dievakuasi-dari-insiden-kmp-tribuana-1'),
  a(C,'KMP Tribuana I Kandas, ASDP Pastikan Penyeberangan Tetap Lancar',CNB+'news/20261227103901-4-797482/kmp-tribuana-i-kandas-asdp-pastikan-penyeberangan-tetap-lancar'),
  a(L,'Kronologi KMP Tribuana 1 Bawa 666 Penumpang Kandas di Perairan Bakauheni',L6+'news/read/8360560/kronologi-kmp-tribuana-1-bawa-666-penumpang-kandas-di-perairan-bakauheni'),
  a(R,'Basarnas Evakuasi Penumpang KMP Tribuana I yang Terdampar','https://visual.republika.co.id/berita/tqpkth375/basarnas-evakuasi-penumpang-kmp-tribuana-i-yang-terdampar')])

topic('cpns','Pendaftaran CPNS 2026 ditutup 27 Desember; pelamar tembus 3,75 juta, ratusan ribu belum submit','id','politik','umum',['politik'],
 ['CPNS'],
 'Pendaftaran CPNS 2026 yang sempat diperpanjang resmi ditutup pada Minggu 27 Desember. Media melaporkan jumlah pelamar menembus 3,75 juta orang, sementara sekitar 391 ribu pelamar belum menyelesaikan pendaftaran menjelang batas akhir.',
 [a(D,'Pendaftaran CPNS Ditutup Hari Ini, Simak Tahapan Selanjutnya!','https://finance.detik.com/cpns/d-8815370/pendaftaran-cpns-ditutup-hari-ini-simak-tahapan-selanjutnya'),
  a(C,'Perhatian! Pendaftaran CPNS 2026 Ditutup Hari Ini, 27 Desember',CNB+'news/20261227073239-4-797458/perhatian-pendaftaran-cpns-2026-ditutup-hari-ini-27-desember'),
  a(L,'Pendaftaran CPNS 2026 Ditutup Hari Ini, Segera Submit',L6+'bisnis/read/8360568/pendaftaran-cpns-2026-ditutup-hari-ini-segera-submit'),
  a(L,'Pendaftaran CPNS 2026 Ditutup Hari Ini, 391 Ribu Pelamar Belum Submit',L6+'bisnis/read/8360692/pendaftaran-cpns-2026-ditutup-hari-ini-391-ribu-pelamar-belum-submit'),
  a(CN,'Segera Daftar! Pendaftaran CPNS 2026 Terakhir Hari Ini',CNI+'ekonomi/20261227093634-532-1443261/segera-daftar-pendaftaran-cpns-2026-terakhir-hari-ini'),
  a(KU,'Populer: Pelamar CPNS Tembus 3,75 Juta; China Atur Kapasitas Panel Surya',KUM+'tim-kumparan/populer-pelamar-cpns-tembus-3-75-juta-china-atur-kapasitas-panel-surya-28qY70UMMTn')])

topic('narkobasumsel','Polri bongkar jaringan narkoba lintas provinsi bandar Ledi di Sumsel; Kapolri turun tangan dan janji sita aset','id','hukum','umum',[],
 ['Polri','Kapolri','Ledi'],
 'Polri membongkar jaringan narkoba lintas provinsi yang dikendalikan Ledi di Air Itam, Sumatera Selatan, yang disebut menjadikan narkoba bisnis keluarga dengan melibatkan istri dan anak. Kapolri turun langsung dan berjanji memiskinkan bandar dengan menyita aset bernilai miliaran rupiah.',
 [a(A,'Polri bongkar jaringan narkoba lintas provinsi di Sumatera Selatan',ANT+'5938769/polri-bongkar-jaringan-narkoba-lintas-provinsi-di-sumatera-selatan'),
  a(D,'Ledi Jadikan Narkoba Bisnis Keluarga, Istri hingga Anak Kebagian Peran','https://news.detik.com/berita/d-8815703/ledi-jadikan-narkoba-bisnis-keluarga-istri-hingga-anak-kebagian-peran'),
  a(D,'Ledi Bandar Narkoba Air Itam Sumsel Dulunya Pilot Remix \'Sikok Bagi Duo\'','https://news.detik.com/berita/d-8815618/ledi-bandar-narkoba-air-itam-sumsel-dulunya-pilot-remix-sikok-bagi-duo'),
  a(L,'Jaringan Narkoba di Sumsel Dibongkar, Kapolri Turun Tangan',L6+'news/read/8360737/jaringan-narkoba-di-sumsel-dibongkar-kapolri-turun-tangan'),
  a(KU,'Kapolri Janji Miskinkan Bandar Narkoba Ledi di Sumsel, Bidik Aset Miliaran Rupiah',KUM+'fadjar-hadi/kapolri-janji-miskinkan-bandar-narkoba-ledi-di-sumsel-bidik-aset-miliaran-rupiah-28qfy9eyyWW')])

topic('superleague','Super League: Persib ditahan PSIM di GBLA, Persija kehilangan poin lewat penalti menit akhir di Sleman, Dewa United geser Persija','id','olahraga','umum',[],
 ['Super League','Persib','Persija'],
 'Laga penutup 2026 Super League diwarnai hasil imbang Persib melawan PSIM di GBLA yang membuat Persib tertinggal tujuh poin dari puncak. Media juga mengulas Persija yang kehilangan poin akibat penalti menit akhir di markas PSS serta kemenangan 5-0 Dewa United yang menggeser Persija dari puncak klasemen.',
 [a(D,'Link Live Streaming Persib Vs PSIM Hari Ini, Kick-off Pukul 19.00 WIB','https://detik.com/jabar/sepakbola/d-8815767/link-live-streaming-persib-vs-psim-hari-ini-kick-off-pukul-19-00-wib'),
  a(D,'Link Streaming Persib Bandung Vs PSIM Jogja di Super League Nanti Malam, Cek!','https://detik.com/jogja/sepakbola/d-8815452/link-streaming-persib-bandung-vs-psim-jogja-di-super-league-nanti-malam-cek'),
  a(K,'Jadwal Persib Vs PSIM, Risto Vidakovic Akui Kedalaman Skuad Maung','https://bola.kompas.com/read/2026/12/27/07164888/jadwal-persib-vs-psim-risto-vidakovic-akui-kedalaman-skuad-maung'),
  a(K,'Link Live Streaming Persib Vs PSIM di Super League 2026-2027','https://bola.kompas.com/read/2026/12/27/17300008/link-live-streaming-persib-vs-psim-di-super-league-2026-2027'),
  a(B,'Drama Penalti Menit Akhir, Persija Kehilangan Poin di Markas PSS Sleman','https://bola.bisnis.com/read/20261227/398/2032260/drama-penalti-menit-akhir-persija-kehilangan-poin-di-markas-pss-sleman'),
  a(B,'Dewa United Bantai Java United 5-0, Geser Persija dari Puncak Klasemen','https://bola.bisnis.com/read/20261227/398/2032256/dewa-united-bantai-java-united-5-0-geser-persija-dari-puncak-klasemen'),
  a(CN,'Hasil Super League: Kolektivitas Melemah, Persib Ditahan PSIM',CNI+'olahraga/20261227202034-142-1443431/hasil-super-league-kolektivitas-melemah-persib-ditahan-psim'),
  a(TI,'Persib Tutup 2026 Selisih 7 Poin dari Puncak Klasemen Liga Super','https://tirto.id/persib-tutup-2026-selisih-7-poin-dari-puncak-klasemen-liga-super-ie9G'),
  a(R,'Persib Jamu PSIM di GBLA Malam Ini, Igor Tolic Ingin Kembalikan Senyum Bobotoh',REP+'tqpa17487/persib-jamu-psim-di-gbla-malam-ini-igor-tolic-ingin-kembalikan-senyum-bobotoh'),
  a(A,'Bhayangkara FC bekuk Persik 2-0','https://megapolitan.antaranews.com/berita/571736/bhayangkara-fc-bekuk-persik-2-0')])

topic('ligainggris','Liga Inggris: Man City tekuk Newcastle 2-1 dan pangkas jarak dari Arsenal, Liverpool ditahan Hull 1-1, Joao Pedro hattrick saat Chelsea gilas Coventry','world','olahraga','umum',[],
 ['Liga Inggris','Man City'],
 'Hasil Liga Primer Inggris menjadi sorotan: gol Haaland membantu Manchester City menang 2-1 di Newcastle dan memangkas jarak dengan Arsenal, Liverpool ditahan Hull City 1-1 lewat gol kontroversial, Tottenham menang 1-0 atas Bournemouth, dan Joao Pedro mencetak hattrick saat Chelsea mengalahkan Coventry 3-1.',
 [a(K,'Klasemen Liga Inggris Terbaru Usai Hasil Newcastle United Vs Man City 1-2','https://bola.kompas.com/read/2026/12/27/05383158/klasemen-liga-inggris-terbaru-usai-hasil-newcastle-united-vs-man-city-1-2'),
  a(K,'Jadwal Liga Inggris Malam Ini: Chelsea, MU, dan Arsenal Beraksi','https://bola.kompas.com/read/2026/12/27/13292048/jadwal-liga-inggris-malam-ini-chelsea-mu-dan-arsenal-beraksi'),
  a(B,'Tekuk Newcastle 2-1, Man City Pangkas Jarak dengan Arsenal','https://bola.bisnis.com/read/20261227/393/2032271/tekuk-newcastle-2-1-man-city-pangkas-jarak-dengan-arsenal'),
  a(B,'Hull City Cetak Gol Kontroversial, Liverpool Berbagi Poin 1-1','https://bola.bisnis.com/read/20261227/393/2032269/hull-city-cetak-gol-kontroversial-liverpool-berbagi-poin-1-1'),
  a(B,'Gol Tunggal Maddison Putus Tren Negatif Tottenham, Bournemouth Takluk 1-0','https://bola.bisnis.com/read/20261227/393/2032266/gol-tunggal-maddison-putus-tren-negatif-tottenham-bournemouth-takluk-1-0'),
  a(CN,'Klasemen Liga Inggris: Man City dan Brighton Tekan Arsenal',CNI+'olahraga/20261227052814-142-1443234/klasemen-liga-inggris-man-city-dan-brighton-tekan-arsenal'),
  a(CN,'Hasil Liga Inggris: Haaland Cetak Gol, Man City Kalahkan Newcastle',CNI+'olahraga/20261227044837-142-1443233/hasil-liga-inggris-haaland-cetak-gol-man-city-kalahkan-newcastle'),
  a(A,'Joao Pedro borong tiga gol, Chelsea gilas Coventry City 3-1',ANT+'5939105/joao-pedro-borong-tiga-gol-chelsea-gilas-coventry-city-3-1'),
  a(R,'Joao Pedro Cetak Hattrick, Chelsea Tundukkan Coventry 3-1',REP+'tqpt4f348/joao-pedro-cetak-hattrick-chelsea-tundukkan-coventry-31')])

topic('transjakarta','Tarif Transjakarta 2027: Pemprov DKI pastikan tarif integrasi tak membengkak, DTKJ usul LRT tetap flat, daftar penerima layanan gratis diperbarui','id','politik','politik',['politik','ekonomi'],
 ['Transjakarta','Pemprov DKI'],
 'Rencana penyesuaian tarif Transjakarta memicu pembahasan: Pemprov DKI menegaskan tarif integrasi angkutan umum tidak akan membuat ongkos warga membengkak, Dewan Transportasi Kota Jakarta mengusulkan tarif LRT Jakarta tetap Rp5.000, dan daftar golongan penerima layanan gratis 2027 diperbarui.',
 [a(D,'Pemprov DKI Pastikan Tarif Integrasi Transum Demi Ongkos Warga Tak Membengkak','https://news.detik.com/berita/d-8815369/pemprov-dki-pastikan-tarif-integrasi-transum-demi-ongkos-warga-tak-membengkak'),
  a(R,'Tarif Transjakarta Naik, DTKJ Usul Tarif LRT Jakarta Tetap Flat Rp 5.000',REP+'tqp2e7487/tarif-transjakarta-naik-dtkj-usul-tarif-lrt-jakarta-tetap-flat-rp-5000'),
  a(L,'Daftar Terbaru Golongan Penerima Layanan Gratis Transjakarta 2027','https://liputan6.com/news/read/8360711/daftar-terbaru-golongan-penerima-layanan-gratis-transjakarta-2027')])

topic('papua','Gedung lama DPR Papua terbakar, ruang monitoring CCTV hangus; arsip dipastikan aman','id','sosial','umum',['politik'],
 ['DPR Papua','Papua'],
 'Kebakaran melanda gedung lama DPR Papua dan menghanguskan ruang monitoring CCTV. Pihak terkait menyatakan data dan arsip lembaga dalam keadaan aman, sementara kronologi kejadian masih dihimpun.',
 [a(L,'Kronologi Kantor DPRP Papua Terbakar',L6+'regional/read/8360811/kronologi-kantor-dprp-papua-terbakar'),
  a(K,'Ruang Kontrol CCTV Terdampak Kebakaran Gedung Lama DPR Papua, Data dan Arsip Dipastikan Aman','https://regional.kompas.com/read/2026/12/27/205001878/ruang-kontrol-cctv-terdampak-kebakaran-gedung-lama-dpr-papua-data-dan-arsip'),
  a(KU,'Gedung DPR Papua Terbakar, Ruang Monitoring CCTV Hangus',KUM+'kumparannews/gedung-dpr-papua-terbakar-ruang-monitoring-cctv-hangus-28qQw9UUnTn')])

topic('lebanon','Lebanon tegang usai komandan Hizbullah tewas: pendukung Hizbullah duduki akses bandara, Bandara Beirut hentikan penerbangan 6 jam','world','geopolitik','politik',['politik'],
 ['Hizbullah','Lebanon','Israel'],
 'Tewasnya seorang komandan militer Hizbullah akibat serangan Israel membawa Lebanon ke babak ketidakpastian baru. Aksi duduk pendukung Hizbullah membuat Bandara Beirut menangguhkan operasi sekitar enam jam sebelum aksi itu dihentikan.',
 [a(A,'Bandara Beirut tangguhkan operasi selama 6 jam akibat aksi unjuk rasa',ANT+'5938967/bandara-beirut-tangguhkan-operasi-selama-6-jam-akibat-aksi-unjuk-rasa'),
  a(AJ,'Hezbollah suspends longest sit-in after Beirut airport halts flights','https://www.aljazeera.com/news/2026/12/27/beirut-airport-to-suspend-flights-as-hezbollah-stages-longest-sit-in-yet'),
  a(AJ,'Hezbollah commander\u2019s killing thrusts Lebanon into new round of uncertainty','https://www.aljazeera.com/features/2026/12/27/hezbollah-commanders-killing-thrusts-lebanon-into-new-round-of-uncertainty'),
  a(AJ,'Photos: Chaos lingers at Beirut airport despite road reopening efforts','https://www.aljazeera.com/gallery/2026/12/27/photos-chaos-lingers-at-beirut-airport-despite-road-reopening-efforts')])

topic('kediri','Siswa SD 9 tahun di Kediri meninggal diduga dirundung, polisi selidiki','id','hukum','umum',[],
 ['Polres Kediri'],
 'Polisi di Kediri menyelidiki kematian seorang siswa sekolah dasar berusia 9 tahun yang diduga menjadi korban perundungan.',
 [a(A,'Polisi Kediri selidiki dugaan perundungan siswa SD hingga meninggal','https://jatim.antaranews.com/berita/1134686/polisi-kediri-selidiki-dugaan-perundungan-siswa-sd-hingga-meninggal'),
  a(K,'Polisi Selidiki Kematian Bocah 9 Tahun Usai Diduga Dibully di Kediri','https://surabaya.kompas.com/read/2026/12/27/214840978/polisi-selidiki-kematian-bocah-9-tahun-usai-diduga-dibully-di-kediri')])

topic('gempatalaud','Gempa M5,4 guncang Kepulauan Talaud, terasa hingga Miangas','id','sosial','umum',[],
 ['BMKG'],
 'Gempa bermagnitudo 5,4 mengguncang wilayah Kepulauan Talaud, Sulawesi Utara, dengan guncangan terasa di Pulau Karatung dan Miangas.',
 [a(C,'Gempa M5,4 Hantam Kepulauan Talaud, Guncangan Terasa di Miangas',CNB+'news/20261227103220-4-797481/gempa-m54-hantam-kepulauan-talaud-guncangan-terasa-di-miangas'),
  a(L,'Gempa Magnitudo 5,4 Guncang Pulau Karatung Sulut',L6+'news/read/8360588/gempa-magnitudo-54-guncang-pulau-karatung-sulut')])

topic('banknataru','Sejumlah bank batasi sementara limit transaksi selama libur Nataru','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank','Nataru'],
 'Beberapa bank membatasi sementara limit transaksi selama libur Natal dan Tahun Baru, dengan alasan pemeliharaan sistem dan keamanan nasabah.',
 [a(C,'Bank-Bank Batasi Transaksi di Libur Nataru, Ternyata Ini Alasannya','https://cnbcindonesia.com/market/20261227070402-17-797456/bank-bank-batasi-transaksi-di-libur-nataru-ternyata-ini-alasannya'),
  a(TI,'Sejumlah Bank Batasi Sementara Limit Transaksi selama Nataru','https://tirto.id/sejumlah-bank-batasi-sementara-limit-transaksi-selama-nataru-ie8t')])

topic('emas','Harga emas Antam 27 Desember stabil','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam'],
 'Harga emas batangan Antam pada Minggu 27 Desember dilaporkan stabil dibanding hari sebelumnya.',
 [a(A,'Harga Emas Antam hari ini 27 Desember 2026 stabil','https://kepri.antaranews.com/berita/278453/harga-emas-antam-hari-ini-27-desember-2026-stabil'),
  a(KT,'Tabel Harga Emas Antam (27 Desember 2026), Cek Semua Ukuran','https://pusatdata.kontan.co.id/news/tabel-harga-emas-antam-27-desember-2026-cek-semua-ukuran')])

topic('cfd','CFD Jakarta terakhir di 2026 ramai saat libur Natal','id','sosial','umum',[],
 ['Pemprov DKI','CFD'],
 'Hari Bebas Kendaraan Bermotor (CFD) terakhir tahun 2026 di Jakarta digelar pada Minggu 27 Desember dan diramaikan warga yang sedang libur Natal.',
 [a(K,'CFD Jakarta Terakhir di Tahun 2026, Ini Lokasi dan Jamnya','https://otomotif.kompas.com/read/2026/12/27/053000615/cfd-jakarta-terakhir-di-tahun-2026-ini-lokasi-dan-jamnya'),
  a(T,'Suasana CFD saat Libur Natal 2026','https://www.tempo.co/foto/arsip/suasana-cfd-saat-libur-natal-2026-2312171')])

radar = [
 {"o":"CNBC Indonesia","t":"Pertamina Pastikan Stok BBM di Jawa Aman saat Libur Nataru","u":"https://www.cnbcindonesia.com/news/20261227150204-4-797496/pertamina-pastikan-stok-bbm-di-jawa-aman-saat-libur-nataru"},
 {"o":"Antara","t":"IRGC: Dua kapal tanker minyak tabrak ranjau di Selat Hormuz","u":"https://www.antaranews.com/berita/5939024/irgc-dua-kapal-tanker-minyak-tabrak-ranjau-di-selat-hormuz"},
 {"o":"Bisnis Indonesia","t":"Saham Batu Bara Pilihan saat Produksi Batu Bara Dipangkas","u":"https://market.bisnis.com/read/20261227/7/2032214/saham-batu-bara-pilihan-saat-produksi-batu-bara-dipangkas"},
 {"o":"Republika","t":"Ribuan Petugas di Sumbar Disiapkan untuk Jaga Pasokan Listrik","u":"https://daerah.republika.co.id/berita/tqp8nf430/ribuan-petugas-di-sumbar-disiapkan-untuk-jaga-pasokan-listrik"},
 {"o":"Kontan","t":"PLN Proyeksi Beban Puncak Listrik Capai 41.000 MW pada Malam Tahun Baru 2027","u":"https://industri.kontan.co.id/news/pln-proyeksi-beban-puncak-listrik-capai-41000-mw-pada-malam-tahun-baru-2027"},
 {"o":"Kontan","t":"TBS Energi (TOBA) Kantongi Kontrak Listrik PLTA Wado US$ 564 Juta, Berlaku 30 Tahun","u":"https://investasi.kontan.co.id/news/tbs-energi-toba-kantongi-kontrak-listrik-plta-wado-us-564-juta-berlaku-30-tahun"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 27 Desember 2026" dan "Minggu (27/12/2026)")'
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 27 Desember 2026" dan "Minggu (27/12/2026)")'
NAS = '; ditambah pencarian "nasional Minggu 27 Desember 2026"'
vias = {
 'antara':(FETCH+NAS+'; ID artikel sebelum 5938500 (26 Des) dan artikel kalender diabaikan',False,False),
 'detik':(FETCH+NAS+' (hanya menghasilkan artikel kalender lama dan diabaikan); artikel kalender, prakiraan cuaca serta ID sebelum d-8815000 diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261227 diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel sebelum 8360550 (26 Des) diabaikan',False,False),
 'kumparan':(FETCH+'; hanya artikel ber-ID 28qQ ke atas (27 Des) yang dipakai; artikel kalender dan jadwal diabaikan',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261227 diabaikan (termasuk artikel 26 Des pukul 22.00-an)',False,False),
 'katadata':(FETCH+'; artikel kalender dan peringatan cuaca otomatis databoks diabaikan; hanya satu artikel berita bertanggal 27 Des yang ditemukan dan tidak masuk topik',False,False),
 'republika':(FETCH+'; hanya artikel ber-ID tqp (27 Des) yang dipakai',False,False),
 'kompas':(SRCH+'; URL bertanggal sebelum 2026/12/27 dan artikel kalender diabaikan',False,False),
 'tempo':(SRCH+NAS+'; sebagian besar hasil berupa kaleidoskop 2026 dan arsip lama yang diabaikan; hanya artikel ber-ID 2312100 ke atas yang dipakai',False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat; artikel dengan kode ie8/ie9 yang isinya jelas merujuk 27 Des dipakai, sisanya diabaikan',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai di topik hanya bila judul jelas merujuk 27 Des, selebihnya hanya untuk radar',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261227 diabaikan',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti pencarian khusus situs "news December 27 2026" (URL bertanggal 2026/12/27)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs "news December 27 2026"; hanya URL bertanggal 2026-12-27 yang dipakai',False,False),
 'nikkei':('Satu pencarian khusus situs "news December 27 2026"; judul tanpa tanggal di URL sehingga tidak ada yang dipakai',False,False),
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
NOTRADE = 'Tidak ada perdagangan baru pada 25 Des (libur Natal), 26 Des (Sabtu) dan 27 Des (Minggu), sehingga angka ini tetap angka penutupan terakhir. '
metrics=[
 {"label":"Rupiah spot","value":"Rp18.430","unit":"/US$","change":"menguat","dir":"up","note":NOTRADE+"Penutupan Kamis 24 Des menurut judul berita Kontan (\"Rupiah Ditutup Menguat ke Rp 18.430 per Dolar AS\"); persentase perubahan tidak tercantum di judul dan isi halaman tidak dapat dibuka pada run ini","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18430-per-dolar-as-kamis-2412-ini-gerak-valas-asia"},
 {"label":"IHSG","value":"5.189,2","unit":"","change":"+0,05%","dir":"up","note":"Penutupan Rabu 23 Des (CNBC Indonesia), hari bursa terakhir sebelum libur Natal; BEI libur 24–25 Des dan 26–27 Des jatuh pada akhir pekan, sehingga belum ada penutupan baru hingga Senin 28 Des","src":"https://www.cnbcindonesia.com/market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892"},
 {"label":"Brent","value":"US$90,34","unit":"/barel","change":"turun","dir":"down","note":NOTRADE+"Angka dari judul berita Kontan \"Harga Minyak Dunia Kembali Turun Kamis (24/12), Brent ke US$ 90,34 per Barel\"; pencarian di Kontan, CNBC Indonesia, Bisnis dan Antara tidak menemukan angka penutupan yang lebih baru","src":"https://internasional.kontan.co.id/news/harga-minyak-dunia-kembali-turun-kamis-2412-brent-ke-us-9034-per-barel"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia; tidak ada RDG dalam jendela ini (akhir pekan libur Natal). RDG berikutnya mengikuti jadwal RDG 2027 yang diumumkan BI (CNBC Indonesia, 24 Des); tidak ditemukan berita perubahan BI-Rate sesudah 16 Des","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian "berita 27 Desember 2026" + 13 pencarian "Minggu (27/12/2026)" (3 pencarian Reuters/AP/BBC ditolak)
# + 3 pencarian "nasional Minggu 27 Desember 2026" + 2 pencarian data pasar/BI-Rate; masing-masing 10 judul
headlinesRead = 34*10
dropped = ['Rapat malam Minggu Prabowo bersama Mentan Amran dan program bansos Gus Ipul — hanya Kompas',
           'Gempa M5,6 di Flores — hanya CNBC Indonesia',
           'Ancaman militer AS terhadap Kuba — hanya Republika (artikel 26 Des tidak dihitung)',
           'Remisi Natal bagi koruptor dikritik ICW — hanya Republika',
           'Banjir Pekanbaru, ribuan pelajar Korsel tolak pemakzulan ketua MA, Muhammadiyah, dan korban El Nino di Ekuador — hanya Antara',
           'Kasus kematian Steven di rumah Enji (pembelian Glock 26) — hanya CNN Indonesia hari ini',
           'Layanan X error dan kecelakaan beruntun di Tol MBZ — hanya Liputan6',
           'Harga pangan Jakarta naik, pungutan ekspor sawit, Toyota–Nissan dan batas pencairan BSU — hanya Bisnis',
           'Stimulus ekonomi 2027 (BSU, rekening gratis) — Antara bertanggal jelas, versi Kontan tanpa tanggal',
           'Perang di perbatasan dua negara Muslim Asia — hanya CNBC Indonesia',
           'Desak-desakan sebelum konser di Kamerun, helikopter jatuh di Nepal, serangan udara di Yaman, ancaman Trump soal remitansi Somalia — hanya Al Jazeera',
           'Janji Eisenkot menindak demonstran di Israel — hanya Bloomberg']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.')
new=dict(old)
new.update({
 "updated":"2026-12-28T06:00:00+07:00",
 "updatedLabel":"Senin, 28 Desember 2026 · 06.00 WIB",
 "window":"Jendela berita: 27 Des 2026 00.00 – 28 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-27T00:00:00+07:00","end":"2026-12-28T05:30:00+07:00","researched":"28 Desember 2026, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
