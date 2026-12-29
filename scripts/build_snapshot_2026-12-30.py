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
AJN='https://www.aljazeera.com/news/'
BLN='https://www.bloomberg.com/news/articles/'
NKA='https://asia.nikkei.com/'

DTK='https://www.detik.com/'
KOM='https://megapolitan.kompas.com/read/2026/12/29/'
TMP='https://www.tempo.co/'
BIS='https://market.bisnis.com/read/20261229/7/'
KTI='https://internasional.kontan.co.id/news/'
KTV='https://investasi.kontan.co.id/news/'
REP='https://news.republika.co.id/berita/'
KAT='https://katadata.co.id/berita/'

# Artikel yang dipakai di lebih dari satu topik (judul jelas membahas keduanya)
WALLST = a(KT,'Wall Street Bergerak Loyo, Sentimen AI dan Konflik AS-Kuba Jadi Beban',KTV+'wall-street-bergerak-loyo-sentimen-ai-dan-konflik-as-kuba-jadi-beban')
BURSA_KT = a(KT,'Bursa Saham Global Menguat Selasa (29/12), Investor Mulai Abaikan Ketegangan AS-Kuba',KTI+'bursa-saham-global-menguat-selasa-2912-investor-mulai-abaikan-ketegangan-as-kuba')
ASIA_AJ = a(AJ,'Asia\u2019s stock markets climb, shrugging off US strikes on Cuba','https://www.aljazeera.com/economy/2026/12/29/asias-stock-markets-climb-shrugging-off-us-strikes-on-cuba')
BL_VID = a(BL,'Watch Stocks Waver, Treasuries Rise as Investors Weigh US Attack on Cuba','https://www.bloomberg.com/news/videos/2026-12-29/bloomberg-surveillance-12-29-2026-video')
RUPIAH_KUBA = a(L,'Rupiah Merosot ke 18.478 Imbas Serangan Militer AS ke Kuba',L6+'bisnis/read/8361484/rupiah-merosot-ke-18478-imbas-serangan-militer-as-ke-kuba')
VID_IHSG_RP = a(C,'Video: IHSG Anjlok Lebih 1% & Rupiah Masih di Rp 18.400-an per USD',CNB+'market/20261229112637-19-798028/video-ihsg-anjlok-lebih-1-rupiah-masih-di-rp-18400-an-per-usd')
BTS_CUACA = a(K,'Konser Terakhir BTS di GBK, Bagaimana Cuaca Jakarta Hari Ini?',KOM+'07383851/konser-terakhir-bts-di-gbk-bagaimana-cuaca-jakarta-hari-ini')
PRABOWO_KAPAL_KT = a(KT,'Prabowo Bakal Bagikan 20.000 Kapal Ikan untuk Nelayan dalam Dua Tahun','https://nasional.kontan.co.id/news/prabowo-bakal-bagikan-20000-kapal-ikan-untuk-nelayan-dalam-dua-tahun')

topic('kuba','Hari kedua serangan AS ke Kuba: DK PBB gelar rapat darurat, Havana kecam serangan \u201cilegal\u201d, kecaman meluas dari China, Brasil\u2013Kanada\u2013Meksiko hingga Indonesia','world','geopolitik','politik',['politik','ekonomi'],
 ['Amerika Serikat','Donald Trump','Kuba','PBB','China'],
 'Sehari setelah serangan udara AS ke Kuba, Dewan Keamanan PBB menggelar rapat darurat dan Havana menyebut serangan itu ilegal, sementara Trump menuding Kuba mengembangkan persenjataan canggih tetapi membuka peluang dialog. China, Brasil, Kanada, Meksiko, Prancis, dan Rusia mengecam; di Indonesia, Kemlu menyampaikan sikap dan memastikan nasib WNI, Megawati mengecam, dan aksi solidaritas digelar di depan Kedubes AS. Pasar saham global mulai mengabaikan ketegangan, meski rupiah ikut tertekan.',
 [a(CN,'DK PBB Akan Gelar Rapat Darurat Hari Ini Usai AS Bombardir Kuba',CNI+'internasional/20261229141723-134-1444050/dk-pbb-akan-gelar-rapat-darurat-hari-ini-usai-as-bombardir-kuba'),
  a(C,'AS Serang Kuba, Kemlu Buka Suara Sikap RI-Nasib WNI',CNB+'news/20261229190539-4-798219/as-serang-kuba-kemlu-buka-suara-sikap-ri-nasib-wni'),
  a(B,'Trump Tuding Kuba Kembangkan Persenjataan Canggih: Ancaman Langsung ke AS','https://kabar24.bisnis.com/read/20261229/19/2032626/trump-tuding-kuba-kembangkan-persenjataan-canggih-ancaman-langsung-ke-as'),
  a(T,'Megawati Kecam Serangan AS ke Kuba, Serukan Semangat Dasasila Bandung',TMP+'internasional/megawati-kecam-serangan-as-ke-kuba-serukan-semangat-dasasila-bandung-2312634'),
  a(T,'Aksi Solidaritas untuk Kuba di Depan Kedubes AS di Jakarta',TMP+'foto/arsip/aksi-solidaritas-untuk-kuba-di-depan-kedubes-as-di-jakarta-2312623'),
  a(T,'Respons Kedubes Kuba terhadap Serangan AS di Havana',TMP+'internasional/respons-kedubes-kuba-terhadap-serangan-as-di-havana-2312635'),
  a(T,'Trump Buka Peluang Dialog, Kuba Tegaskan Tak Akan Menyerah','https://tempo.co/internasional/dw/trump-buka-peluang-dialog-kuba-tegaskan-tak-akan-menyerah-12821'),
  WALLST, BURSA_KT, ASIA_AJ, BL_VID, RUPIAH_KUBA,
  a(AJ,'US strikes Cuba live: Havana condemns \u2018illegal\u2019 US attack at UNSC meeting',AJN+'liveblog/2026/12/29/us-strikes-cuba-live-havana-slams-imperial-aggression-vows-to-prevail'),
  a(AJ,'China\u2019s Wang slams US attack on Cuba but hails \u2018historic\u2019 year in US ties',AJN+'2026/12/29/chinas-wang-slams-us-attack-on-cuba-but-hails-historic-year-in-us-ties'),
  a(AJ,'Brazil, Canada and Mexico issue joint condemnation of US attack on Cuba',AJN+'2026/12/29/brazil-canada-and-mexico-issue-joint-condemnation-of-us-attack-on-cuba'),
  a(AJ,'Why has Trump accused Cuba of funding Black Lives Matter?',AJN+'2026/12/29/why-has-trump-accused-cuba-of-funding-black-lives-matter'),
  a(AJ,'What ties does Cuba have to Russia and China, and could they act?',AJN+'2026/12/29/what-ties-does-cuba-have-to-russia-and-china-and-could-they-act'),
  a(AJ,'The Cuba attack: A desperate attempt to distract','https://www.aljazeera.com/opinions/2026/12/29/the-cuba-attack-a-desperate-attempt-to-distract'),
  a(BL,'Trump\u2019s Cuba Strikes Are a Poor Substitute for a Strategy','https://www.bloomberg.com/opinion/articles/2026-12-29/trump-s-cuba-strikes-are-a-poor-substitute-for-a-strategy'),
  a(BL,'China\u2019s Economic Support to Cuba Faces Test After US Strikes',BLN+'2026-12-29/china-s-economic-support-to-cuba-faces-test-after-us-strikes'),
  a(BL,'Cuba-Linked Commodity Stocks Surge After US Strike Boosts Investor Hopes',BLN+'2026-12-29/cuba-linked-penny-stocks-of-commodity-firms-soar-after-us-strike'),
  a(BL,'Aluminum Falls in Metals Selloff as US Strikes on Cuba Weigh',BLN+'2026-12-29/aluminum-falls-in-metals-selloff-as-us-strikes-on-cuba-weigh'),
  a(BL,'Watch US Airstrikes on Cuba: The Geopolitical Implications','https://www.bloomberg.com/news/videos/2026-12-29/the-geopolitical-implications-of-us-airstrikes-on-cuba-video'),
  a(NK,'US attack on Cuba draws criticism from France to Russia',NKA+'politics/international-relations/us-attack-on-cuba-draws-criticism-from-france-to-russia')])

