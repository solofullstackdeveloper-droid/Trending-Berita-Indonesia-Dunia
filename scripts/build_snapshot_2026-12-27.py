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
TMP='https://www.tempo.co/'
REP='https://news.republika.co.id/berita/'
KDT='https://katadata.co.id/berita/'

# artikel yang membahas dua topik
PERTAMINA_BTS_KU = a(KU,'Populer: Pertamina Jamin BBM Aman Selama Konser BTS; Antam Hemat Rp 966,7 Juta',KUM+'tim-kumparan/populer-pertamina-jamin-bbm-aman-selama-konser-bts-antam-hemat-rp-966-7-juta-28q9ZvYo49Q')
BTS_SLANK_KU = a(KU,'BTS dan Slank Siap Guncang Jakarta Hari Ini',KUM+'giovanni/bts-dan-slank-siap-guncang-jakarta-hari-ini-28q53xbvtI1')
JADWAL_BOLA_DT = a(D,'Jadwal Bola Hari Ini: Laga-laga Sengit Super League hingga Premier League','https://sport.detik.com/sepakbola/bola-dunia/d-8814170/jadwal-bola-hari-ini-laga-laga-sengit-super-league-hingga-premier-league')

topic('bts','Konser BTS "Arirang" hari pertama di GBK: ARMY memadati Senayan, pengamanan berlapis Polri, penipu tiket ditangkap','id','hiburan','umum',[],
 ['BTS','GBK','Polri','Prabowo'],
 'Hari pertama rangkaian tiga malam konser BTS "Arirang" di Gelora Bung Karno dibuka dengan lagu "Hooligan" di hadapan puluhan ribu ARMY. Polri menyiapkan pengamanan berlapis, polisi menangkap pelaku penipuan tiket, UMKM berjualan suvenir, dan Mensesneg ditanya soal kemungkinan Presiden hadir.',
 [a(A,'"Hooligan" jadi lagu pembuka konser "ARIRANG" di Jakarta','https://antaranews.com/berita/5938385/hooligan-jadi-lagu-pembuka-konser-arirang-di-jakarta'),
  a(C,'Waspada! Begini Prediksi Cuaca di Jakarta saat Ada Konser BTS di GBK',CNB+'tech/20261226145055-37-797332/waspada-begini-prediksi-cuaca-di-jakarta-saat-ada-konser-bts-di-gbk'),
  a(C,'BTS Buka Konser dengan Lagu Hooligan, Teriak "Jakarta Mana Suaranya!"',CNB+'lifestyle/20261226193048-33-797403/bts-buka-konser-dengan-lagu-hooligan-teriak-jakarta-mana-suaranya'),
  a(C,'BTS Guncang GBK! ARMY Membludak, Jungkook Ngomong Bahasa Indonesia',CNB+'lifestyle/20261226194550-34-797406/bts-guncang-gbk-army-membludak-jungkook-ngomong-bahasa-indonesia'),
  a(CN,'Konser BTS di Jakarta Dimulai Hari Ini, Cek Rundown Lengkapnya',CNI+'hiburan/20261226063355-227-1443022/konser-bts-di-jakarta-dimulai-hari-ini-cek-rundown-lengkapnya'),
  a(CN,'ARMY Serbu GBK di Hari Pertama Konser BTS',CNI+'hiburan/20261226154741-227-1443140/army-serbu-gbk-di-hari-pertama-konser-bts'),
  a(L,'Penggemar BTS Mulai Padati GBK',L6+'news/read/8360355/penggemar-bts-mulai-padati-gbk'),
  a(L,'Konser BTS di GBK, Polri Siapkan Pengamanan Berlapis',L6+'news/read/8360405/konser-bts-di-gbk-polri-siapkan-pengamanan-berlapis'),
  a(L,'Soal Presiden Prabowo Bakal Hadiri Konser BTS, Mensesneg Jawab Begini',L6+'news/read/8360403/soal-presiden-prabowo-bakal-hadiri-konser-bts-mensesneg-jawab-begini'),
  a(KU,'Foto: ARMY Padati GBK Jelang Konser BTS \'Arirang\' Hari Pertama',KUM+'dzaki-fadilah-1769404930948412040/foto-army-padati-gbk-jelang-konser-bts-arirang-hari-pertama-28qA4t2mldU'),
  a(KU,'Penantian Panjang ARMY Asal Sukabumi: Nabung Sejak SMP, Kini Bisa Nonton Konser BTS di GBK',KUM+'kumparannews/penantian-panjang-army-asal-sukabumi-nabung-sejak-smp-kini-bisa-nonton-konser-bts-di-gbk-28q4Zeqjl7L'),
  BTS_SLANK_KU, PERTAMINA_BTS_KU,
  a(K,'Hari Pertama Konser BTS Diprediksi Hujan, Jangan Lupa Bawa Mantel dan Payung','https://megapolitan.kompas.com/read/2026/12/26/09373061/hari-pertama-konser-bts-diprediksi-hujan-jangan-lupa-bawa-mantel-dan'),
  a(B,'UMKM Meriahkan Konser BTS dengan Berjualan Suvenir','https://jakarta.bisnis.com/read/20261226/77/2032195/umkm-meriahkan-konser-bts-dengan-berjualan-suvenir'),
  a(R,'Saran Army Agar Bisa Nonton Konser BTS dengan Nyaman di Gelora Bung Karno','https://ameera.republika.co.id/berita/tqnupe348/saran-army-agar-bisa-nonton-konser-bts-dengan-nyaman-di-gelora-bung-karno'),
  a(R,'Polisi Tangkap Pelaku Penipuan Tiket BTS, Modus Terungkap','https://ameera.republika.co.id/berita/tqn1x3409/polisi-tangkap-pelaku-penipuan-tiket-bts-modus-terungkap')])