topic('tual','Prabowo kunjungi Tual, Maluku: resmikan Sekolah Rakyat, tinjau Kampung Nelayan Merah Putih, targetkan 3.000 kampung nelayan dan 20.000 kapal ikan','id','politik','politik',['politik','ekonomi'],
 ['Prabowo Subianto','Kampung Nelayan Merah Putih','Sekolah Rakyat'],
 'Melanjutkan kunjungan kerja ke Indonesia timur, Presiden Prabowo meresmikan Sekolah Rakyat Kampus Tual dan meninjau Kampung Nelayan Merah Putih. Ia menargetkan 3.000 kampung nelayan beroperasi pada akhir 2027 (saat ini sekitar 100) dan pembagian 20.000 kapal ikan untuk nelayan, sambil menyebut nelayan sebagai pahlawan yang tak dikenal.',
 [a(C,'Prabowo Targetkan Bangun 3.000 Kampung Nelayan Merah Putih di 2027',CNB+'news/20261229105352-4-798009/prabowo-targetkan-bangun-3000-kampung-nelayan-merah-putih-di-2027'),
  a(C,'Prabowo Resmikan Sekolah Rakyat Tual, Titip Siswa Belajar dengan Baik',CNB+'news/20261229125124-4-798054/prabowo-resmikan-sekolah-rakyat-tual-titip-siswa-belajar-dengan-baik'),
  PRABOWO_KAPAL_KT,
  a(B,'Prabowo Targetkan 20.000 Kapal Ikan hingga 2029, Bidik 3.000 Kampung Nelayan','https://kabar24.bisnis.com/read/20261229/15/2032728/prabowo-targetkan-20000-kapal-ikan-hingga-2029-bidik-3000-kampung-nelayan'),
  a(L,'Prabowo Sampaikan Terima Kasih ke Nelayan: Kalian Pahlawan Tak Dikenal',L6+'news/read/8361720/prabowo-sampaikan-terima-kasih-ke-nelayan-kalian-pahlawan-tak-dikenal'),
  a(K,'Prabowo Icipi Teripang Kampung Nelayan Merah Putih di Tual Maluku','https://nasional.kompas.com/read/2026/12/29/10564281/prabowo-icipi-teripang-kampung-nelayan-merah-putih-di-tual-maluku'),
  a(A,'Presiden Prabowo ajak siswa Sekolah Rakyat Tual nyanyi lagu daerah',ANT+'5941352/presiden-prabowo-ajak-siswa-sekolah-rakyat-tual-nyanyi-lagu-daerah'),
  a(CN,'Momen Prabowo Resmikan Sekolah Rakyat Kampus Tual di Maluku',CNI+'nasional/20261229120538-24-1443985/momen-prabowo-resmikan-sekolah-rakyat-kampus-tual-di-maluku'),
  a(CN,'Prabowo Resmikan Sekolah Rakyat di Tual Maluku',CNI+'nasional/20261229121219-20-1443987/prabowo-resmikan-sekolah-rakyat-di-tual-maluku'),
  a(KU,'Prabowo Lanjut Kunker ke Maluku, Tinjau Kampung Nelayan di Tual',KUM+'kumparannews/prabowo-lanjut-kunker-ke-maluku-tinjau-kampung-nelayan-di-tual-28rBsb7cXlO'),
  a(KU,'Prabowo Resmikan Sekolah Rakyat Kampus Tual: Belajar yang Baik agar Tercapai Cita-Cita',KUM+'salmah-muslimah1549257714444564944/prabowo-resmikan-sekolah-rakyat-kampus-tual-belajar-yang-baik-agar-tercapai-cita-cita-28rF6987Wic'),
  a(KU,'Prabowo Targetkan 3 Ribu Kampung Nelayan Beroperasi pada Akhir 2027, Saat Ini Baru 100',KUM+'salmah-muslimah1549257714444564944/prabowo-targetkan-3-ribu-kampung-nelayan-beroperasi-pada-akhir-2027-saat-ini-baru-100-28rDkHqA9yx')])

topic('ihsg','IHSG anjlok 1,03% ke 5.120,6 sehari jelang tutup tahun; saham tambang berguguran, asing lepas saham tambang','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI'],
 'IHSG sempat dibuka menguat tetapi berbalik melemah dan ditutup turun 1,03% ke 5.120,6 pada 29 Desember, sehari sebelum perdagangan terakhir 2026. Saham tambang seperti AMMN, MDKA, dan INDY terjungkal di tengah kabar aturan baru sektor tambang, sementara investor asing banyak melepas saham tambang dan bursa kawasan Asia justru menguat.',
 [a(C,'IHSG Dibuka Melemah 0,12% ke Level 5.167,49',CNB+'market/20261229085313-17-797953/ihsg-dibuka-melemah-012-ke-level-516749'),
  a(C,'Asing Banyak Lepas Saham Tambang saat IHSG Loyo di Sesi I',CNB+'market/20261229131957-17-798086/asing-banyak-lepas-saham-tambang-saat-ihsg-loyo-di-sesi-i'),
  a(C,'IHSG Merosot 1% Lebih, Imbas Aturan Baru Tambang?',CNB+'market/20261229142042-17-798119/ihsg-merosot-1-lebih-imbas-aturan-baru-tambang'),
  a(C,'IHSG Ditutup Melemah 1,03% ke Level 5.120,6',CNB+'market/20261229155006-17-798158/ihsg-ditutup-melemah-103-ke-level-51206'),
  VID_IHSG_RP,
  a(B,'IHSG Dibuka Menguat ke 5.175, Saham TLKM, BBRI hingga EMTK Tancap Gas',BIS+'2032680/ihsg-dibuka-menguat-ke-5175-saham-tlkm-bbri-hingga-emtk-tancap-gas'),
  a(B,'IHSG Ditutup Turun 1,03% ke 5.120, Saham AMMN, MDKA hingga INDY Terjungkal',BIS+'2032806/ihsg-ditutup-turun-103-ke-5120-saham-ammn-mdka-hingga-indy-terjungkal'),
  a(KD,'IHSG Turun 1,03% di Tengah Penguatan Bursa Kawasan Asia (Selasa, 29 Desember 2026)','https://databoks.katadata.co.id/pasar/multiple/6b3382ad1013d/ihsg-turun-103-di-tengah-penguatan-bursa-kawasan-asia-selasa-29-desember-2026'),
  a(L,'IHSG Hari Ini Anjlok 1% ke 5.113, Mayoritas Sektor Saham Tertekan',L6+'bisnis/read/8361458/ihsg-hari-ini-anjlok-1-ke-5113-mayoritas-sektor-saham-tertekan'),
  a(L,'IHSG Hari Ini Tersungkur 1% ke 5.120, Saham UNVR Melonjak 2,89 %',L6+'bisnis/read/8361810/ihsg-hari-ini-tersungkur-1-ke-5120-saham-unvr-melonjak-289'),
  a(TI,'IHSG Dibuka di Zona Merah 5.167 pada Hari Ini','https://tirto.id/ihsg-dibuka-di-zona-merah-5167-pada-hari-ini-ifbx'),
  a(R,'Sehari Jelang Penutupan Perdagangan 2026, IHSG Anjlok','https://ekonomi.republika.co.id/berita/tqsydd490/sehari-jelang-penutupan-perdagangan-2026-ihsg-anjlok'),
  a(D,'Saham Tambang Berguguran Hari Ini','https://finance.detik.com/bursa-dan-valas/d-8818638/saham-tambang-berguguran-hari-ini')])

topic('rupiah','Rupiah kembali melemah ke sekitar Rp18.455\u2013Rp18.464 per dolar AS; Detik catat dolar sempat tembus Rp18.487, rekor tertinggi','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','The Fed'],
 'Rupiah kembali melemah tipis pada 29 Desember dan ditutup di sekitar Rp18.455\u2013Rp18.464 per dolar AS, menjadi mata uang Asia dengan pelemahan terdalam hari itu. Sepanjang perdagangan dolar sempat menyentuh Rp18.487; pelaku pasar menanti risalah The Fed, dan serangan AS ke Kuba ikut menekan.',
 [a(C,'Nilai Tukar Rupiah Ditutup di Level Rp18.455 per Dolar AS',CNB+'market/20261229150538-17-798136/nilai-tukar-rupiah-ditutup-di-level-rp18455-per-dolar-as'),
  a(C,'Nilai Tukar Rupiah Dibuka Melemah ke Rp18.455 per Dolar AS Pagi Ini',CNB+'market/20261229085605-17-797951/nilai-tukar-rupiah-dibuka-melemah-ke-rp18455-per-dolar-as-pagi-ini'),
  a(C,'Won Jadi Jawara Asia Hari Ini, Rupiah Paling Melemah',CNB+'research/20261229092522-128-797962/won-jadi-jawara-asia-hari-ini-rupiah-paling-melemah'),
  VID_IHSG_RP,
  a(KT,'Rupiah Melemah ke Rp 18.464 per Dolar AS, Investor Menanti Risalah The Fed',KTV+'rupiah-melemah-ke-rp-18464-per-dolar-as-investor-menanti-risalah-the-fed'),
  a(KT,'Jelang Tutup 2026, Rupiah Cetak Rekor Terlemah terhadap Dolar AS',KTV+'jelang-tutup-2026-rupiah-cetak-rekor-terlemah-terhadap-dolar-as'),
  a(CN,'Rupiah Melemah ke Rp18.464 per Dolar AS Selasa Sore',CNI+'ekonomi/20261229163228-78-1444131/rupiah-melemah-ke-rp18464-per-dolar-as-selasa-sore'),
  a(CN,'Rupiah Melemah ke Rp18.481 per dolar AS Pagi Ini',CNI+'ekonomi/20261229092750-78-1443922/rupiah-melemah-ke-rp18481-per-dolar-as-pagi-ini'),
  a(L,'Rupiah Melemah Lagi, Pasar Menanti Sinyal The Fed',L6+'bisnis/read/8361845/rupiah-melemah-lagi-pasar-menanti-sinyal-the-fed'),
  RUPIAH_KUBA,
  a(TI,'Kurs Rupiah Hari Ini: Fluktuatif, Dolar AS Masih Menekan','https://tirto.id/kurs-rupiah-hari-ini-29-desember-2026-fluktuatif-melemah-dolar-as-menekan-ifbo'),
  a(D,'Dolar AS Tembus Rp 18.487, Tertinggi Sepanjang Sejarah!','https://finance.detik.com/bursa-dan-valas/d-8818055/dolar-as-tembus-rp-18-487-tertinggi-sepanjang-sejarah')])

topic('bts','Hari ketiga dan terakhir konser BTS \u201cArirang\u201d di GBK: ganjil genap ditiadakan, rekayasa lalu lintas, ARMY siapkan kejutan ulang tahun V','id','hiburan','umum',['ekonomi'],
 ['BTS','GBK','Pemprov DKI'],
 'Konser BTS di GBK memasuki malam ketiga sekaligus terakhir. Pemprov DKI meniadakan ganjil genap dan Dishub menyiapkan rekayasa lalu lintas situasional, sementara penggemar memadati area GBK di tengah panas terik dan ARMY menyiapkan kejutan untuk ulang tahun V.',
 [a(D,'Panas Terik Tak Surutkan Penggemar BTS Foto-foto di ARMY Bomb Raksasa',DTK+'pop/foto/d-8818510/panas-terik-tak-surutkan-penggemar-bts-foto-foto-di-army-bomb-raksasa'),
  a(K,'Ditinggal Pasangan Nonton BTS di GBK, Para Pria Main di "Daycare Bapak-bapak"',KOM+'21250711/ditinggal-pasangan-nonton-bts-di-gbk-para-pria-main-di-daycare-bapak'),
  a(K,'Ada Konser BTS, Ganjil Genap Jakarta Ditiadakan Hari Ini','https://otomotif.kompas.com/read/2026/12/29/061200215/ada-konser-bts-ganjil-genap-jakarta-ditiadakan-hari-ini'),
  a(K,'Alasan Kenapa Ganjil Genap Jakarta Tidak Berlaku Hari Ini','https://otomotif.kompas.com/read/2026/12/29/064200915/alasan-kenapa-ganjil-genap-jakarta-tidak-berlaku-hari-ini'),
  BTS_CUACA,
  a(C,'Jelang Ultah V BTS, ARMY Siapkan Kejutan Spesial di GBK',CNB+'lifestyle/20261229160220-33-798157/jelang-ultah-v-bts-army-siapkan-kejutan-spesial-di-gbk'),
  a(CN,'Konser Terakhir BTS, Dishub DKI Siapkan Rekayasa Lalin Situasional',CNI+'nasional/20261229081429-20-1443905/konser-terakhir-bts-dishub-dki-siapkan-rekayasa-lalin-situasional'),
  a(KU,'Foto: Hari Ketiga Konser BTS, Ganjil Genap di Jakarta Ditiadakan',KUM+'kumparannews/foto-hari-ketiga-konser-bts-ganjil-genap-di-jakarta-ditiadakan-28rGtAM0bro')])

topic('kejagung','Kejaksaan Agung paparkan kinerja 2026: 1.634 kasus korupsi, aset negara Rp5,92 triliun dipulihkan','id','hukum','umum',['politik'],
 ['Kejaksaan Agung'],
 'Kejaksaan Agung memaparkan capaian 2026: menangani 1.634 kasus korupsi, memulihkan aset negara Rp5,92 triliun dan menyelamatkan keuangan negara Rp6,91 triliun, serta melantik 1.004 jaksa baru. Kasus dengan kerugian negara terbesar antara lain terkait pengelolaan tambang dan BGN.',
 [a(A,'Kejaksaan pulihkan aset negara Rp5,92 triliun sepanjang 2026',ANT+'5941349/kejaksaan-pulihkan-aset-negara-rp592-triliun-sepanjang-2026'),
  a(A,'Kejaksaan lantik 1.004 jaksa baru selama 2026',ANT+'5941379/kejaksaan-lantik-1004-jaksa-baru-selama-2026'),
  a(C,'Kejagung Paparkan Kinerja 2026, Selamatkan Keuangan Negara Rp6,91 T',CNB+'news/20261229140058-4-798108/kejagung-paparkan-kinerja-2026-selamatkan-keuangan-negara-rp691-t'),
  a(KD,'Kejagung Catat Kasus dengan Kerugian Negara Terbesar: Kelola Tambang hingga BGN',KAT+'nasional/6b33649f6204c/kejagung-catat-kasus-dengan-kerugian-negara-terbesar-kelola-tambang-hingga-bgn'),
  a(TI,'Kejagung Tangani 1.634 Kasus Korupsi Selama 2026','https://tirto.id/kejagung-tangani-1634-kasus-korupsi-selama-2026-ifcb')])