topic('hambalang','Libur Natal, Prabowo kumpulkan 20 akademisi ekonomi di Hambalang bahas target pertumbuhan 6 persen; Wapres ikut rapat hingga malam','id','politik','politik',['politik','ekonomi'],
 ['Prabowo','Gibran','Hambalang'],
 'Presiden Prabowo memanfaatkan libur akhir pekan untuk berdiskusi dengan sekitar 20 ekonom kampus di kediamannya di Hambalang, membahas jalan menuju pertumbuhan ekonomi 6 persen. Wakil Presiden juga dilaporkan mengikuti rapat bersama Presiden dari sore sampai malam.',
 [a(A,'Akhir pekan, Prabowo diskusi dengan akademisi ekonomi di Hambalang',ANT+'5938298/akhir-pekan-prabowo-diskusi-dengan-akademisi-ekonomi-di-hambalang'),
  a(A,'Hari libur, Wapres rapat bersama Presiden sore sampai malam hari',ANT+'5938355/hari-libur-wapres-rapat-bersama-presiden-sore-sampai-malam-hari'),
  a(CN,'Prabowo Menerima 20 Akademisi Ekonomi di Hambalang',CNI+'nasional/20261226202248-20-1443212/prabowo-menerima-20-akademisi-ekonomi-di-hambalang'),
  a(L,'Libur Natal Prabowo Diisi Diskusi Ekonomi Bersama Akademisi',L6+'news/read/8360483/libur-natal-prabowo-diisi-diskusi-ekonomi-bersama-akademisi'),
  a(R,'Prabowo Kumpulkan Ekonom Kampus di Hambalang Bahas Target Pertumbuhan 6 Persen',REP+'tqo6fj1430000/prabowo-kumpulkan-ekonom-kampus-di-hambalang-bahas-target-pertumbuhan-6-persen'),
  a(T,'Prabowo Kumpulkan Akademikus di Hambalang saat Libur Natal',TMP+'politik/prabowo-kumpulkan-akademikus-di-hambalang-saat-libur-natal-2312086')])

topic('ligainggris','Boxing Day Liga Inggris: Brighton dan Spurs menang, Aston Villa tekuk Leeds 2-0 dan naik ke posisi kelima','world','olahraga','umum',[],
 ['Liga Inggris'],
 'Laga Boxing Day Liga Primer Inggris menjadi sorotan media olahraga: Brighton dan Tottenham meraih kemenangan, Aston Villa mengalahkan Leeds United 2-0 untuk naik ke peringkat kelima, sementara Liverpool dan Manchester City bertanding pada malam harinya.',
 [a(CN,'Hasil Liga Inggris: Brighton dan Spurs Perkasa di Boxing Day',CNI+'olahraga/20261226234510-142-1443231/hasil-liga-inggris-brighton-dan-spurs-perkasa-di-boxing-day'),
  a(R,'Aston Villa Tekuk Leeds United 2-0, Naik ke Posisi Kelima Liga Primer Inggris',REP+'tqnqxu348/aston-villa-tekuk-leeds-united-20-naik-ke-posisi-kelima-liga-primer-inggris'),
  a(K,'Jadwal Liga Inggris Malam Ini: Hull City Vs Liverpool dan Newcastle United Vs Man City','https://bola.kompas.com/read/2026/12/26/06394178/jadwal-liga-inggris-malam-ini-hull-city-vs-liverpool-dan-newcastle-united-vs-man'),
  a(B,'Prediksi Tottenham vs Bournemouth, Head to Head dan Susunan Pemain','https://bola.bisnis.com/read/20261226/393/2032223/prediksi-tottenham-vs-bournemouth-head-to-head-dan-susunan-pemain'),
  JADWAL_BOLA_DT])

topic('superleague','Super League akhir paruh musim: Bali United gebuk Persebaya 4-0, Dewa United geser Persija, PSS vs Persija tentukan juara paruh musim','id','olahraga','umum',[],
 ['Super League','Persija'],
 'Pekan terakhir paruh musim Super League pada 26 Desember diwarnai kemenangan 4-0 Bali United atas Persebaya dan pesta lima gol Dewa United ke gawang Java United yang menggeser Persija. Persija yang bertandang ke markas PSS batal kembali ke puncak klasemen.',
 [a(CN,'Hasil Super League: Pesta 5 Gol Lawan Java, Dewa United Gusur Persija',CNI+'olahraga/20261226165622-142-1443155/hasil-super-league-pesta-5-gol-lawan-java-dewa-united-gusur-persija'),
  a(CN,'Hasil Super League: Gebuk Persebaya 4-0, Bali United Salip Persib',CNI+'olahraga/20261226170203-142-1443156/hasil-super-league-gebuk-persebaya-4-0-bali-united-salip-persib'),
  a(CN,'Klasemen Super League: Persija Batal ke Puncak di Malam Tahun Baru',CNI+'olahraga/20261226214937-142-1443223/klasemen-super-league-persija-batal-ke-puncak-di-malam-tahun-baru'),
  a(CN,'Link Live Streaming PSS v Persija: Kans Macan Kemayoran ke Puncak Lagi',CNI+'olahraga/20261226180511-142-1443191/link-live-streaming-pss-v-persija-kans-macan-kemayoran-ke-puncak-lagi'),
  a(A,'Laga kandang, Bali United pesta gol lawan Persebaya Surabaya','https://bali.antaranews.com/berita/422561/laga-kandang-bali-united-pesta-gol-lawan-persebaya-surabaya'),
  a(K,'Jadwal Super League Hari Ini: Ada Bali United Vs Persebaya dan PSS Vs Persija','https://bola.kompas.com/read/2026/12/26/05213498/jadwal-super-league-hari-ini-ada-bali-united-vs-persebaya-dan-pss-vs-persija'),
  a(B,'Prediksi PSS vs Persija: Misi Macan Kemayoran Kunci Juara Paruh Musim','https://bola.bisnis.com/read/20261226/398/2032222/prediksi-pss-vs-persija-misi-macan-kemayoran-kunci-juara-paruh-musim'),
  a(B,'Persija Tatap Juara Paruh Musim, Shin Tae-yong Incar Rekor 10 Tahun','https://bola.bisnis.com/read/20261226/60/2032187/persija-tatap-juara-paruh-musim-shin-tae-yong-incar-rekor-10-tahun'),
  JADWAL_BOLA_DT])

topic('arusnatal','Libur Natal: 386 ribu kendaraan keluar Jakarta, penumpang angkutan umum dan kapal naik, puncak arus balik diprediksi 27 Desember','id','sosial','umum',['ekonomi'],
 ['Polri','Pelindo','Nataru'],
 'Sehari setelah Natal, data arus libur menunjukkan sekitar 386 ribu kendaraan keluar Jakarta, penumpang angkutan umum dan pelabuhan Pelindo naik dibanding tahun lalu, dan kunjungan wisatawan ke Banten diprediksi tembus 2 juta. Puncak arus balik libur Natal diperkirakan terjadi pada 27 Desember.',
 [a(L,'Libur Natal, 386 Ribu Kendaraan Keluar Jakarta',L6+'news/read/8360310/libur-natal-386-ribu-kendaraan-keluar-jakarta'),
  a(KU,'Puncak Arus Balik Libur Natal Diprediksi Terjadi 27 Desember',KUM+'jonathan-nathaniel/puncak-arus-balik-libur-natal-diprediksi-terjadi-27-desember-28q7Gbb0mS1'),
  a(KU,'Pelindo Layani 1,25 Juta Penumpang hingga H+1 Natal 2026, Naik 7,03 Persen',KUM+'kumparanstudio/pelindo-layani-1-25-juta-penumpang-hingga-h-1-natal-2026-naik-7-03-persen-28qAgAHyxEF'),
  a(KU,'Polri Pantau Arus Transportasi Nasional, Masyarakat Diimbau Utamakan Keselamatan Saat Libur Nataru',KUM+'tim-kumparan/polri-pantau-arus-transportasi-nasional-masyarakat-diimbau-utamakan-keselamatan-saat-libur-nataru-28q1pgHSff2'),
  a(T,'Jumlah Penumpang Angkutan Umum Natal 2026 Naik',TMP+'ekonomi/jumlah-penumpang-angkutan-umum-natal-2026-naik-2311980'),
  a(B,'Libur Nataru 2026/2027, Kunjungan Wisatawan ke Banten Diprediksi Tembus 2 Juta Orang','https://foto.bisnis.com/view/20261226/2032201/libur-nataru-20262027-kunjungan-wisatawan-ke-banten-diprediksi-tembus-2-juta-orang')])