topic('pangan','Harga beras dan gula naik, beras premium langka di ritel modern; panen raya mundur, kenaikan diperkirakan berlanjut awal 2027','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Beras','Bapanas','Menko Pangan'],
 'Harga beras dan gula kembali naik menjelang Tahun Baru, dan beras premium kemasan 5 kg serta gula langka di minimarket. Menko Pangan mengakui harga beras naik sementara telur dan ayam kelebihan pasokan; panen raya yang mundur membuat harga beras diperkirakan masih naik pada awal 2027.',
 [a(KT,'Panen Raya Mundur, Harga Beras Berpotensi Terus Naik pada Awal 2027','https://nasional.kontan.co.id/news/panen-raya-mundur-harga-beras-berpotensi-terus-naik-pada-awal-2027'),
  a(B,'Harga Pangan Hari Ini 29 Desember 2026: Beras dan Gula Naik, Cabai Bervariasi','https://ekonomi.bisnis.com/read/20261229/12/2032685/harga-pangan-hari-ini-29-desember-2026-beras-dan-gula-naik-cabai-bervariasi'),
  a(B,'Beras Premium 5 Kg Langka di Alfamart\u2013Indomaret Cs, Ini Biang Keroknya','https://ekonomi.bisnis.com/read/20261229/12/2032870/beras-premium-5-kg-langka-di-alfamart-indomaret-cs-ini-biang-keroknya'),
  a(B,'Menko Pangan: Harga Beras Naik, Telur dan Ayam Kelebihan Pasokan Desember 2026','https://ekonomi.bisnis.com/read/20261229/12/2032720/menko-pangan-harga-beras-naik-telur-dan-ayam-kelebihan-pasokan-desember-2026'),
  a(KD,'Gula dan Beras Langka di Ritel Modern, Diprediksi Berlanjut hingga Tahun Depan',KAT+'industri/6b33b0ff23dd4/gula-dan-beras-langka-di-ritel-modern-diprediksi-berlanjut-hingga-tahun-depan'),
  a(L,'Harga Pangan 29 Desember 2026: Cabai Rawit Merah Rp 117.500 per kg',L6+'bisnis/read/8361489/harga-pangan-29-desember-2026-cabai-rawit-merah-rp-117500-per-kg')])

topic('perumahan','Program perumahan 2027: subsidi rumah kelas menengah, tugas khusus SMF, KUR Perumahan, dan sorotan atas target jutaan rumah','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Kementerian PKP','Maruarar Sirait','SMF'],
 'Pemerintah menyiapkan subsidi perumahan untuk kelas menengah berpenghasilan hingga sekitar Rp20 juta, menugaskan SMF membiayai perumahan, dan mengalokasikan KUR Perumahan Rp2 triliun untuk Jakarta pada 2027. Menteri PKP Maruarar menyebut 800 ribu rumah di Jakarta tak layak huni, sementara realisme target penyediaan rumah rakyat dipertanyakan.',
 [a(A,'PKP alokasikan KUR Perumahan Jakarta sebesar Rp2 triliun pada 2027',ANT+'5941901/pkp-alokasikan-kur-perumahan-jakarta-sebesar-rp2-triliun-pada-2027'),
  a(T,'Pemerintah Siapkan Subsidi Perumahan untuk Kelas Menengah',TMP+'ekonomi/pemerintah-siapkan-subsidi-perumahan-untuk-kelas-menengah-2312494'),
  a(T,'Pemerintah Beri SMF Tugas Khusus Pembiayaan Perumahan',TMP+'ekonomi/pemerintah-beri-smf-tugas-khusus-pembiayaan-perumahan-2312545'),
  a(T,'Kredit Rumah Kelas Menengah untuk Penghasilan Rp 20 Juta',TMP+'ekonomi/kredit-rumah-kelas-menengah-untuk-penghasilan-rp-20-juta--2312555'),
  a(T,'Realistiskah Target Penyediaan 4 Juta Rumah Rakyat','https://tempo.co/ekonomi/realistiskah-target-penyediaan-4-juta-rumah-rakyat-2312440'),
  a(L,'Maruarar: 800 Ribu Rumah di Jakarta Tak Layak Huni',L6+'news/read/8361926/maruarar-800-ribu-rumah-di-jakarta-tak-layak-huni')])

topic('bursaglobal','Bursa global dan Asia menguat, investor mulai mengabaikan ketegangan AS\u2013Kuba; Wall Street sempat loyo karena sentimen AI','world','ekonomi','ekonomi',['ekonomi'],
 ['Wall Street','Bursa Asia'],
 'Setelah Wall Street bergerak loyo akibat sentimen AI dan konflik AS\u2013Kuba, bursa saham Asia dan global menguat pada 29 Desember karena investor mulai mengabaikan ketegangan tersebut, sementara obligasi pemerintah AS naik.',
 [WALLST, BURSA_KT, ASIA_AJ, BL_VID,
  a(BL,'Stock Market Today: Dow, S&P Live Updates for Dec. 29',BLN+'2026-12-28/stock-market-today-dow-s-p-live-updates')])

topic('cuaca','BNPB tetapkan 70 daerah berstatus awas; BMKG peringatkan hujan lebat di sejumlah wilayah hingga akhir tahun','id','sosial','umum',[],
 ['BMKG','BNPB'],
 'BNPB mencatat 70 daerah berstatus awas dan meminta wisatawan memantau cuaca selama libur akhir tahun, sementara BMKG mengeluarkan peringatan dini hujan lebat disertai petir di berbagai provinsi, termasuk tempat wisata di Sumatra Utara.',
 [a(TI,'70 Daerah Berstatus Awas, BNPB Ingatkan Wisatawan Pantau Cuaca','https://tirto.id/70-daerah-berstatus-awas-bnpb-ingatkan-wisatawan-pantau-cuaca-ifbq'),
  a(B,'Hujan Sedang hingga Lebat Diprediksi Mengguyur Tempat Wisata Sumut Hingga Akhir 2026','https://regional.bisnis.com/read/20261229/533/2032538/hujan-sedang-hingga-lebat-diprediksi-mengguyur-tempat-wisata-sumut-hingga-akhir-2026'),
  a(KD,'Peringatan Dini BMKG: Kep. Riau Berpotensi Hujan Lebat Disertai Petir Pagi Ini, Mulai Pukul 08.45 WIB','https://databoks.katadata.co.id/lingkungan/statistik/611253b52473484/peringatan-dini-bmkg-kep-riau-berpotensi-hujan-lebat-disertai-petir-pagi-ini-mulai-pukul-08-45-wib'),
  a(KD,'Peringatan Dini BMKG: Maluku Berpotensi Hujan Lebat Disertai Petir Pagi Ini, Mulai Pukul 07.46 WIB','https://databoks.katadata.co.id/lingkungan/statistik/53901462b13de4b/peringatan-dini-bmkg-maluku-berpotensi-hujan-lebat-disertai-petir-pagi-ini-mulai-pukul-07-46-wib'),
  a(KT,'Prakiraan Cuaca Jakarta 29 Desember 2026, Ini Wilayah yang Berpotensi Hujan Ringan','https://regional.kontan.co.id/news/prakiraan-cuaca-jakarta-29-desember-2026-ini-wilayah-yang-berpotensi-hujan-ringan-1'),
  BTS_CUACA])