topic('emas','Harga emas Antam dan Pegadaian stabil di akhir pekan 26 Desember','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian'],
 'Media ekonomi melaporkan harga emas Antam, Galeri 24 dan UBS di Pegadaian pada Sabtu 26 Desember yang bertahan tanpa perubahan di akhir pekan.',
 [a(K,'Harga Emas Hari Ini di Pegadaian 26 Desember 2026: Galeri 24-UBS','https://money.kompas.com/read/2026/12/26/081941026/harga-emas-hari-ini-di-pegadaian-26-desember-2026-galeri-24-ubs'),
  a(B,'Harga Emas Antam di Pegadaian Hari Ini, Sabtu 26 Desember 2026','https://market.bisnis.com/read/20261226/235/2032162/harga-emas-antam-di-pegadaian-hari-ini-sabtu-26-desember-2026'),
  a(L,'Harga Emas Antam 26 Desember 2026 Stabil, Cek Daftar Terbarunya',L6+'bisnis/read/8360247/harga-emas-antam-26-desember-2026-stabil-cek-daftar-terbarunya'),
  a(C,'Harga Emas Antam Tak Tergoyahkan di Akhir Pekan, Ini Rinciannya',CNB+'research/20261226084619-128-797286/harga-emas-antam-tak-tergoyahkan-di-akhir-pekan-ini-rinciannya'),
  a(C,'Harga Emas Galeri 24, UBS, Antam & Antam Retro Hari Ini, Cek Daftarnya',CNB+'research/20261226074621-128-797281/harga-emas-galeri-24-ubs-antam-antam-retro-hari-ini-cek-daftarnya')])

topic('pertamina','Pertamina jaga pasokan dan layanan BBM selama Nataru: Kilang Balongan, jaminan BBM saat konser BTS, layanan maritim Transkoport','id','energi','energi',['energi'],
 ['Pertamina'],
 'Pertamina menyatakan pasokan BBM aman selama libur Natal dan Tahun Baru, termasuk lewat Kilang Balongan dan saat konser BTS di Jakarta. Di daerah, Pertamina Patra Niaga menyiapkan layanan khusus Nataru, sementara bersama Ditjen Hubla meluncurkan Transkoport untuk pelayanan maritim.',
 [a(T,'Pertamina Jamin Pasokan BBM Lewat Kilang Balongan',TMP+'ekonomi/pertamina-jamin-pasokan-bbm-lewat-kilang-balongan-2312038'),
  PERTAMINA_BTS_KU,
  a(B,'Strategi Pertamina Patra Niaga Jatimbalinus Beri Pengalaman Baru saat Nataru','https://surabaya.bisnis.com/read/20261226/531/2032182/strategi-pertamina-patra-niaga-jatimbalinus-beri-pengalaman-baru-saat-nataru'),
  a(C,'Pertamina & Ditjen Hubla Luncurkan Transkoport, Jaga Pelayanan Maritim',CNB+'news/20261226122406-4-797304/pertamina-ditjen-hubla-luncurkan-transkoport-jaga-pelayanan-maritim')])