topic('minyak','Harga minyak naik pada 29 Desember, Brent kembali di atas US$90 per barel setelah serangan terhadap kapal di Selat Hormuz','world','energi','energi',['energi','ekonomi'],
 ['Selat Hormuz','Iran','OPEC'],
 'Setelah sempat merosot di awal pekan, harga minyak dunia menguat pada 29 Desember dan Brent kembali menembus US$90 per barel, dipicu serangan terhadap kapal di Selat Hormuz yang menghidupkan lagi kekhawatiran pasokan; Iran menyebut AS ancaman bagi perdamaian global.',
 [a(KT,'Harga Minyak Dunia Naik Selasa (29/12), Serangan Kapal di Selat Hormuz Jadi Ancaman',KTI+'harga-minyak-dunia-naik-selasa-2912-serangan-kapal-di-selat-hormuz-jadi-ancaman'),
  a(KT,'Minyak Brent Tembus US$ 90 per Barel, Ketegangan di Selat Hormuz Kembali Memanas',KTI+'minyak-brent-tembus-us-90-per-barel-ketegangan-di-selat-hormuz-kembali-memanas'),
  a(KT,'Harga Minyak Dunia Menguat, Serangan Kapal di Selat Hormuz Picu Kekhawatiran Pasokan',KTI+'harga-minyak-dunia-menguat-serangan-kapal-di-selat-hormuz-picu-kekhawatiran-pasokan'),
  a(L,'Harga Minyak Merosot, Investor Cermati Gejolak Kuba hingga Timur Tengah','https://liputan6.com/bisnis/read/8361435/harga-minyak-merosot-investor-cermati-gejolak-kuba-hingga-timur-tengah'),
  a(AJ,'Iran war live: Araghchi calls US a threat to global peace; Hormuz ships hit',AJN+'liveblog/2026/12/29/iran-war-live-araghchi-calls-us-a-threat-to-peace-ships-hit-in-hormuz')])

topic('silva','Sidang keempat kasus kematian Silva di PN Surabaya masuk pemeriksaan ahli; PN terima surat resmi Raffi Ahmad, MA ikut memantau','id','hukum','umum',['politik'],
 ['Silva','PN Surabaya','Mahkamah Agung','Raffi Ahmad'],
 'Sidang keempat perkara kematian siswi Silva di PN Surabaya menghadirkan dua saksi dan tiga ahli, dengan dokter dijadwalkan dihadirkan berikutnya. PN Surabaya menerima surat resmi Raffi Ahmad usai kehadirannya di sidang sebelumnya, dan Plt Sekretaris MA hadir untuk memantau jalannya persidangan.',
 [a(K,'PN Surabaya Terima Surat Resmi Raffi Ahmad Usai Ikut Sidang Kasus Kematian Silva','https://surabaya.kompas.com/read/2026/12/29/145918778/pn-surabaya-terima-surat-resmi-raffi-ahmad-usai-ikut-sidang-kasus-kematian'),
  a(CN,'Sidang Keempat Kasus Silva, Jaksa Hadirkan 2 Saksi dan 3 Ahli',CNI+'nasional/20261229091111-12-1443917/sidang-keempat-kasus-silva-jaksa-hadirkan-2-saksi-dan-3-ahli'),
  a(KU,'Sidang Silva Sudah Masuk Pemeriksaan Ahli, Dokter Akan Dihadirkan',KUM+'taufik-rahadian/sidang-silva-sudah-masuk-pemeriksaan-ahli-dokter-akan-dihadirkan-28rDT9XSzTy'),
  a(KU,'Plt Sekretaris MA Sobandi soal Hadir di Sidang Silva: Pantau dan Awasi Jalannya Persidangan',KUM+'zahit-arofat/plt-sekretaris-ma-sobandi-soal-hadir-di-sidang-silva-pantau-dan-awasi-jalannya-persidangan-28rGYfl9RVu')])

topic('ma','Mahkamah Agung catat kinerja 2026: lebih dari 42 ribu perkara diputus, kasus narkoba terbanyak','id','hukum','umum',['politik'],
 ['Mahkamah Agung'],
 'Dalam laporan akhir tahun, Mahkamah Agung menyebut telah menangani 43.126 perkara sepanjang 2026 dan menuntaskan 42.954 di antaranya, dengan perkara narkoba sebagai yang terbanyak, serta menilai kinerja penanganan perkara terus membaik.',
 [a(A,'MA catat capaian kinerja penanganan perkara 2026 terus membaik',ANT+'5941565/ma-catat-capaian-kinerja-penanganan-perkara-2026-terus-membaik'),
  a(KU,'MA Tangani 43.126 Perkara Sepanjang 2026, Raih Sejumlah Penghargaan',KUM+'muhammad-lutfan-darmawan/ma-tangani-43-126-perkara-sepanjang-2026-raih-sejumlah-penghargaan-28rIFfUfQPy'),
  a(KU,'MA Tangani 43.126 Perkara Sepanjang 2026, Kasus Narkoba Terbanyak',KUM+'zahit-arofat/ma-tangani-43-126-perkara-sepanjang-2026-kasus-narkoba-terbanyak-28rHn1T3xoy'),
  a(TI,'Kinerja MA 2026 Tuntaskan 42.954 Perkara, Sisakan 172','https://tirto.id/kinerja-ma-2026-tuntaskan-42954-perkara-sisakan-172-ifcw')])

topic('kaltim','Gubernur Kaltim Rudy Mas\u2019ud dua kali mangkir dari panggilan Kejagung, beralasan sakit','id','hukum','umum',['politik'],
 ['Rudy Mas\u2019ud','Kejaksaan Agung'],
 'Gubernur Kalimantan Timur Rudy Mas\u2019ud dipanggil Kejaksaan Agung pada 29 Desember namun tidak hadir dengan alasan sakit; ini ketidakhadiran keduanya, dan pengamat menilai ia bisa dijemput paksa.',
 [a(L,'Gubernur Kaltim Dipanggil Kejagung Hari Ini','https://berita.liputan6.com/peristiwa/read/8361614/gubernur-kaltim-dipanggil-kejagung-hari-ini'),
  a(T,'Gubernur Kaltim Mangkir dari Panggilan Jaksa karena Sakit',TMP+'hukum/gubernur-kaltim-mangkir-dari-panggilan-jaksa-karena-sakit-2312583'),
  a(D,'Rudy Mas\'ud 2 Kali Mangkir Panggilan Kejagung, Pengamat: Bisa Dijemput Paksa',DTK+'kalimantan/hukum-dan-kriminal/d-8818846/rudy-masud-2-kali-mangkir-panggilan-kejagung-pengamat-bisa-dijemput-paksa')])

topic('ipacondet','Groundbreaking instalasi pengolahan air Condet dan Semanan oleh PAM Jaya bersama konsorsium CTK\u2013KTI','id','ekonomi','ekonomi',['ekonomi'],
 ['PAM Jaya','Pramono Anung','Chandra Daya Investasi'],
 'Gubernur DKI Pramono Anung meresmikan dimulainya pembangunan instalasi pengolahan air (IPA) Condet dan Semanan yang digarap PAM Jaya bersama konsorsium CTK\u2013KTI, entitas Chandra Daya Investasi (CDIA).',
 [a(KT,'Entitas Chandra Daya Investasi (CDIA) Garap Proyek Air Bersih di Condet & Semanan',KTV+'entitas-chandra-daya-investasi-cdia-garap-proyek-air-bersih-di-condet-semanan'),
  a(KU,'Pramono Groundbreaking Instalasi Pengolahan Air Condet dan Semanan: Seperti Menemukan Harta Karun',KUM+'zahit-arofat/pramono-groundbreaking-instalasi-pengolahan-air-condet-dan-semanan-seperti-menemukan-harta-karun-28rH0Uxnusx'),
  a(R,'Konsorsium CTK-KTI dan PAM JAYA Groundbreaking IPA Condet dan Semanan',REP+'tqt2od370/konsorsium-ctkkti-dan-pam-jaya-groundbreaking-ipa-condet-dan-semanan')])

topic('malaysia','Krisis koalisi Malaysia: PM Anwar Ibrahim rombak kabinet dan copot Ahmad Zahid dari kursi wakil perdana menteri','world','politik','politik',['politik'],
 ['Anwar Ibrahim','Ahmad Zahid Hamidi','Malaysia'],
 'Di tengah krisis koalisi, Perdana Menteri Malaysia Anwar Ibrahim merombak kabinetnya dan mencopot Ahmad Zahid Hamidi dari jabatan wakil perdana menteri sambil menawarkan peran baru.',
 [a(CN,'Gonjang-ganjing Politik Malaysia, PM Anwar Reshuffle Kabinet',CNI+'internasional/20261229142926-106-1444052/gonjang-ganjing-politik-malaysia-pm-anwar-reshuffle-kabinet'),
  a(T,'Krisis Koalisi, Perdana Menteri Anwar Ibrahim Rombak Kabinet Malaysia',TMP+'internasional/dw/krisis-koalisi-perdana-menteri-anwar-ibrahim-rombak-kabinet-malaysia-12823'),
  a(NK,'Malaysia\'s Anwar drops Ahmad Zahid as deputy PM, offers him new role',NKA+'politics/malaysia-s-anwar-drops-ahmad-zahid-as-deputy-pm-offers-him-new-role')])

topic('emas','Harga emas Antam turun sekitar Rp18.000 menjadi Rp2,424 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Emas'],
 'Harga emas batangan Antam pada 29 Desember turun sekitar Rp18.000 menjadi Rp2,424 juta per gram; harga perak Antam juga turun.',
 [a(CN,'Harga Emas Antam Turun Jadi Rp2,424 Juta per Gram Hari Ini',CNI+'ekonomi/20261229091245-92-1443918/harga-emas-antam-turun-jadi-rp2424-juta-per-gram-hari-ini'),
  a(D,'Harga Emas Antam Hari Ini Jatuh!','https://finance.detik.com/berita-ekonomi-bisnis/d-8817826/harga-emas-antam-hari-ini-jatuh'),
  a(L,'Harga Emas Antam 29 Desember 2026 Merosot Rp 18.000, Cek Rincian di Sini',L6+'bisnis/read/8361449/harga-emas-antam-29-desember-2026-merosot-rp-18000-cek-rincian-di-sini')])

topic('tnipolri','Prabowo kumpulkan pimpinan TNI dan Polri di Istana Merdeka bahas keamanan jelang Tahun Baru','id','politik','politik',['politik'],
 ['Prabowo Subianto','TNI','Polri'],
 'Presiden Prabowo mengumpulkan petinggi TNI dan Polri di Istana Merdeka untuk membahas pengamanan menjelang malam pergantian tahun.',
 [a(A,'Di Istana Merdeka, Prabowo kumpulkan pimpinan TNI dan Polri',ANT+'5942030/di-istana-merdeka-prabowo-kumpulkan-pimpinan-tni-dan-polri'),
  a(R,'Prabowo Kumpulkan Petinggi TNI-Polri di Istana Bahas Keamanan Jelang Tahun Baru',REP+'tqtgke5230000/prabowo-kumpulkan-petinggi-tnipolri-di-istana-bahas-keamanan-jelang-tahun-baru')])

topic('pansel','Prabowo tunjuk 11 anggota panitia seleksi KPU dan Bawaslu; publik minta timsel bebas titipan','id','politik','politik',['politik'],
 ['Prabowo Subianto','KPU','Bawaslu'],
 'Presiden Prabowo menunjuk 11 anggota panitia seleksi calon anggota KPU dan Bawaslu, dan kelompok masyarakat sipil mendesak agar tim seleksi bebas dari titipan.',
 [a(T,'Prabowo Tunjuk 11 Anggota Panitia Seleksi KPU dan Bawaslu',TMP+'politik/prabowo-tunjuk-11-anggota-panitia-seleksi-kpu-dan-bawaslu-2312585'),
  a(R,'KISP Dorong Timsel KPU dan Bawaslu Harus Bebas Titipan',REP+'tqszsq484/kisp-dorong-timsel-kpu-dan-bawaslu-harus-bebas-titipan')])

topic('ldii','Polemik SK sesat LDII: Menag sebut fatwa kewenangan MUI, Golkar minta MUI dan ormas Islam mendampingi','id','politik','politik',['politik'],
 ['LDII','MUI','Kementerian Agama'],
 'Menteri Agama menegaskan bahwa fatwa keagamaan merupakan kewenangan MUI dalam polemik SK yang menyebut LDII sesat, sementara Sekjen Golkar meminta MUI dan ormas Islam mendampingi LDII.',
 [a(A,'Sekjen Golkar: MUI dan ormas Islam perlu dampingi LDII',ANT+'5941928/sekjen-golkar-mui-dan-ormas-islam-perlu-dampingi-ldii'),
  a(R,'Menag Soal SK Sesat LDII: Fatwa Keagamaan Kewenangan MUI',REP+'tqt7aj320/menag-soal-sk-sesat-ldii-fatwa-keagamaan-kewenangan-mui')])

topic('bbmsubsidi','Kabar Pertalite jadi Rp12.000 pada 2027 dibantah Airlangga; dilema harga BBM subsidi di tengah tekanan APBN','id','energi','energi',['energi','ekonomi'],
 ['Pertalite','Airlangga Hartarto','APBN'],
 'Menko Perekonomian Airlangga menanggapi kabar bahwa harga Pertalite akan naik menjadi Rp12.000 per liter pada 2027, sementara pemerintah menghadapi dilema harga BBM subsidi di tengah tekanan APBN tahun depan.',
 [a(D,'Beredar Kabar Harga Pertalite Jadi Rp 12.000 di 2027, Ini Respons Airlangga','https://finance.detik.com/energi/d-8818139/beredar-kabar-harga-pertalite-jadi-rp-12-000-di-2027-ini-respons-airlangga'),
  a(T,'Dilema Harga BBM Subsidi di Tengah Tekanan APBN Tahun Depan','https://tempo.co/ekonomi/dilema-harga-bbm-subsidi-di-tengah-tekanan-apbn-tahun-depan-2312402')])

topic('karettengsin','Pascakebakaran Karet Tengsin: api padam, 75 rumah terdampak, Gubernur Pramono temui pengungsi','id','sosial','umum',[],
 ['Pramono Anung','Pemprov DKI'],
 'Kebakaran di Karet Tengsin, Jakarta Pusat, telah padam dengan 75 rumah terdampak; Gubernur Pramono Anung menemui korban dan memastikan kebutuhan pengungsi terpenuhi.',
 [a(K,'Pramono Temui Korban Kebakaran Karet Tengsin Jakpus, Pastikan Kebutuhan Pengungsi Dipenuhi',KOM+'16130591/pramono-temui-korban-kebakaran-karet-tengsin-jakpus-pastikan-kebutuhan'),
  a(B,'Kebakaran di Karet Tengsin Padam, Damkar Catat 75 Rumah Terdampak','https://jakarta.bisnis.com/read/20261229/77/2032625/kebakaran-di-karet-tengsin-padam-damkar-catat-75-rumah-terdampak')])