topic('ukraina','Gencatan senjata Natal berakhir, Rusia kembali gempur Kyiv dengan rudal','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina'],
 'Begitu gencatan senjata Natal berakhir, Rusia kembali menyerang Kyiv dengan rudal dan menewaskan sedikitnya satu orang; Ukraina menuduh Moskow memakai rudal buatan Korea Utara untuk menghantam pembangkit listrik.',
 [a(KD,'Abaikan Seruan Eropa, Rusia Langsung Gempur Ukraina Usai Gencatan Senjata Natal',KDT+'internasional/6b2f6dc2570cb/abaikan-seruan-eropa-rusia-langsung-gempur-ukraina-usai-gencatan-senjata-natal'),
  a(KT,'Gencatan Senjata Natal Berakhir, Kyiv Kembali Diserang Rudal','https://internasional.kontan.co.id/news/gencatan-senjata-natal-berakhir-kyiv-kembali-diserang-rudal'),
  a(AJ,'Russian missile attack kills one in Ukraine after Christmas truce ends','https://www.aljazeera.com/news/2026/12/26/russian-missile-attack-hits-kyiv-after-christmas-truce-ends-says-mayor'),
  a(AJ,'Ukraine accuses Russia of firing North Korean missiles at Kyiv power plant','https://www.aljazeera.com/news/2026/12/26/ukraine-accuses-russia-of-firing-north-korean-missiles-at-kyiv-power-plant')])

topic('enji','Kasus narkoba Enji: tes urine positif amfetamin, hasil tes berbeda, Polda Metro periksa 25 saksi','id','hukum','umum',[],
 ['Polda Metro Jaya','Polri'],
 'Polda Metro Jaya menyatakan tes urine Enji positif amfetamin dan metamfetamin, sementara hasil tes narkoba yang berbeda membuat polisi memeriksa 25 saksi dan enam ahli; pengacaranya mengungkap pengakuan kliennya soal narkoba.',
 [a(CN,'Polda Metro: Tes Urine Enji Positif Amphetamine dan Methampethamine',CNI+'nasional/20261226133841-12-1443088/polda-metro-tes-urine-enji-positif-amphetamine-dan-methampethamine'),
  a(L,'Enji Dibawa ke Rumah, Pengacara Ungkap Pengakuan soal Narkoba',L6+'news/read/8360527/enji-dibawa-ke-rumah-pengacara-ungkap-pengakuan-soal-narkoba'),
  a(KD,'Hasil Tes Narkoba Enji Berbeda, Polda Metro Periksa 25 Saksi dan 6 Ahli',KDT+'nasional/6b2faee212296/hasil-tes-narkoba-enji-berbeda-polda-metro-periksa-25-saksi-dan-6-ahli')])

topic('israel','Serangan Israel berlanjut: warga Gaza tewas, target kepala staf Hizbullah di Beirut, kekerasan pemukim di Tepi Barat cetak rekor','world','geopolitik','politik',['politik'],
 ['Israel','Hizbullah','Palestina'],
 'Serangan Israel di Gaza menewaskan sedikitnya 11 warga Palestina, militer Israel mengklaim menyerang kepala staf Hizbullah di Beirut, dan PBB mencatat serangan pemukim Israel di Tepi Barat mencapai rekor tertinggi sepanjang 2026.',
 [a(AJ,'Israeli attacks on Gaza kill at least 11 Palestinians, including child','https://www.aljazeera.com/news/2026/12/26/israeli-attacks-on-gaza-kill-at-least-four-palestinians-wound-girl'),
  a(KU,'Militer Israel Klaim Serang Kepala Staf Hizbullah di Beirut',KUM+'fadjar-hadi/militer-israel-klaim-serang-kepala-staf-hizbullah-di-beirut-28qJwEJEanh'),
  a(L,'PBB: Serangan Pemukim Israel di Tepi Barat Capai Rekor Tertinggi pada 2026',L6+'global/read/8360201/pbb-serangan-pemukim-israel-di-tepi-barat-capai-rekor-tertinggi-pada-2026')])

topic('suntikmati','Permohonan suntik mati tiga warga Batam karena himpitan ekonomi berujung penyelidikan polisi','id','sosial','umum',['ekonomi'],
 ['Batam','Polri'],
 'Tiga warga Batam mengajukan permohonan suntik mati dengan alasan hidup sangat miskin. Polisi kemudian menyelidiki kasus ini, termasuk dugaan penyebaran kabar bohong.',
 [a(R,'Polisi Selidiki Permohonan Suntik Mati Tiga Warga Batam, Ada Dugaan Penyebaran Kabar Bohong',REP+'tqntn8348/polisi-selidiki-permohonan-suntik-mati-tiga-warga-batam-ada-dugaan-penyebaran-kabar-bohong'),
  a(T,'Hidup Miskin Sekali sampai Minta Suntik Mati',TMP+'politik/permohonan-suntik-mati-warga-batam-2311991')])