topic('cikande','Kebakaran gudang pabrik kimia di Cikande, Serang; polisi sebut tak ada korban jiwa','id','sosial','umum',[],
 ['Cikande','Polri'],
 'Gudang bahan kimia sebuah pabrik di kawasan Cikande, Serang, terbakar pada 29 Desember; polisi menyatakan tidak ada korban jiwa.',
 [a(K,'Kebakaran Pabrik Kimia di Cikande Serang, Polisi Sebut Tak Ada Korban Jiwa','https://regional.kompas.com/read/2026/12/29/165708178/kebakaran-pabrik-kimia-di-cikande-serang-polisi-sebut-tak-ada-korban-jiwa'),
  a(CN,'Kebakaran Pabrik di Cikande Serang, Gudang Kimia Dilalap Api',CNI+'nasional/20261229110524-20-1443956/kebakaran-pabrik-di-cikande-serang-gudang-kimia-dilalap-api')])

topic('maganghub','Program MagangHub berlanjut pada 2027, Menaker sebut buka peluang kerja bagi lulusan baru','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Kemnaker','MagangHub'],
 'Kementerian Ketenagakerjaan memastikan program MagangHub berlanjut pada 2027 dan menyebutnya membuka peluang kerja bagi lulusan baru, termasuk penyandang disabilitas.',
 [a(K,'Menaker: MagangHub Buka Peluang Kerja bagi Lulusan Baru, Termasuk Penyandang Disabilitas','https://nasional.kompas.com/read/2026/12/29/17460021/menaker--maganghub-buka-peluang-kerja-bagi-lulusan-baru-termasuk-penyandang'),
  a(T,'Program MagangHub Berlanjut pada 2027',TMP+'ekonomi/program-maganghub-berlanjut-pada-2027--2312611')])

topic('cxmt','AS mencoret produsen cip memori CXMT dari daftar perusahaan militer China versi Pentagon','world','teknologi','ekonomi',['ekonomi','politik'],
 ['CXMT','Pentagon','Amerika Serikat','China'],
 'Pemberitahuan resmi menunjukkan AS menghapus produsen cip memori China CXMT dari daftar perusahaan yang dikaitkan dengan militer China versi Pentagon.',
 [a(KT,'AS Menghapus CXMT dari Daftar Perusahaan Militer China Versi Pentagon',KTI+'as-menghapus-cxmt-dari-daftar-perusahaan-militer-china-versi-pentagon'),
  a(NK,'US removes CXMT from Pentagon list of Chinese military firms, notice shows',NKA+'politics/international-relations/us-china-tensions/us-removes-cxmt-from-pentagon-list-of-chinese-military-firms-notice-shows')])

topic('snbp','Kuota sekolah SNBP 2027 diumumkan, siswa diminta cek ketentuan dan masa sanggah','id','sosial','umum',[],
 ['SNBP','SNPMB'],
 'Panitia SNPMB mengumumkan kuota sekolah untuk SNBP 2027 pada 29 Desember, disertai panduan cara cek dan masa sanggah bagi sekolah.',
 [a(D,'Kuota Sekolah SNBP 2027 Diumumkan Hari Ini Pukul 3 Sore, Cek Ketentuannya!','https://detik.com/edu/seleksi-masuk-pt/d-8817857/kuota-sekolah-snbp-2027-diumumkan-hari-ini-pukul-3-sore-cek-ketentuannya'),
  a(D,'Cara Cek Pengumuman Kuota Sekolah SNBP 2027 Lengkap Panduan Sanggah',DTK+'sumbagsel/berita/d-8818030/cara-cek-pengumuman-kuota-sekolah-snbp-2027-lengkap-panduan-sanggah'),
  a(KD,'Link Cek Kuota Sekolah SNBP 2027, Cara Cek dan Ketentuan Terbaru','https://katadata.co.id/lifestyle/varia/6b332cf17056b/link-cek-kuota-sekolah-snbp-2027-cara-cek-dan-ketentuan-terbaru')])

radar = [
 {"o":"Bisnis","t":"Merger PGN dan Pertagas Dinilai Akan Perkuat Ketahanan Sektor Gas","u":"https://ekonomi.bisnis.com/read/20261229/44/2032554/merger-pgn-dan-pertagas-dinilai-akan-perkuat-ketahanan-sektor-gas"},
 {"o":"Bisnis","t":"Pertamina Patra Niaga Siapkan 60 SPBU Modular untuk Libur Nataru 2027","u":"https://foto.bisnis.com/view/20261229/2032666/pertamina-patra-niaga-siapkan-60-spbu-modular-untuk-libur-nataru-2027"},
 {"o":"Katadata","t":"Pertamina Bawa 2,4 Juta Barel Minyak dari Aljazair dan Malaysia ke RI pada 2026","u":"https://katadata.co.id/berita/industri/6b33ba2bba75b/pertamina-bawa-2-4-juta-barel-minyak-dari-aljazair-dan-malaysia-ke-ri-pada-2026"},
 {"o":"Katadata","t":"Kejar Target E20, Pemerintah Bidik Sagu Papua sebagai Bahan Baku Bioetanol","u":"https://katadata.co.id/berita/industri/6b33755ba06c9/kejar-target-e20-pemerintah-bidik-sagu-papua-sebagai-bahan-baku-bioetanol"},
 {"o":"Antara","t":"Wamen ESDM pastikan BBM, LPG, listrik tahun baru di Gorontalo cukup","u":"https://www.antaranews.com/berita/5942006/wamen-esdm-pastikan-bbm-lpg-listrik-tahun-baru-di-gorontalo-cukup"},
 {"o":"Liputan6","t":"Terbongkar Penyelewengan BBM Subsidi di Bali untuk Tambang Liar dan Wisata","u":"https://www.liputan6.com/news/read/8361833/terbongkar-penyelewengan-bbm-subsidi-di-bali-untuk-tambang-liar-dan-wisata"},
 {"o":"Bloomberg","t":"Russia Sends LNG Ship Across Arctic East as EU Import Ban Nears","u":"https://www.bloomberg.com/news/articles/2026-12-29/russia-sends-lng-ship-across-arctic-east-as-eu-import-ban-nears"},
]

outlets = old['outlets']
DT = '("berita 29 Desember 2026" dan "Selasa (29/12/2026)")'
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
NAS = '; ditambah pencarian "nasional Selasa 29 Desember 2026"'
FW = 'Halaman tidak dapat dibuka (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs "news December 29 2026" dan "December 29, 2026"'
vias = {
 'antara':(FETCH+NAS+'; ID artikel sebelum 5941300 (28 Des), video, situs biro daerah dan artikel kalender diabaikan',False,False),
 'detik':(FETCH+NAS+'; ID sebelum d-8817700 (28 Des, termasuk peringatan cuaca dan jadwal konser), artikel kalender, daftar libur dan halaman tag diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261229, halaman fokus dan sinopsis film diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel sebelum 8361400 (28 Des) diabaikan',False,False),
 'kumparan':(FETCH+'; artikel ber-ID di bawah 28rB (28 Des ke bawah, termasuk proyeksi IHSG 28r9) serta jadwal tayangan diabaikan',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261229 diabaikan (termasuk ringkasan riset 28 Des malam)',False,False),
 'katadata':(FETCH+'; artikel kalender dan artikel lama (ID 6b30/6b28) diabaikan; dari peringatan cuaca otomatis databoks hanya dua contoh yang dihitung',False,False),
 'republika':(FETCH+'; halaman kanal diabaikan; hanya artikel ber-ID tqsx ke atas dan tqt yang dipakai karena ID tqs lebih awal bisa bertanggal 28 Des',False,False),
 'kompas':(SRCH+'; URL bertanggal sebelum 2026/12/29 diabaikan',False,False),
 'tempo':(SRCH+NAS+'; artikel ber-ID di bawah 2312400 diabaikan karena tanggal tidak pasti',False,False),
 'tirto':(SRCH+'; hanya artikel berkode ifbo, ifbq, ifbx dan ifc* (bertanggal 29 Des) dipakai; kode ifa/ifbl dan kode ber-huruf besar/angka (ifbA, ifbW, ifb9) diabaikan karena urutan tanggal tidak pasti; halaman jadwal salat/imsakiyah diabaikan',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai bila judul atau hasil pencarian per tanggal jelas merujuk 29 Des',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261229 diabaikan',False,False),
 'aljazeera':(FW+'; hanya URL bertanggal 2026/12/29 yang dipakai',False,False),
 'bloomberg':(FW+'; hanya URL bertanggal 2026-12-29 (dan pembaruan pasar langsung 29 Des) yang dipakai',False,False),
 'nikkei':('Pencarian khusus situs "news December 29 2026" dan "December 29, 2026"; URL tanpa tanggal, dipakai hanya bila peristiwanya jelas terjadi 29 Des',False,False),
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
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia','Natal','Nataru')]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={x['u'] for t in T_ for x in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.464","unit":"/US$","change":"melemah","dir":"down","note":"Penutupan spot Selasa 29 Des menurut Kontan (\"Rupiah Melemah ke Rp 18.464 per Dolar AS, Investor Menanti Risalah The Fed\") dan CNN Indonesia (\"Rupiah Melemah ke Rp18.464 per Dolar AS Selasa Sore\"); melemah dari Rp18.457 pada 28 Des (sekitar 0,04%, dihitung dari dua judul Kontan). CNBC Indonesia mencatat penutupan Rp18.455; Detik melaporkan dolar sempat tembus Rp18.487 di tengah perdagangan","src":"https://investasi.kontan.co.id/news/rupiah-melemah-ke-rp-18464-per-dolar-as-investor-menanti-risalah-the-fed"},
 {"label":"IHSG","value":"5.120,6","unit":"","change":"−1,03%","dir":"down","note":"Penutupan Selasa 29 Des, sehari sebelum perdagangan terakhir 2026 (CNBC Indonesia: \"IHSG Ditutup Melemah 1,03% ke Level 5.120,6\"; Bisnis mencatat angka yang sama)","src":"https://www.cnbcindonesia.com/market/20261229155006-17-798158/ihsg-ditutup-melemah-103-ke-level-51206"},
 {"label":"Brent","value":"≈US$90","unit":"/barel","change":"naik","dir":"up","note":"Kontan memberitakan harga minyak naik pada Selasa 29 Des dan Brent \"tembus US$ 90 per barel\" setelah serangan terhadap kapal di Selat Hormuz; angka penutupan persisnya tidak tercantum di judul dan isi halaman tidak dapat dibuka pada run ini. Angka penutupan terakhir yang pernah tercatat: US$90,34 (Kontan, 24 Des)","src":"https://internasional.kontan.co.id/news/minyak-brent-tembus-us-90-per-barel-ketegangan-di-selat-hormuz-kembali-memanas"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan Bisnis (\"Breaking! BI Naikkan BI Rate jadi 6,25% di Desember 2026\") dan CNBC Indonesia; tidak ada RDG dalam jendela ini. RDG berikutnya mengikuti jadwal RDG 2027 yang diumumkan BI (Antara; CNBC Indonesia, 24 Des); tidak ditemukan berita perubahan BI-Rate sesudah 16 Des. Kontan memuat proyeksi analis bahwa BI-Rate bisa naik dua kali pada kuartal I 2027","src":"https://ekonomi.bisnis.com/read/20261216/9/2030066/breaking-bi-naikkan-bi-rate-jadi-625-di-desember-2026"},
]
# judul dibaca: 16 pencarian "berita 29 Desember 2026"/"news December 29 2026" + 16 pencarian "Selasa (29/12/2026)"/"December 29, 2026"
# + 3 pencarian "nasional Selasa 29 Desember 2026" + 3 pencarian data pasar/BI-Rate (3 pencarian Reuters/AP/BBC ditolak); masing-masing 10 judul
headlinesRead = 38*10
dropped = ['Pernyataan Prabowo soal kebocoran dan kapal asing di perairan RI — hanya CNBC Indonesia (judul tidak menyebut lokasi kunjungan)',
           'Kampung Boncos digerebek lagi, penusukan di Nusa Penida, gempa Kutai Timur dan Ternate, guru honorer Mamuju hibahkan lahan TNI — hanya Kompas',
           'China cetak rekor 99 peluncuran roket, Korea Utara bobol kripto US$6,95 miliar, pemda kekurangan penerimaan Rp207 triliun, stok pupuk 2027 — hanya Kontan',
           'KPK terima vonis 6 tahun Yaqut, orangutan dievakuasi di Ketapang, penumpukan penumpang Tanah Abang — hanya CNN Indonesia',
           'Thailand–Kamboja sepakat pulihkan kepercayaan, BGN kembalikan Rp3,11 triliun sisa MBG, BPHTB Rp24,17 triliun, perluasan KEK Galang Batang — hanya Antara',
           'Libur 31 Desember dan Tahun Baru 2027, biaya IKN Rp101 triliun, FPI bangkit, kecelakaan Avanza di Palas — hanya Detik',
           'Jejak tambang ilegal Kalimantan, suntik mati warga Batam, tahanan meninggal di Rutan Polres Jaksel, bank Belanda tutup layanan daring — hanya Liputan6',
           'Zero ODOL 2027, suspensi saham MMIX, ransomware Dukcapil (lanjutan), pembatasan truk Lebaran — hanya Bisnis',
           'Krisis penyidik KPK, 27 LHKPN tak wajar, kepulangan Sheikh Hasina, OJK siapkan aturan kripto syariah — hanya Tempo',
           'Badai di pantai timur AS, MSF hentikan klinik di Sudan Selatan, 5.700 migran tewas menuju Spanyol — hanya Al Jazeera',
           'Sidang AI DPR AS dengan Musk–Altman–Pichai, kedelai dibeli China, partai kanan Eropa menguat — hanya Bloomberg',
           'Saham Vanke rekor terendah, Sri Lanka jadi hub narkoba, gencatan senjata Ramadan di Thailand selatan — hanya Nikkei Asia',
           'Eksepsi korupsi motor listrik MBG, akar ekstremisme anak — hanya Tirto',
           'Riza Chalid akan disidang in absentia, preman Bandung ditangkap — hanya Republika',
           'Kapolri mutasi perwira termasuk Dankor Brimob, laporan keberlanjutan GoTo — hanya Katadata',
           'Video bernada seksual mahasiswa UNS (lanjutan) — hanya Kompas pada 29 Des; artikel Republika ber-ID tqsk diabaikan karena tanggal tidak pasti']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.')
new=dict(old)
new.update({
 "updated":"2026-12-30T06:00:00+07:00",
 "updatedLabel":"Rabu, 30 Desember 2026 · 06.00 WIB",
 "window":"Jendela berita: 29 Des 2026 00.00 – 30 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-29T00:00:00+07:00","end":"2026-12-30T05:30:00+07:00","researched":"30 Desember 2026, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