topic('natalkondusif','Pejabat apresiasi perayaan Natal yang kondusif di Papua dan Makassar; Puan soroti warga Papua dan korban bencana','id','politik','politik',['politik'],
 ['Papua','Puan Maharani','Kementerian HAM'],
 'Kapolda di Tanah Papua dan Menteri HAM menilai perayaan Natal berlangsung aman dan kondusif, sementara Ketua DPR Puan Maharani dalam pesan Natalnya menyoroti warga Papua dan para korban bencana.',
 [a(A,'Kapolda apresiasi masyarakat jaga keamanan saat Natal di Tanah Papua',ANT+'5938211/kapolda-apresiasi-masyarakat-jaga-keamanan-saat-natal-di-tanah-papua'),
  a(A,'Menteri HAM apresiasi perayaan Natal di Makassar yang kondusif',ANT+'5938220/menteri-ham-apresiasi-perayaan-natal-di-makassar-yang-kondusif'),
  a(KD,'Puan Maharani Soroti Warga Papua dan Korban Bencana dalam Pesan Natal',KDT+'nasional/6b2f7ac98b232/puan-maharani-soroti-warga-papua-dan-korban-bencana-dalam-pesan-natal')])

topic('slank','Konser 43 tahun Slank di Ancol jadi ajang nostalgia penggemar','id','hiburan','umum',[],
 ['Slank','Ancol'],
 'Slank merayakan 43 tahun berkarya lewat konser di Ancol pada malam yang sama dengan konser BTS, menarik penggemar dari berbagai daerah yang datang untuk bernostalgia.',
 [a(K,'Cerita Penggemar Slank, Jauh-jauh ke Ancol demi Bernostalgia dengan Sang Idola','https://megapolitan.kompas.com/read/2026/12/26/22395651/cerita-penggemar-slank-jauh-jauh-ke-ancol-demi-bernostalgia-dengan-sang'),
  a(KU,'Foto: 43 Tahun Berkarya, Slank Kembali Guncang Panggung Ancol',KUM+'dzaki-fadilah-1769404930948412040/foto-43-tahun-berkarya-slank-kembali-guncang-panggung-ancol-28qFli2DXem'),
  BTS_SLANK_KU])

topic('tsunamiaceh','Peringatan 22 tahun tsunami Aceh: ziarah kuburan massal dan harapan pesisir lestari','id','sosial','umum',[],
 ['Aceh'],
 'Warga Aceh memperingati 22 tahun bencana tsunami 26 Desember 2004 dengan ziarah ke kuburan massal, disertai refleksi tentang luka masa lalu dan upaya menjaga pesisir.',
 [a(K,'Peringatan 22 Tahun Tsunami Aceh, Luka Masa Lalu, dan Harapan Pesisir Lestari','https://regional.kompas.com/read/2026/12/26/180947578/peringatan-22-tahun-tsunami-aceh-luka-masa-lalu-dan-harapan-pesisir-lestari'),
  a(KU,'Foto: Ziarah Kuburan Massal, Mengenang 22 Tahun Tsunami Aceh',KUM+'magang-foto/foto-ziarah-kuburan-massal-mengenang-22-tahun-tsunami-aceh-28q7BcSrREO')])

topic('cpns','Pendaftaran CPNS 2026 berakhir 27 Desember; Kemenkes periksa media sosial pelamar','id','politik','umum',['politik'],
 ['CPNS','Kemenkes'],
 'Pendaftaran CPNS 2026 yang sempat diperpanjang ditutup pada 27 Desember, sementara Kementerian Kesehatan menjelaskan alasan memeriksa akun media sosial para pelamar.',
 [a(C,'Catat! Pendaftaran CPNS 2026 Ternyata Berakhir Besok 27 Desember',CNB+'news/20261226071556-4-797279/catat-pendaftaran-cpns-2026-ternyata-berakhir-besok-27-desember'),
  a(T,'Alasan Kemenkes Periksa Medsos Pelamar CPNS 2026',TMP+'politik/alasan-kemenkes-periksa-medsos-pelamar-cpns-2026-2312045')])

topic('cuaca','BMKG: 23 wilayah siaga hujan lebat, waspada cuaca ekstrem hingga malam Tahun Baru 2027','id','sosial','umum',[],
 ['BMKG'],
 'BMKG menetapkan status siaga hujan lebat di 23 wilayah dan mengingatkan potensi hujan lebat hingga malam pergantian tahun.',
 [a(C,'Peringatan Terbaru BMKG! 23 Wilayah RI Siaga Hujan Lebat',CNB+'news/20261226065321-4-797276/peringatan-terbaru-bmkg-23-wilayah-ri-siaga-hujan-lebat'),
  a(T,'Waspada Hujan Lebat Saat Malam Tahun Baru 2027',TMP+'lingkungan/hujan-lebat-malam-tahun-baru-2027-2311986')])

topic('irak','Kataib Hezbollah ancam pemerintah Irak, Baghdad perketat keamanan','world','geopolitik','politik',['politik'],
 ['Irak','Kataib Hezbollah'],
 'Kelompok bersenjata pro-Iran Kataib Hezbollah "mendeklarasikan perang" terhadap Perdana Menteri Irak dan memperingatkan warga menjauhi Kedutaan Besar AS, sehingga pemerintah memperketat keamanan di seluruh Baghdad.',
 [a(R,'Kataib Hezbollah \u2018Deklarasikan Perang\u2019 Terhadap Perdana Menteri Irak',REP+'tqnnll409/kataib-hezbollah-deklarasikan-perang-terhadap-perdana-menteri-irak'),
  a(AJ,'Iraq tightens security across Baghdad as Iran-backed fighters issue threats','https://www.aljazeera.com/news/2026/12/26/iraq-tightens-security-as-kataib-hezbollah-warns-people-to-avoid-us-embassy')])

radar = [
 {"o":"Bisnis Indonesia","t":"Update Harga BBM di Seluruh SPBU, Berlaku 26 Desember 2026","u":"https://ekonomi.bisnis.com/read/20261226/44/2032168/update-harga-bbm-di-seluruh-spbu-berlaku-26-desember-2026"},
 {"o":"Kontan","t":"PLN Teken 18 Kontrak Infrastruktur Listrik, Eksekusi RUPTL Mulai Diuji","u":"https://industri.kontan.co.id/news/pln-teken-18-kontrak-infrastruktur-listrik-eksekusi-ruptl-mulai-diuji"},
 {"o":"Antara","t":"PLN hemat Rp8,3 miliar per tahun usai operasikan SUTT dan GI Tambu","u":"https://www.antaranews.com/berita/5938184/pln-hemat-rp83-miliar-per-tahun-usai-operasikan-sutt-dan-gi-tambu"},
 {"o":"Kontan","t":"Virtus Ekspansi ke Bisnis Panel Surya, Bidik Pasar PLTS Komersial dan Industri","u":"https://industri.kontan.co.id/news/virtus-ekspansi-ke-bisnis-panel-surya-bidik-pasar-plts-komersial-dan-industri"},
 {"o":"Bloomberg","t":"China Plans Controls for Solar, Battery Output Capacity in 2027","u":"https://www.bloomberg.com/news/articles/2026-12-26/china-plans-controls-for-solar-battery-output-capacity-in-2027"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 26 Desember 2026" dan "Sabtu (26/12/2026)")'
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik ("berita 26 Desember 2026" dan "Sabtu (26/12/2026)")'
NAS = '; ditambah pencarian "nasional Sabtu 26 Desember 2026" (sebagian besar artikel kalender lama dan diabaikan)'
vias = {
 'antara':(FETCH+NAS+'; ID artikel sebelum 5938150 (25 Des atau tanggal tidak pasti) diabaikan',False,False),
 'detik':(FETCH+NAS+'; artikel kalender, jadwal salat, renungan dan prakiraan cuaca serta ID sebelum d-8814000 diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261226 diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel sebelum 8360200 (25 Des) dan artikel kalender diabaikan',False,False),
 'kumparan':(FETCH+'; hanya artikel ber-ID 28q (26 Des) yang dipakai',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261226 diabaikan',False,False),
 'katadata':(FETCH+'; waktu terbit dibaca dari ID artikel, artikel kalender dan peringatan cuaca otomatis databoks diabaikan',False,False),
 'republika':(FETCH+'; hanya artikel ber-ID tqn/tqo (26 Des) yang dipakai',False,False),
 'kompas':(SRCH+NAS+'; URL bertanggal sebelum 2026/12/26 dan artikel kalender diabaikan',False,False),
 'tempo':(SRCH+'; artikel ber-ID sebelum 2311950 dan halaman edisi/tag diabaikan',False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat; artikel yang tanggalnya tidak pasti diabaikan sehingga tidak ada judul yang dipakai',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai hanya bila judul jelas merujuk 26 Des atau untuk radar; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261226 diabaikan',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti pencarian khusus situs "news December 26 2026" (URL bertanggal 2026/12/26)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs "news December 26 2026"; hanya URL bertanggal 2026-12-26 yang dipakai',False,False),
 'nikkei':('Satu pencarian khusus situs "news December 26 2026"; judul tanpa tanggal di URL sehingga tidak ada yang dipakai',False,False),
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
NOTRADE = 'Tidak ada perdagangan baru pada 25 Des (libur Natal) dan 26 Des (Sabtu), sehingga angka ini tetap angka penutupan terakhir. '
metrics=[
 {"label":"Rupiah spot","value":"Rp18.430","unit":"/US$","change":"menguat","dir":"up","note":NOTRADE+"Penutupan Kamis 24 Des menurut judul berita Kontan (\"Rupiah Ditutup Menguat ke Rp 18.430 per Dolar AS\"); persentase perubahan tidak tercantum di judul dan isi halaman tidak dapat dibuka pada run ini","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-menguat-ke-rp-18430-per-dolar-as-kamis-2412-ini-gerak-valas-asia"},
 {"label":"IHSG","value":"5.189,2","unit":"","change":"+0,05%","dir":"up","note":"Penutupan Rabu 23 Des (CNBC Indonesia), hari bursa terakhir sebelum libur Natal; BEI libur 24–25 Des dan 26 Des jatuh pada hari Sabtu, sehingga belum ada penutupan baru","src":"https://www.cnbcindonesia.com/market/20261223154810-17-796852/mau-libur-natal-ihsg-ditutup-menguat-005-ke-level-51892"},
 {"label":"Brent","value":"US$90,34","unit":"/barel","change":"turun","dir":"down","note":NOTRADE+"Angka dari judul berita Kontan \"Harga Minyak Dunia Kembali Turun Kamis (24/12), Brent ke US$ 90,34 per Barel\"; pencarian di Kontan, CNBC Indonesia dan Bisnis tidak menemukan angka penutupan yang lebih baru","src":"https://internasional.kontan.co.id/news/harga-minyak-dunia-kembali-turun-kamis-2412-brent-ke-us-9034-per-barel"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia; tidak ada RDG dalam jendela ini (akhir pekan libur Natal) dan tidak ditemukan berita perubahan BI-Rate sesudahnya","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian "berita 26 Desember 2026" + 11 pencarian "Sabtu (26/12/2026)" yang berhasil (3 pencarian Reuters/AP/BBC ditolak) + 3 pencarian "nasional Sabtu 26 Desember 2026" + 2 pencarian tambahan "Sabtu (26/12/2026)" (Katadata, Tirto) + 1 pencarian data pasar; masing-masing 10 judul
headlinesRead = 33*10
dropped = ['Kasus narkoba 1.090 di Jakarta Pusat sepanjang 2026 — hanya Antara',
           '5 pilot dan pramugari di Soekarno-Hatta positif narkoba — hanya Kumparan',
           'Gempa M 5,6 di perairan Tolitoli dan 4 penambang emas tewas tertimbun longsor di Tanah Laut — hanya Kompas',
           'Wabah campak, 2 bank tutup, dan izin kembang api malam Tahun Baru di Jakarta — hanya CNBC Indonesia',
           'Strategi Kemkomdigi persempit gerak bandar judi daring dan pernyataan SBY soal demokrasi — hanya Liputan6',
           'Revisi UU Peradilan Militer, IEU-CEPA, beban bunga utang negara, dan desakan Perpres guru PPPK — hanya Tempo',
           'Pemulihan Wamena pascakerusuhan — Republika; versi Kontan tidak bertanggal jelas',
           'Cina peringatkan kekacauan rantai pasok akibat pengetatan ekspor cip AS — hanya Bisnis (artikel Bloomberg terkait bertanggal 24 Des)',
           'Pengeboman di Damaskus dan kebakaran hutan di Selandia Baru — hanya Antara',
           'Boko Haram tewaskan 56 tentara Chad, pelanggaran wilayah udara Polandia–Finlandia, evakuasi banjir El Nino di Paraguay — hanya Al Jazeera (artikel CNBC Indonesia soal Paraguay terbit 25 Des)']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.')
new=dict(old)
new.update({
 "updated":"2026-12-27T06:20:00+07:00",
 "updatedLabel":"Minggu, 27 Desember 2026 · 06.20 WIB",
 "window":"Jendela berita: 26 Des 2026 00.00 – 27 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-26T00:00:00+07:00","end":"2026-12-27T05:30:00+07:00","researched":"27 Desember 2026, 05.23–06.20 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
