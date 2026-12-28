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

# Artikel yang dipakai di lebih dari satu topik (judul jelas membahas keduanya)
WALLST = a(KT,'Wall Street Dibuka Turun Senin (28/12), Tertekan Isu Chip China & Serangan AS ke Kuba','https://investasi.kontan.co.id/news/wall-street-dibuka-turun-senin-2812-tertekan-isu-chip-china-serangan-as-ke-kuba')
MINYAK_KUBA = a(KT,'Harga Minyak Dunia Stabil, Pasar Abaikan Serangan AS ke Kuba dan Pantau Selat Hormuz','https://internasional.kontan.co.id/news/harga-minyak-dunia-stabil-pasar-abaikan-serangan-as-ke-kuba-dan-pantau-selat-hormuz')
VID_BAWANG_MINYAK = a(C,'Video: Waspada Lonjakan Harga Bawang - Harga Minyak Dunia Turun',CNB+'news/20261228162520-8-797816/video-waspada-lonjakan-harga-bawang--harga-minyak-dunia-turun')
RUPIAH_PRABOWO_K = a(K,'Rupiah Cetak Rekor Terlemah, Prabowo Optimistis Segera Menguat','https://money.kompas.com/read/2026/12/28/174838426/rupiah-cetak-rekor-terlemah-prabowo-optimistis-segera-menguat')

topic('kuba','Amerika Serikat melancarkan serangan udara ke Kuba; Havana menolak berunding di bawah tekanan dan memutus hubungan diplomatik, kecaman dunia meluas','world','geopolitik','politik',['politik','ekonomi'],
 ['Amerika Serikat','Donald Trump','Kuba','Miguel Diaz-Canel'],
 'Presiden Donald Trump mengumumkan serangan "presisi" AS terhadap sasaran militer di Kuba, termasuk galangan angkatan laut di Havana, dan mengancam serangan susulan bila perundingan gagal. Presiden Miguel Diaz-Canel membantah ada pembicaraan dan memperingatkan risiko perang, Kuba memutus hubungan diplomatik dengan AS, sementara kecaman internasional, gangguan penerbangan, dan penguatan dolar mengikuti.',
 [a(A,'Kuba ajak warganya di luar negeri suarakan perdamaian pascaserangan AS',ANT+'5940368/kuba-ajak-warganya-di-luar-negeri-suarakan-perdamaian-pascaserangan-as'),
  a(KT,'AS Luncurkan Serangan ke Kuba, Krisis Energi dan Tekanan Ekonomi Membayangi','https://internasional.kontan.co.id/news/as-luncurkan-serangan-ke-kuba-krisis-energi-dan-tekanan-ekonomi-membayangi'),
  WALLST, MINYAK_KUBA,
  a(C,'11 Update AS Bom Kuba: Respons Rusia & Komunis Dunia ke Dolar Perkasa',CNB+'news/20261228170618-4-797846/11-update-as-bom-kuba-respons-rusia-komunis-dunia-ke-dolar-perkasa'),
  a(TI,'Update Serangan AS ke Kuba: Langkah Trump Tuai Kecaman Dunia','https://tirto.id/update-serangan-as-ke-kuba-trump-tuai-kecaman-dunia-ifaW'),
  a(TI,'Serangan AS ke Kuba Hari Ini: Apa Saja Fakta yang Diketahui?','https://tirto.id/serangan-as-ke-kuba-apa-saja-fakta-yang-diketahui-ifbc'),
  a(T,'Trump Umumkan Serangan "Presisi" terhadap Kuba, Ancam Agresi Susulan','https://www.tempo.co/internasional/dw/trump-umumkan-serangan-presisi-terhadap-kuba-ancam-agresi-susulan-12812'),
  a(T,'Amerika Serikat Umumkan Serangan terhadap Kuba','https://www.tempo.co/internasional/amerika-serikat-umumkan-serangan-terhadap-kuba-2312354'),
  a(CN,'Ini Target Serangan AS di Kuba',CNI+'internasional/20261228161443-134-1443710/ini-target-serangan-as-di-kuba'),
  a(KU,'Serangan AS ke Kuba Ganggu Penerbangan, Maskapai Alihkan hingga Batalkan Rute',KUM+'fadjar-hadi/serangan-as-ke-kuba-ganggu-penerbangan-maskapai-alihkan-hingga-batalkan-rute-28r4UErtBae'),
  a(AJ,'US strikes Cuba live: Diaz-Canel says no talks with US under \u2018coercion\u2019',AJN+'liveblog/2026/12/28/live-trump-says-us-launched-strike-against-cuba'),
  a(AJ,'US launches strike on Cuba: What we know',AJN+'2026/12/28/us-launches-strike-on-cuba-what-we-know'),
  a(AJ,'US launches military strike against Cuba',AJN+'2026/12/28/trump-says-us-launched-strike-against-cuba'),
  a(AJ,'US strikes Cuba: The Caribbean island explained in maps and charts',AJN+'2026/12/28/us-strikes-cuba-the-caribbean-island-explained-in-maps-and-charts'),
  a(AJ,'From the Bay of Pigs to Havana air strikes: A timeline of US-Cuba tensions',AJN+'2026/12/28/from-the-bay-of-pigs-to-havana-air-strikes-a-timeline-of-us-cuba-tensions'),
  a(AJ,'Experts say US strike on Cuba violates domestic and international law',AJN+'2026/12/28/experts-say-us-strike-on-cuba-violates-domestic-and-international-law'),
  a(BL,'US Strikes Cuba With Trump Warning of More Attacks If Talks Fail',BLN+'2026-12-28/trump-says-us-launched-precision-strike-against-sites-in-cuba'),
  a(BL,'US Attack on Cuba: What\u2019s Behind Trump\u2019s Decision',BLN+'2026-12-28/us-attack-on-cuba-what-s-behind-trump-s-decision'),
  a(BL,'Cuba Cuts Diplomatic Ties With US After Airstrike on Havana Naval Yard',BLN+'2026-12-28/cuba-severs-diplomatic-ties-with-us-after-airstrike-on-havana'),
  a(BL,'Cuban President Denies US Talks, Warns of War After Drone Strike in Havana',BLN+'2026-12-28/cuban-president-denies-us-talks-warns-of-being-dragged-into-war'),
  a(BL,'Cuba\u2019s UN Ambassador Denies Trump\u2019s Claim of Pre-Strike Talks',BLN+'2026-12-28/cuba-s-un-ambassador-denies-trump-s-claim-of-pre-strike-talks'),
  a(BL,'Sheinbaum, AMLO Risk Trump Feud by Standing With Cuba',BLN+'2026-12-28/sheinbaum-amlo-risk-trump-feud-by-standing-with-cuba'),
  a(BL,'Dollar Jumps, EM Assets Dip as Cuba Strike Boosts Haven Bets',BLN+'2026-12-28/dollar-extends-gain-as-us-strike-on-cuba-triggers-haven-demand'),
  a(BL,'Trump\u2019s Cuba Strike Was a Minor Success Raising Major Risks','https://www.bloomberg.com/opinion/articles/2026-12-28/trump-s-cuba-strike-was-a-minor-success-raising-major-risks'),
  a(NK,'US strikes Cuba, Trump says, targeting military facilities',NKA+'spotlight/trump-administration/us-strikes-cuba-trump-says-targeting-military-facilities'),
  a(NK,'US hits military targets in Cuba, says Trump',NKA+'politics/international-relations/us-hits-military-targets-in-cuba-says-trump'),
  a(NK,'US military launches precision strike against Cuba, Trump says',NKA+'politics/international-relations/us-military-launches-precision-strike-against-cuba-trump-says')])

topic('rupiah','Rupiah spot ditutup Rp18.457 per dolar AS pada 28 Desember, terlemah sepanjang sejarah; Prabowo optimistis segera menguat','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','Bank Indonesia','Prabowo Subianto'],
 'Pada hari perdagangan pertama usai libur Natal, rupiah spot ditutup di Rp18.457 per dolar AS, rekor terlemah sepanjang masa, seiring mata uang Asia lain tertekan dolar yang menguat. Presiden Prabowo menyatakan optimistis rupiah segera pulih, sementara ekonom menilai kenaikan BI-Rate belum cukup meredam pelemahan dan analis memperkirakan tekanan berlanjut hingga awal 2027.',
 [RUPIAH_PRABOWO_K,
  a(KT,'Rupiah Spot Ditutup di Rp 18.457 per Dolar AS Senin (28/12), Terlemah Sepanjang Masa','https://investasi.kontan.co.id/news/rupiah-spot-ditutup-di-rp-18457-per-dolar-as-senin-2812-terlemah-sepanjang-masa'),
  a(KT,'Rupiah Tembus Rekor Terlemah, Prabowo Optimistis Segera Pulih','https://nasional.kontan.co.id/news/rupiah-tembus-rekor-terlemah-prabowo-optimistis-segera-pulih'),
  a(KT,'Rupiah Catat Rekor Terlemah Rp 18.457 Senin (28/12), Berpotensi Uji Level Rp 18.700','https://investasi.kontan.co.id/news/rupiah-catat-rekor-terlemah-rp-18457-senin-2812-berpotensi-uji-level-rp-18700'),
  a(KT,'Rupiah Makin Sulit Menguat, Ini Proyeksi Kurs untuk Perdagangan Selasa (29/12)','https://investasi.kontan.co.id/news/rupiah-makin-sulit-menguat-ini-proyeksi-kurs-untuk-perdagangan-selasa-2912'),
  a(KT,'Rupiah Terus Melemah, Prabowo Yakin Segera Rebound','https://nasional.kontan.co.id/news/rupiah-terus-melemah-prabowo-yakin-segera-rebound'),
  a(CN,'Rupiah Merosot ke Rp18.457 per Dolar AS, Terlemah Sepanjang Sejarah',CNI+'ekonomi/20261228155635-78-1443702/rupiah-merosot-ke-rp18457-per-dolar-as-terlemah-sepanjang-sejarah'),
  a(C,'Rupiah Ditutup ke Posisi Rp18.435 per Dolar AS',CNB+'market/20261228144939-17-797768/rupiah-ditutup-ke-posisi-rp18435-per-dolar-as'),
  a(C,'Video; Jelang Tutup Tahun 2026, Rupiah Masih Terjebak di Rp 18.400/USD',CNB+'market/20261228113721-19-797666/video-jelang-tutup-tahun-2026-rupiah-masih-terjebak-di-rp-18400-usd'),
  a(C,'Asia Babak Belur Usai Natal: Rupiah, Won- Yen Tumbang, Ringgit Perkasa',CNB+'research/20261228095839-128-797627/asia-babak-belur-usai-natal-rupiah-won-yen-tumbang-ringgit-perkasa'),
  a(L,'Rupiah Dibuka Melemah, Akhir Tahun Bisa Tembus 18.500 per Dolar AS',L6+'bisnis/read/8361005/rupiah-dibuka-melemah-akhir-tahun-bisa-tembus-18500-per-dolar-as'),
  a(TI,'Kurs Rupiah Hari Ini: Diproyeksikan Melemah Menuju Akhir Tahun','https://tirto.id/kurs-rupiah-hari-ini-28-desember-2026-diproyeksikan-melemah-menuju-akhir-tahun-ie9Q'),
  a(R,'Kenaikan BI Rate Belum Mampu Redam Pelemahan Rupiah? Ini Analisis Ekonom','https://ekonomi.republika.co.id/berita/tqricd490/kenaikan-bi-rate-belum-mampu-redam-pelemahan-rupiah-ini-analisis-ekonom'),
  a(B,'Nilai Tukar Rupiah terhadap Dolar AS Hari Ini, Senin 28 Desember 2026','https://market.bisnis.com/read/20261228/93/2032375/nilai-tukar-rupiah-terhadap-dolar-as-hari-ini-senin-28-desember-2026')])

topic('ihsg','IHSG awali pekan terakhir 2026 melemah 0,30% ke 5.173,86 usai libur Natal, meski asing mencatat beli bersih','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI'],
 'Bursa kembali dibuka setelah libur Natal; IHSG sempat menguat di awal sesi namun ditutup melemah 0,30% ke 5.173,86, dengan saham emiten komoditas dan energi di zona merah. Investor asing tetap mencatat beli bersih sekitar Rp593 miliar, dan analis menilai tekanan masih berlanjut menjelang tutup tahun.',
 [a(C,'IHSG Dibuka Menguat 0,13% ke Level 5.196,20 usai Libur Natal',CNB+'market/20261228084441-17-797584/ihsg-dibuka-menguat-013-ke-level-519620-usai-libur-natal'),
  a(C,'IHSG Sesi I Ditutup Melemah Tipis 0,07% ke 5.185,5',CNB+'market/20261228120517-17-797689/ihsg-sesi-i-ditutup-melemah-tipis-007-ke-51855'),
  a(C,'Awal Pekan, IHSG Ditutup Melemah 0,30% ke Level 5.173,86',CNB+'market/20261228154949-17-797806/awal-pekan-ihsg-ditutup-melemah-030-ke-level-517386'),
  a(C,'IHSG Loyo di Sesi I, Asing Malah Serok 10 Saham Ini',CNB+'market/20261228130807-17-797723/ihsg-loyo-di-sesi-i-asing-malah-serok-10-saham-ini'),
  a(C,'10 Saham Ini Banyak di Lepas Asing selama Sesi I',CNB+'market/20261228134637-17-797736/10-saham-ini-banyak-di-lepas-asing-selama-sesi-i'),
  a(B,'IHSG Ditutup Turun ke 5.173, Saham BBCA, ISAT hingga MAPI Tancap Gas','https://market.bisnis.com/read/20261228/7/2032523/ihsg-ditutup-turun-ke-5173-saham-bbca-isat-hingga-mapi-tancap-gas'),
  a(B,'Indeks Bisnis-27 Ditutup Loyo, Saham Emiten Komoditas\u2013Energi di Zona Merah','https://market.bisnis.com/read/20261228/7/2032535/indeks-bisnis-27-ditutup-loyo-saham-emiten-komoditas-energi-di-zona-merah'),
  a(KT,'IHSG Turun ke 5.173 Hari Ini (28/12), Ada Net Buy Asing Rp 593 Miliar','https://pusatdata.kontan.co.id/news/ihsg-turun-ke-5173-hari-ini-2812-ada-net-buy-asing-rp-593-miliar'),
  a(KT,'IHSG Masih Tertekan Jelang Akhir Tahun, Simak Sentimen dan Proyeksi Selasa (29/12)','https://investasi.kontan.co.id/news/ihsg-masih-tertekan-jelang-akhir-tahun-simak-sentimen-dan-proyeksi-selasa-2912'),
  a(KT,'Usai Libur Natal, Bursa Saham Kembali Dibuka Hari ini, Cek Jadwal Resmi BI','https://investasi.kontan.co.id/news/usai-libur-natal-bursa-saham-kembali-dibuka-hari-ini-cek-jadwal-resmi-bi'),
  a(CN,'IHSG Diramal Lesu Mengawali Pekan Terakhir 2026',CNI+'ekonomi/20261228063047-92-1443463/ihsg-diramal-lesu-mengawali-pekan-terakhir-2026'),
  a(CN,'IHSG Melemah ke 5.173 Awali Pekan Terakhir 2026',CNI+'ekonomi/20261228161217-92-1443708/ihsg-melemah-ke-5173-awali-pekan-terakhir-2026'),
  a(L,'IHSG Hari Ini Merosot ke 5.173, Transaksi Harian Saham Rp 6,8 Triliun',L6+'bisnis/read/8361230/ihsg-hari-ini-merosot-ke-5173-transaksi-harian-saham-rp-68-triliun'),
  a(KU,'IHSG Akhir Tahun Diproyeksi Menguat ke 5.286-5.365',KUM+'abdul-latif1510127292540/ihsg-akhir-tahun-diproyeksi-menguat-ke-5-286-5-365-28qksfFNZW9')])

topic('papua','Prabowo berkunjung ke Papua: resmikan RSUP Jayapura, soroti potensi sagu dan janjikan pembangunan besar-besaran','id','politik','politik',['politik','ekonomi'],
 ['Prabowo Subianto','Bahlil Lahadalia','Ribka Haluk','Papua'],
 'Presiden Prabowo tiba di Jayapura didampingi sejumlah menteri, antara lain Bahlil Lahadalia, untuk meresmikan Rumah Sakit Umum Pusat Jayapura yang disebutnya setara rumah sakit di Jawa. Dalam kunjungan itu ia menyoroti potensi sekitar 4 juta hektare sagu, rencana pabrik sagu, dan tekad membangun Papua secara besar-besaran dalam dua sampai tiga tahun.',
 [a(C,'Prabowo Resmikan RSUP Jayapura: Kualitasnya Sama dengan RS di Jawa',CNB+'news/20261228154247-4-797792/prabowo-resmikan-rsup-jayapura-kualitasnya-sama-dengan-rs-di-jawa'),
  a(L,'Wamendagri Ribka Haluk Dampingi Prabowo Resmikan RSUP Jayapura','https://berita.liputan6.com/peristiwa/read/8361358/wamendagri-ribka-haluk-dampingi-prabowo-resmikan-rsup-jayapura'),
  a(L,'Prabowo Soroti Potensi 4 Juta Hektare Sagu di Papua',L6+'news/read/8361262/prabowo-soroti-potensi-4-juta-hektare-sagu-di-papua'),
  a(K,'Presiden Prabowo Dikabarkan Kunjungi Jayapura Hari Ini, Kodam Cenderawasih: Masih Incognito','https://regional.kompas.com/read/2026/12/28/100843578/presiden-prabowo-dikabarkan-kunjungi-jayapura-hari-ini-kodam-cenderawasih'),
  a(K,'Prabowo Tiba di Papua, Didampingi Bahlil hingga Natalius Pigai','https://nasional.kompas.com/read/2026/12/28/13585041/prabowo-tiba-di-papua-didampingi-bahlil-hingga-natalius-pigai'),
  a(CN,'Prabowo Tiba di Papua, Bakal Resmikan Rumah Sakit',CNI+'nasional/20261228135429-20-1443633/prabowo-tiba-di-papua-bakal-resmikan-rumah-sakit'),
  a(KD,'Prabowo Resmikan Rumah Sakit Umum Pusat Jayapura','https://katadata.co.id/berita/nasional/6b323abc14b80/prabowo-resmikan-rumah-sakit-umum-pusat-jayapura'),
  a(B,'Presiden Prabowo Subianto Tiba di Papua Hari Ini, Ditemani Bahlil-BGS','https://kabar24.bisnis.com/read/20261228/15/2032484/presiden-prabowo-subianto-tiba-di-papua-hari-ini-ditemani-bahlil-bgs'),
  a(KU,'Wamendagri Ribka Haluk Dampingi Presiden Prabowo Resmikan RSUP Jayapura',KUM+'tim-kumparan/wamendagri-ribka-haluk-dampingi-presiden-prabowo-resmikan-rsup-jayapura-28qzqKSxj3w'),
  a(R,'Presiden Prabowo Tiba di Papua','https://news.republika.co.id/berita/tqqv5i393/presiden-prabowo-tiba-di-papua'),
  a(R,'Wapres Amran: Presiden Siapkan Anggaran Pembangunan 10 Pabrik Sagu di Papua','https://news.republika.co.id/berita/tqs0y2484/wapres-amran-presiden-siapkan-anggaran-pembangunan-10-pabrik-sagu-di-papua'),
  a(A,'Prabowo bertekad bangun besar-besaran di Papua dalam 2 hingga 3 tahun','https://kaltara.antaranews.com/berita/526820/prabowo-bertekad-bangun-besar-besaran-di-papua-dalam-2-hingga-3-tahun')])

topic('silva','Sidang lanjutan kasus kematian siswi Silva di PN Surabaya: Dasco, Raffi Ahmad, dan Hotman Paris hadir, sidang masih tertutup','id','hukum','umum',['politik'],
 ['Silva','PN Surabaya','Sufmi Dasco Ahmad','Raffi Ahmad','Hotman Paris'],
 'Sidang ketiga kasus perundungan dan kematian siswi SMAN 7 Malang, Silva, di Pengadilan Negeri Surabaya menarik perhatian karena kehadiran Wakil Ketua DPR Sufmi Dasco Ahmad, Raffi Ahmad, dan pengacara Hotman Paris. Sidang masih digelar tertutup dengan enam korban perundungan lain sebagai saksi; Hotman mengkritik dakwaan jaksa, sementara spanduk tuntutan hukuman mati mewarnai halaman pengadilan.',
 [a(K,'Raffi Ahmad Masuk Sidang Tertutup Kasus Silva, PN Surabaya Beri Penjelasan','https://surabaya.kompas.com/read/2026/12/28/180057178/raffi-ahmad-masuk-sidang-tertutup-kasus-silva-pn-surabaya-beri-penjelasan'),
  a(K,'Wakil Ketua DPR Dasco Sambangi PN Surabaya Tempat Sidang Kasus Kematian Silva','https://surabaya.kompas.com/read/2026/12/28/141746278/wakil-ketua-dpr-dasco-sambangi-pn-surabaya-tempat-sidang-kasus-kematian'),
  a(B,'Sidang Kasus Silva Bergulir Kembali, 6 Korban Perundungan Lain Jadi Saksi','https://surabaya.bisnis.com/read/20261228/531/2032434/sidang-kasus-silva-bergulir-kembali-6-korban-perundungan-lain-jadi-saksi'),
  a(B,'Raffi Ahmad dan Hotman Paris Hadiri Sidang Lanjutan Kasus Perundungan dan Pembunuhan Siswi SMAN 7 Malang','https://foto.bisnis.com/view/20261228/2032561/raffi-ahmad-dan-hotman-paris-hadiri-sidang-lanjutan-kasus-perundungan-dan-pembunuhan-siswi-sman-7-malang'),
  a(B,'Hotman Paris Kritik Dakwaan Jaksa dalam Persidangan Kasus Kematian Silva','https://surabaya.bisnis.com/read/20261228/531/2032517/hotman-paris-kritik-dakwaan-jaksa-dalam-persidangan-kasus-kematian-silva'),
  a(D,'Spanduk #HUKUMMATICHELSEA Warnai Sidang Pembunuhan Silva di PN Surabaya','https://www.detik.com/jatim/berita/d-8816735/spanduk-hukummatichelsea-warnai-sidang-pembunuhan-silva-di-pn-surabaya'),
  a(D,'Sidang Ketiga Pembunuhan Silva Masih Tertutup, Ibunda Harap Terbuka','https://www.detik.com/jatim/hukum-dan-kriminal/d-8816220/sidang-ketiga-pembunuhan-silva-masih-tertutup-ibunda-harap-terbuka'),
  a(KD,'Dasco hingga Raffi Ahmad Hadir di Sidang Kasus Pembunuhan Silva','https://katadata.co.id/berita/nasional/6b31fd2132de0/dasco-hingga-raffi-ahmad-hadir-di-sidang-kasus-pembunuhan-silva'),
  a(L,'Dasco Pantau Langsung Sidang Kematian Silva di PN Surabaya',L6+'news/read/8361232/dasco-pantau-langsung-sidang-kematian-silva-di-pn-surabaya')])

topic('chipchina','Trump menolak meneken UU pembatasan ekspor cip AI ke China tetapi membiarkannya berlaku; pasar khawatir balasan Beijing','world','teknologi','ekonomi',['ekonomi','politik'],
 ['Donald Trump','Amerika Serikat','China','Kongres AS'],
 'Trump menyatakan tidak akan menandatangani undang-undang Kongres yang membatasi penjualan cip AI ke China, namun membiarkannya menjadi undang-undang tanpa tanda tangan. Kekhawatiran balasan China ikut menekan Wall Street, harga kedelai dan biji-bijian, serta bitcoin.',
 [a(B,'Trump Tolak Teken UU Pembatasan Ekspor Cip AI ke Cina','https://ekonomi.bisnis.com/read/20261228/620/2032397/trump-tolak-teken-uu-pembatasan-ekspor-cip-ai-ke-cina'),
  WALLST,
  a(AJ,'Trump refuses to sign US Congress\u2019s effort to restrict chip sales to China',AJN+'2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china'),
  a(NK,'Trump says he\'ll let export control bill become law without his signature',NKA+'politics/international-relations/us-china-tensions/trump-says-he-ll-let-export-control-bill-become-law-without-his-signature'),
  a(BL,'Soybeans, Grains Tumble as US Chip Curbs Risk China Retaliation',BLN+'2026-12-28/soybeans-grains-tumble-as-us-chip-curbs-risk-china-retaliation'),
  a(BL,'Bitcoin Stalls Below $50,000 as Geopolitical Tensions Escalate',BLN+'2026-12-28/bitcoin-btc-50-000-china-chip-curbs-dent-appetite-cryptocurrency')])

topic('lrt','Stasiun LRT Jakarta Matraman dan Proklamasi resmi beroperasi, rute Kelapa Gading\u2013Manggarai tuntas','id','sosial','umum',['ekonomi'],
 ['LRT Jakarta','Pramono Anung','Kemenhub'],
 'Gubernur Jakarta Pramono Anung bersama Menteri Perhubungan meresmikan operasional Stasiun LRT Matraman dan Proklamasi pada 28 Desember, sehingga 11 stasiun lintas Kelapa Gading\u2013Manggarai kini beroperasi penuh.',
 [a(K,'Stasiun LRT Matraman dan Proklamasi Resmi Beroperasi, Rute Kelapa Gading-Manggarai Tuntas','https://megapolitan.kompas.com/read/2026/12/28/11315651/stasiun-lrt-matraman-dan-proklamasi-resmi-beroperasi-rute-kelapa-gading'),
  a(B,'Stasiun LRT Proklamasi dan Matraman Resmi Beroperasi, Ini Target Berikutnya','https://ekonomi.bisnis.com/read/20261228/98/2032447/stasiun-lrt-proklamasi-dan-matraman-resmi-beroperasi-ini-target-berikutnya'),
  a(CN,'Stasiun LRT Jakarta Proklamasi dan Matraman Resmi Beroperasi',CNI+'nasional/20261228105124-20-1443537/stasiun-lrt-jakarta-proklamasi-dan-matraman-resmi-beroperasi'),
  a(C,'Pramono dan Menhub Resmi Operasikan Stasiun LRT Matraman & Proklamasi',CNB+'news/20261228105240-4-797651/pramono-dan-menhub-resmi-operasikan-stasiun-lrt-matraman-proklamasi'),
  a(T,'11 Stasiun LRT Jakarta Resmi Beroperasi Penuh','https://www.tempo.co/foto/arsip/11-stasiun-lrt-jakarta-resmi-beroperasi-penuh-2312396')])

topic('karettengsin','Kebakaran lapak rongsokan dan rumah warga di Karet Tengsin, Jakarta Pusat: 75 bangunan hangus, 350 warga terdampak','id','sosial','umum',[],
 ['Damkar DKI','Jakarta Pusat'],
 'Kebakaran melanda lapak rongsokan dan permukiman di Karet Tengsin, Tanah Abang, Jakarta Pusat. Sebanyak 21 unit pemadam dikerahkan; sekitar 75 bangunan hangus dan 350 warga terdampak.',
 [a(K,'Kebakaran Melanda Lapak di Karet Tengsin Jakpus, 21 Unit Damkar Dikerahkan','https://megapolitan.kompas.com/read/2026/12/28/18062601/kebakaran-melanda-lapak-di-karet-tengsin-jakpus-21-unit-damkar-dikerahkan'),
  a(L,'Kebakaran Landa Lapak di Karet Tengsin, Asap Hitam Membumbung',L6+'news/read/8361288/kebakaran-landa-lapak-di-karet-tengsin-asap-hitam-membumbung'),
  a(L,'Ketegaran Feri di Balik Kebakaran Karet Tengsin',L6+'news/read/8361379/ketegaran-feri-di-balik-kebakaran-karet-tengsin'),
  a(KU,'Foto: Kobaran Api Hanguskan Lapak Rongsokan dan Rumah Warga di Karet Tengsin Jakarta',KUM+'kumparannews/foto-kobaran-api-hanguskan-lapak-rongsokan-dan-rumah-warga-di-karet-tengsin-jakarta-28qzo1i235l'),
  a(KU,'Kebakaran di Karet Tengsin Jakpus Hanguskan 75 Bangunan, 350 Warga Terdampak',KUM+'fadjar-hadi/kebakaran-di-karet-tengsin-jakpus-hanguskan-75-bangunan-350-warga-terdampak-28r2vbBZxWZ'),
  a(R,'Kebakaran Hanguskan Rumah dan Lapak Rongsokan di Tanah Abang','https://visual.republika.co.id/berita/tqrg78375/kebakaran-hanguskan-rumah-dan-lapak-rongsokan-di-tanah-abang')])

topic('emas','Harga emas Antam 28 Desember bertahan di sekitar Rp2,442 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam'],
 'Harga emas batangan Antam pada Senin 28 Desember tidak berubah dari hari sebelumnya, bertahan di kisaran Rp2,442 juta per gram.',
 [a(D,'Harga Emas Antam Terbaru 28 Desember 2026, Cek Semua Ukuran di Sini','https://www.detik.com/jatim/bisnis/d-8816448/harga-emas-antam-terbaru-28-desember-2026-cek-semua-ukuran-di-sini'),
  a(K,'Harga Emas Antam Hari Ini 28 Desember 2026, Cek Rincian Terbarunya','https://money.kompas.com/read/2026/12/28/085701526/harga-emas-antam-hari-ini-28-desember-2026-cek-rincian-terbarunya'),
  a(CN,'Harga Emas Antam Awet Bertengger di Level Rp2,442 Juta Hari Ini',CNI+'ekonomi/20261228093055-92-1443499/harga-emas-antam-awet-bertengger-di-level-rp2442-juta-hari-ini'),
  a(C,'Harga Emas Antam Logam Mulia Hari Ini Membatu, Buyback Jadi Berapa?',CNB+'research/20261228085959-128-797593/harga-emas-antam-logam-mulia-hari-ini-membatu-buyback-jadi-berapa')])

topic('bbmsubsidi','Harga BBM subsidi dan subsidi energi 2027 belum diputuskan; muncul usulan kenaikan bertahap Rp1.000 per liter','id','energi','energi',['energi','ekonomi'],
 ['Pertamina','Kemenkeu','Airlangga Hartarto','BBM subsidi'],
 'Pemerintah belum memutuskan harga BBM subsidi untuk 2027: Menko Airlangga menyebut belum ada keputusan, sementara Menteri Keuangan masih menghitung subsidi dan kompensasi energi berdasarkan harga minyak Indonesia (ICP). Di sisi lain muncul usulan agar harga BBM subsidi dinaikkan bertahap Rp1.000 per liter.',
 [a(A,'Menkeu masih hitung subsidi dan kompensasi energi 2027 sesuai ICP',ANT+'5940278/menkeu-masih-hitung-subsidi-dan-kompensasi-energi-2027-sesuai-icp'),
  a(T,'Airlangga: Belum Ada Keputusan soal Harga BBM Subsidi 2027','https://www.tempo.co/ekonomi/airlangga-belum-ada-keputusan-soal-harga-bbm-subsidi-2027-2312345'),
  a(C,'Ada Usul Harga BBM Subsidi Naik Bertahap Rp1.000 per Liter di 2027','https://cnbcindonesia.com/news/20261228083512-4-797581/ada-usul-harga-bbm-subsidi-naik-bertahap-rp1000-per-liter-di-2027')])

topic('danantara','Dewan Pengawas setujui rencana kerja dan anggaran Danantara 2027, wajib sisihkan cadangan modal 20% dari laba','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Danantara','Airlangga Hartarto'],
 'Menko Perekonomian Airlangga Hartarto menyampaikan Dewan Pengawas telah menyetujui rencana kerja dan anggaran tahunan (RKAT) Danantara untuk 2027, termasuk kewajiban membentuk cadangan modal sebesar 20% dari laba.',
 [a(A,'Airlangga: Dewan Pengawas setujui RKAT Danantara untuk tahun 2027',ANT+'5940164/airlangga-dewan-pengawas-setujui-rkat-danantara-untuk-tahun-2027'),
  a(A,'Airlangga sebut Dewan Pengawas setujui RKAT Danantara untuk tahun 2027','https://megapolitan.antaranews.com/berita/571943/airlangga-sebut-dewan-pengawas-setujui-rkat-danantara-untuk-tahun-2027'),
  a(B,'Rencana Kerja Danantara 2027 Disetujui, Harus Buat Cadangan Modal 20% dari Profit','https://ekonomi.bisnis.com/read/20261228/9/2032528/rencana-kerja-danantara-2027-disetujui-harus-buat-cadangan-modal-20-dari-profit'),
  a(T,'Danantara Bentuk Cadangan Modal 20 Persen dari Laba','https://www.tempo.co/ekonomi/danantara-bentuk-cadangan-modal-20-persen-dari-laba-2312357')])

topic('malaysia','Raja Malaysia mempertahankan pemerintahan Anwar Ibrahim hingga parlemen dibubarkan dan menyetujui perombakan kabinet','world','politik','politik',['politik'],
 ['Anwar Ibrahim','Raja Malaysia','Malaysia'],
 'Di tengah ketidakpastian dukungan politik, Raja Malaysia menyatakan pemerintahan Anwar Ibrahim tetap berjalan dan para menteri terus bekerja hingga parlemen dibubarkan, serta menyetujui perombakan kabinet.',
 [a(KT,'Anwar Ibrahim Akan Temui Raja Malaysia di Tengah Ketidakpastian Dukungan Politik','https://internasional.kontan.co.id/news/anwar-ibrahim-akan-temui-raja-malaysia-di-tengah-ketidakpastian-dukungan-politik'),
  a(KT,'Raja Malaysia: Menteri Bekerja, Pemerintahan Berjalan Hingga Parlemen Dibubarkan','https://internasional.kontan.co.id/news/raja-malaysia-menteri-bekerja-pemerintahan-berjalan-hingga-parlemen-dibubarkan'),
  a(KU,'Raja Malaysia Pertahankan Pemerintahan Anwar Ibrahim, Setujui Rombak Kabinet',KUM+'aulia-brillianti/raja-malaysia-pertahankan-pemerintahan-anwar-ibrahim-setujui-rombak-kabinet-28qt7L2oV9I'),
  a(NK,'Malaysia\'s king says Anwar government to stay until parliament dissolved',NKA+'politics/malaysia-s-king-says-anwar-government-to-stay-until-parliament-dissolved')])

topic('hasina','Sheikh Hasina gagal pulang ke Bangladesh setelah dua tahun di India; demo penolakan dan siaga keamanan','world','politik','politik',['politik'],
 ['Sheikh Hasina','Bangladesh','India'],
 'Mantan Perdana Menteri Bangladesh Sheikh Hasina mengaku dicegah pulang setelah sekitar dua tahun berada di India. Rencana kepulangannya memicu demonstrasi penolakan dan dinilai berpotensi memicu krisis politik.',
 [a(KU,'Sheikh Hasina Ngaku Dicegah Pulang ke Bangladesh Usai 2 Tahun di India',KUM+'aulia-brillianti/sheikh-hasina-ngaku-dicegah-pulang-ke-bangladesh-usai-2-tahun-di-india-28qzuQdJxsF'),
  a(KU,'Foto: Demo Tolak Kepulangan Sheikh Hasina di Bangladesh',KUM+'syawal-darisman/foto-demo-tolak-kepulangan-sheikh-hasina-di-bangladesh-28quQTQygtC'),
  a(T,'Kepulangan Sheikh Hasina Berpotensi Picu Krisis Politik di Bangladesh','https://www.tempo.co/internasional/dw/kepulangan-sheikh-hasina-berpotensi-picu-krisis-politik-di-bangladesh-12811'),
  a(NK,'Ousted ex-Bangladesh PM Hasina thwarted in attempted return to home country',NKA+'politics/bangladesh-turmoil/ousted-ex-bangladesh-pm-hasina-thwarted-in-attempted-return-to-home-country')])

topic('bts','Usai konser BTS di GBK: dampak ekonomi ditaksir Rp2,8 triliun, korban penipuan jastip tiket bertambah, Pemprov klaim modifikasi cuaca berhasil','id','hiburan','umum',['ekonomi'],
 ['BTS','GBK','Pramono Anung','Polda Metro Jaya'],
 'Konser BTS dua hari di GBK disebut menarik sekitar 180 ribu penonton dengan dampak ekonomi hingga Rp2,8 triliun. Polisi menyebut korban penipuan tiket bertambah menjadi 197 orang dengan modus jasa titip lewat Google Form dan WhatsApp, sementara Gubernur Pramono menilai operasi modifikasi cuaca berhasil mencegah hujan selama konser.',
 [a(CN,'Pramono Sebut OMC Berhasil Cegah Hujan saat Konser BTS',CNI+'nasional/20261228134536-20-1443629/pramono-sebut-omc-berhasil-cegah-hujan-saat-konser-bts'),
  a(KD,'Konser BTS Tarik 180 Ribu Penonton, Dampak Ekonomi hingga Rp 2,8 Triliun','https://katadata.co.id/berita/industri/6b32177381450/konser-bts-tarik-180-ribu-penonton-dampak-ekonomi-hingga-rp-2-8-triliun'),
  a(KD,'Modus Penipuan Jastip Tiket BTS via Google Form dan WhatsApp, Kerugian Miliaran','https://katadata.co.id/berita/nasional/6b31aa17ce337/modus-penipuan-jastip-tiket-bts-viagoogle-form-dan-whatsapp-kerugian-miliaran'),
  a(T,'Polisi: 197 Orang Jadi Korban Penipuan Tiket Konser BTS','https://www.tempo.co/hukum/polisi-197-orang-jadi-korban-penipuan-tiket-konser-bts-2312291')])

topic('maybank','Maybank Singapura dibobol peretas: 1.160 nasabah terdampak, dana sekitar Rp3,2 miliar raib','world','teknologi','ekonomi',['ekonomi'],
 ['Maybank','Singapura'],
 'Sistem Maybank di Singapura diretas sehingga dana nasabah senilai sekitar Rp3,2 miliar ditransfer secara ilegal; sekitar 1.160 nasabah dilaporkan terdampak.',
 [a(K,'Maybank Singapura Diretas, Dana Nasabah Rp 3,22 Miliar Raib','https://tekno.kompas.com/read/2026/12/28/13040047/maybank-singapura-diretas-dana-nasabah-rp-3-22-miliar-raib'),
  a(KT,'Bank Di Negeri Tetangga Diserang Hacker, 1.160 Nasabah Terdampak, Rp 3,2 Miliar Raib','https://internasional.kontan.co.id/news/bank-di-negeri-tetangga-diserang-hacker-1160-nasabah-terdampak-rp-32-miliar-raib'),
  a(KD,'Maybank Singapura Dibobol Hacker, Dana Nasabah Rp 3,2 Miliar Ditransfer Ilegal','https://katadata.co.id/digital/teknologi/6b320d3ef2dcd/maybank-singapura-dibobol-hacker-dana-nasabah-rp-3-2-miliar-ditransfer-ilegal')])

topic('arusbalik','Arus lalu lintas usai libur Natal kembali normal; 100 ribu kendaraan belum kembali ke Jakarta, para menteri pantau Bakauheni','id','sosial','umum',['ekonomi'],
 ['Korlantas Polri','Polri','Kemenhub','Nataru'],
 'Setelah puncak arus balik pada 27 Desember, Korlantas memperkirakan lalu lintas menuju Jakarta kembali normal pada Senin, dengan sekitar 100 ribu kendaraan disebut belum kembali ke ibu kota. Menhub, Menko Zulkifli Hasan, dan Mendag meninjau Pelabuhan Bakauheni untuk memastikan kelancaran penyeberangan.',
 [a(K,'Korlantas Polri Prediksi Arus Lalu Lintas Menuju Jakarta Berjalan Normal Hari Ini','https://nasional.kompas.com/read/2026/12/28/06430551/korlantas-polri-prediksi-arus-lalu-lintas-menuju-jakarta-berjalan-normal'),
  a(K,'Libur Natal Usai, Arus Lalin di Salatiga Kembali Normal','https://regional.kompas.com/read/2026/12/28/075557178/libur-natal-usai-arus-lalin-di-salatiga-kembali-normal'),
  a(L,'100 Ribu Kendaraan Belum Kembali ke Jakarta Usai Libur Natal',L6+'news/read/8361271/100-ribu-kendaraan-belum-kembali-ke-jakarta-usai-libur-natal'),
  a(A,'Menhub, Menko Zulhas hingga Mendag pastikan kelancaran di Bakauheni',ANT+'5940068/menhub-menko-zulhas-hingga-mendag-pastikan-kelancaran-di-bakauheni')])

topic('minyak','Harga minyak dunia stabil cenderung turun: pasar abaikan serangan AS ke Kuba, harapan dialog AS\u2013Iran redakan kekhawatiran pasokan','world','energi','energi',['energi','ekonomi'],
 ['Minyak Brent','Selat Hormuz','Iran','Amerika Serikat'],
 'Harga minyak dunia pada awal pekan bergerak stabil hingga melemah: pasar mengabaikan serangan AS ke Kuba dan lebih mencermati Selat Hormuz, sementara harapan dialog langsung AS\u2013Iran meredakan kekhawatiran gangguan pasokan.',
 [MINYAK_KUBA,
  a(KT,'Harga Minyak Dunia Turun, Harapan Dialog AS-Iran Redakan Kekhawatiran Pasokan','https://internasional.kontan.co.id/news/harga-minyak-dunia-turun-harapan-dialog-as-iran-redakan-kekhawatiran-pasokan'),
  a(KT,'Harga Minyak Melemah, Prospek Dialog AS-Iran Redakan Kekhawatiran Pasokan','https://investasi.kontan.co.id/news/harga-minyak-melemah-prospek-dialog-as-iran-redakan-kekhawatiran-pasokan'),
  VID_BAWANG_MINYAK])

topic('pangan','Harga pangan naik jelang Tahun Baru: BPS catat beras dan cabai naik, Mendagri ingatkan pemda batas lonjakan harga','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['BPS','Kemendagri','Pemda'],
 'Menjelang Tahun Baru 2027, BPS mencatat kenaikan harga beras dan cabai, sementara Mendagri mengingatkan pemerintah daerah agar menjaga lonjakan harga di bawah batas yang ditetapkan; harga bawang juga diwaspadai.',
 [a(C,'Mendagri Ingatkan Pemda Lonjakan Harga, Batasnya Cuma Boleh Segini!',CNB+'news/20261228114206-4-797683/mendagri-ingatkan-pemda-lonjakan-harga-batasnya-cuma-boleh-segini'),
  VID_BAWANG_MINYAK,
  a(B,'BPS Ungkap Harga Beras dan Cabai Naik Menjelang Tahun Baru 2027','https://ekonomi.bisnis.com/read/20261228/12/2032459/bps-ungkap-harga-beras-dan-cabai-naik-menjelang-tahun-baru-2027')])

topic('densus','Densus 88 catat 1.524 anak terpapar paham ekstremisme kekerasan dan 54 terduga teroris ditangkap sepanjang 2026','id','sosial','umum',['politik'],
 ['Densus 88','Polri'],
 'Dalam paparan akhir tahun, Densus 88 Antiteror Polri mencatat 1.524 anak terpapar paham ekstremisme kekerasan, 34 di antaranya menunjukkan indikasi niat kekerasan, serta 54 terduga teroris ditangkap sepanjang 2026.',
 [a(TI,'Densus 88 Catat 1.524 Anak Terpapar Paham Ekstremisme Kekerasan','https://tirto.id/densus-88-catat-1524-anak-terpapar-paham-ekstremisme-kekerasan-ifaV'),
  a(TI,'Densus 88 Polri Tangkap 54 Terduga Teroris Sepanjang 2026','https://tirto.id/densus-88-polri-tangkap-54-terduga-teroris-sepanjang-2026-ifaN'),
  a(D,'Densus 88: 1.524 Anak Terpapar Ekstremisme, 34 Indikasi Niat Kekerasan','https://news.detik.com/berita/d-8817191/densus-88-1-524-anak-terpapar-ekstremisme-34-indikasi-niat-kekerasan')])

topic('pmi','Modus baru keberangkatan pekerja migran ilegal terungkap; Turki dan Portugal jadi sasaran baru','id','sosial','umum',['politik'],
 ['KP2MI','Pekerja migran'],
 'Kementerian Pelindungan Pekerja Migran mengungkap modus baru perekrutan dan keberangkatan calon pekerja migran ilegal, dengan 3.411 keberangkatan dicegah sepanjang 2026; Turki dan Portugal disebut menjadi tujuan baru.',
 [a(L,'Terungkap Modus Keberangkatan Calon Pekerja Migran Ilegal','https://berita.liputan6.com/peristiwa/read/8361240/terungkap-modus-keberangkatan-calon-pekerja-migran-ilegal'),
  a(L,'Turki dan Portugal Jadi Sasaran Baru Pekerja Migran Indonesia',L6+'news/read/8361304/turki-dan-portugal-jadi-sasaran-baru-pekerja-migran-indonesia'),
  a(KU,'P2MI Cegah 3.411 Keberangkatan Ilegal Pekerja Migran Sepanjang 2026, Ungkap Modus Baru Perekrutan',KUM+'zahit-arofat/p2mi-cegah-3-411-keberangkatan-ilegal-pekerja-migran-sepanjang-2026-ungkap-modus-baru-perekrutan-28qsuBoW1DF')])

topic('cuaca','BMKG dan BNPB peringatkan potensi hujan lebat di belasan provinsi','id','sosial','umum',[],
 ['BMKG','BNPB'],
 'BMKG mengeluarkan peringatan dini hujan lebat disertai petir di sejumlah wilayah, dan BNPB memperingatkan 14 provinsi berpotensi hujan lebat pada Selasa 29 Desember.',
 [a(CN,'Waspada Hujan Lebat Hari Ini, Cek Daftar Wilayahnya',CNI+'teknologi/20261228072505-641-1443473/bmkg-peringatkan-potensi-hujan-lebat-di-13-wilayah-hari-ini'),
  a(CN,'Peringatan BNPB: 14 Provinsi Potensi Hujan Lebat Selasa Esok',CNI+'nasional/20261228174144-20-1443788/peringatan-bnpb-14-provinsi-potensi-hujan-lebat-selasa-esok'),
  a(KD,'Pagi Ini Papua Berpotensi Hujan Lebat Disertai Petir, BMKG Terbitkan Peringatan Dini, Mulai Pukul 09.35 WIB','https://databoks.katadata.co.id/lingkungan/statistik/f43dda3edc570ab/pagi-ini-papua-berpotensi-hujan-lebat-disertai-petir-bmkg-terbitkan-peringatan-dini-mulai-pukul-09-35-wib'),
  a(KD,'Pagi Ini Jawa Timur Berpotensi Hujan Lebat Disertai Petir, BMKG Terbitkan Peringatan Dini, Mulai Pukul 09.30 WIB','https://databoks.katadata.co.id/lingkungan/statistik/97cdd500b87734b/pagi-ini-jawa-timur-berpotensi-hujan-lebat-disertai-petir-bmkg-terbitkan-peringatan-dini-mulai-pukul-09-30-wib')])

topic('megaspeed','Singapura dakwa Megaspeed atas dugaan pemindahan ilegal server cip Nvidia senilai US$161 juta','world','teknologi','ekonomi',['ekonomi'],
 ['Singapura','Nvidia','Megaspeed'],
 'Otoritas Singapura mendakwa perusahaan Megaspeed atas dugaan pemindahan ilegal server berbasis cip Nvidia senilai sekitar US$161 juta (sekitar Rp3 triliun).',
 [a(K,'Singapura Dakwa Megaspeed atas Dugaan Pemindahan Ilegal Server Nvidia Rp 3 Triliun','https://tekno.kompas.com/read/2026/12/28/13350087/singapura-dakwa-megaspeed-atas-dugaan-pemindahan-ilegal-server-nvidia-rp-3'),
  a(NK,'Singapore charges Megaspeed over $161m Nvidia chip server transfers',NKA+'spotlight/society/crime/singapore-charges-megaspeed-over-161m-nvidia-chip-server-transfers')])

topic('guru','Pemerintah transfer Rp4,75 triliun untuk tambahan tunjangan guru ASN daerah','id','ekonomi','ekonomi',['ekonomi','politik'],
 ['Kemenkeu','Guru ASN'],
 'Pemerintah mencairkan tambahan dana Rp4,75 triliun untuk membayar tunjangan guru ASN di daerah.',
 [a(C,'Cair! Pemerintah Transfer Rp4,75 T Bayar Tunjangan Guru Daerah','https://cnbcindonesia.com/news/20261228185137-4-797881/cair-pemerintah-transfer-rp475-t-bayar-tunjangan-guru-daerah'),
  a(A,'Pemerintah tambah tunjangan guru ASN Daerah Rp4,75 triliun',ANT+'5940188/pemerintah-tambah-tunjangan-guru-asn-daerah-rp475-triliun')])

topic('sampah','Prabowo akan kumpulkan seluruh kepala daerah awal Januari untuk urus sampah','id','politik','politik',['politik'],
 ['Prabowo Subianto','Pemda'],
 'Presiden Prabowo berencana memanggil seluruh gubernur dan bupati/wali kota pada awal Januari 2027 untuk membahas penanganan sampah hingga ke pelosok daerah.',
 [a(A,'Prabowo kumpulkan kepala daerah awal Januari bahas sampah',ANT+'5939918/prabowo-kumpulkan-kepala-daerah-awal-januari-bahas-sampah'),
  a(L,'Prabowo Mau Panggil Semua Bupati-Gubernur, Urus Sampah hingga Pelosok',L6+'bisnis/read/8361352/prabowo-mau-panggil-semua-bupati-gubernur-urus-sampah-hingga-pelosok')])

topic('adhi','Adhi Karya merombak jajaran direksi dan komisaris','id','ekonomi','ekonomi',['ekonomi'],
 ['Adhi Karya','BUMN'],
 'BUMN konstruksi Adhi Karya mengumumkan susunan baru direksi dan komisaris perseroan.',
 [a(D,'Adhi Karya Rombak Direksi & Komisaris, Ini Susunan Terbarunya','https://finance.detik.com/bursa-dan-valas/d-8817457/adhi-karya-rombak-direksi-komisaris-ini-susunan-terbarunya'),
  a(TI,'Adhi Karya Rombak Direksi dan Komisaris, Ini Susunan Terbarunya','https://tirto.id/adhi-karya-rombak-direksi-dan-komisaris-ini-susunan-terbarunya-ifaU')])

topic('dukcapil','Sistem Dukcapil terganggu serangan ransomware; Ditjen Dukcapil pastikan data tidak bocor','id','teknologi','umum',['politik'],
 ['Dukcapil','Kemendagri'],
 'Layanan sistem kependudukan sempat terganggu akibat serangan ransomware; Dirjen Dukcapil menyatakan data kependudukan tidak bocor.',
 [a(TI,'Usai Terserang Ransomware, Disdukcapil Pastikan Data Tak Bocor','https://tirto.id/usai-terserang-ransomware-disdukcapil-pastikan-data-tak-bocor-ifbk'),
  a(T,'Kata Dirjen Dukcapil soal Sistem Kependudukan Terganggu','https://www.tempo.co/politik/kata-dirjen-dukcapil-soal-sistem-kependudukan-terganggu-2312347')])

topic('uns','Video percakapan bernada seksual yang diduga melibatkan mahasiswa UNS viral; KPAI mengecam, kampus menginvestigasi','id','sosial','umum',[],
 ['UNS','KPAI'],
 'Video percakapan bernada seksual yang menyinggung anak dan diduga melibatkan mahasiswa UNS viral di media sosial. KPAI mengecam candaan tersebut dan pihak kampus menyatakan sedang melakukan investigasi.',
 [a(A,'KPAI kecam candaan mahasiswa terkait aktivitas seksual pada anak',ANT+'5940488/kpai-kecam-candaan-mahasiswa-terkait-aktivitas-seksual-pada-anak'),
  a(K,'Viral Video Percakapan Bernada Seksual Diduga Dilakukan Libatkan Mahasiswa UNS, Kampus Investigasi','https://regional.kompas.com/read/2026/12/28/152321078/viral-video-percakapan-bernada-seksual-diduga-dilakukan-libatkan-mahasiswa')])

topic('berkatnatal','Acara Berkat Natal Istana untuk Rakyat digelar di Monas','id','sosial','umum',[],
 ['Istana','Kemenag','Natal'],
 'Istana menggelar acara Berkat Natal untuk Rakyat di Monas pada 28 Desember; Sekjen Kemenag menyebut umat Kristiani berkontribusi besar membangun Indonesia, dan pengendara diimbau memakai rute alternatif.',
 [a(K,'Ada Berkat Natal Istana untuk Rakyat di Monas Hari Ini, Simak Rute Alternatifnya','https://megapolitan.kompas.com/read/2026/12/28/13320381/ada-berkat-natal-istana-untuk-rakyat-di-monas-hari-ini-simak-rute'),
  a(KU,'Di Acara Berkat Natal, Sekjen Kemenag Sebut Umat Kristiani Berkontribusi Besar Bangun Indonesia',KUM+'abid-raihan-1721625947114507039/di-acara-berkat-natal-sekjen-kemenag-sebut-umat-kristiani-berkontribusi-besar-bangun-indonesia-28qzI93UTQ8')])

topic('superleague','Super League: Borneo FC menang 2-0 atas Madura United dan menggeser posisinya','id','olahraga','umum',[],
 ['Borneo FC','Madura United','Super League'],
 'Borneo FC mengalahkan Madura United 2-0 dalam lanjutan Super League dan mengambil alih posisi lawannya di klasemen.',
 [a(D,'Borneo FC Vs Madura United: Jam Berapa dan Tayang di Mana?','https://detik.com/jatim/sepakbola/d-8817107/borneo-fc-vs-madura-united-jam-berapa-dan-tayang-di-mana'),
  a(CN,'Hasil Super League: Menang 2-0, Borneo FC Kudeta Posisi Madura United',CNI+'olahraga/20261228202400-142-1443848/hasil-super-league-menang-2-0-borneo-fc-kudeta-posisi-madura-united'),
  a(CN,'Link Live Streaming Borneo FC vs Madura United di Super League',CNI+'olahraga/20261228144839-142-1443664/link-live-streaming-borneo-fc-vs-madura-united-di-super-league')])

radar = [
 {"o":"Katadata","t":"Pertamina Drilling Operasikan 59 Rig Selama Libur Nataru","u":"https://katadata.co.id/berita/nasional/6b324abe3bca9/pertamina-drilling-operasikan-59-rig-selama-libur-nataru"},
 {"o":"Katadata","t":"Sambungan Jargas 2027 Ditargetkan 150 Ribu, Konsumsi LPG Bisa Turun 21 Ribu Ton","u":"https://katadata.co.id/berita/energi/6b325f6646ca7/sambungan-jargas-2027-ditargetkan-150-ribu-konsumsi-lpg-bisa-turun-21-ribu-ton"},
 {"o":"Detik","t":"BPH Migas Siagakan Posko 24 Jam Jelang Malam Tahun Baru 2027","u":"https://finance.detik.com/berita-ekonomi-bisnis/d-8816260/bph-migas-siagakan-posko-24-jam-jelang-malam-tahun-baru-2027"},
 {"o":"Antara","t":"RUEN: Peta Jalan Bersama Menuju Energi yang Andal, Mandiri, dan Berkelanjutan","u":"https://www.antaranews.com/berita/5940239/ruen-peta-jalan-bersama-menuju-energi-yang-andal-mandiri-dan-berkelanjutan"},
 {"o":"Kontan","t":"RKAB Batubara 2027 Dipangkas, PNBP dan Pasokan PLTU Domestik Berpotensi Tertekan","u":"https://nasional.kontan.co.id/news/rkab-batubara-2027-dipangkas-pnbp-dan-pasokan-pltu-domestik-berpotensi-tertekan"},
 {"o":"CNBC Indonesia","t":"Prabowo Dapat Laporan dari Bahlil, Setoran Batu Bara Cs Lewati Target","u":"https://www.cnbcindonesia.com/news/20261228163207-4-797824/prabowo-dapat-laporan-dari-bahlil-setoran-batu-bara-cs-lewati-target"},
 {"o":"Bloomberg","t":"US Natural Gas Futures Drop 15% as Warm Weather Cuts Winter Demand","u":"https://www.bloomberg.com/news/articles/2026-12-28/us-natural-gas-plunges-by-most-in-10-months-on-warm-forecasts"},
 {"o":"Bloomberg","t":"European Natural Gas Prices Rise as Weather Set to Turn Colder","u":"https://www.bloomberg.com/news/articles/2026-12-28/european-natural-gas-prices-rise-as-weather-set-to-turn-colder"},
]

outlets = old['outlets']
DT = '("berita 28 Desember 2026" dan "Senin (28/12/2026)")'
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
SRCH = 'Pencarian khusus situs per tanggal tanpa kata kunci topik '+DT
NAS = '; ditambah pencarian "nasional Senin 28 Desember 2026"'
FW = 'Halaman tidak dapat dibuka (izin pengambilan halaman tidak dijawab); diganti pencarian khusus situs "news December 28 2026" dan "December 28, 2026"'
vias = {
 'antara':(FETCH+NAS+'; ID artikel sebelum 5939800 (27 Des), video, foto dan artikel kalender diabaikan',False,False),
 'detik':(FETCH+NAS+'; artikel kalender, jadwal bioskop, daftar libur serta ID sebelum d-8815900 (27 Des) diabaikan',False,False),
 'cnn':(FETCH+'; URL bertanggal sebelum 20261228 dan sinopsis film diabaikan',False,False),
 'liputan6':(FETCH+'; ID artikel sebelum 8360900 (27 Des) dan sinopsis sinetron diabaikan',False,False),
 'kumparan':(FETCH+'; artikel ber-ID 28qY ke bawah (27 Des) serta jadwal tayangan diabaikan',False,False),
 'cnbc':(FETCH+'; URL bertanggal sebelum 20261228 diabaikan (termasuk artikel Bangladesh 26 Des)',False,False),
 'katadata':(FETCH+'; artikel kalender diabaikan; dari peringatan cuaca otomatis databoks hanya dua contoh yang dihitung',False,False),
 'republika':(FETCH+'; halaman kanal dan arsip lama diabaikan; hanya artikel ber-ID tqq/tqr/tqs yang dipakai',False,False),
 'kompas':(SRCH+'; URL bertanggal sebelum 2026/12/28 diabaikan',False,False),
 'tempo':(SRCH+NAS+'; artikel ber-ID di bawah 2312229 dan edisi koran diabaikan karena tanggal tidak pasti',False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat; artikel berkode ifa/ifb dan ie9Q (bertanggal 28 Des) dipakai, ie8M (lama) diabaikan',False,False),
 'kontan':(SRCH+'; URL tanpa tanggal, dipakai bila judul atau hasil pencarian per tanggal jelas merujuk 28 Des',False,False),
 'bisnis':(SRCH+'; artikel bertanggal sebelum 20261228 diabaikan',False,False),
 'aljazeera':(FW+'; hanya URL bertanggal 2026/12/28 yang dipakai',False,False),
 'bloomberg':(FW+'; hanya URL bertanggal 2026-12-28 yang dipakai',False,False),
 'nikkei':('Pencarian khusus situs "news December 28 2026" dan "December 28, 2026"; URL tanpa tanggal, dipakai hanya bila peristiwanya jelas terjadi 28 Des',False,False),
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
 {"label":"Rupiah spot","value":"Rp18.457","unit":"/US$","change":"melemah","dir":"down","note":"Penutupan spot Senin 28 Des menurut Kontan (\"Rupiah Spot Ditutup di Rp 18.457 per Dolar AS Senin (28/12), Terlemah Sepanjang Masa\"); melemah dari Rp18.430 pada penutupan 24 Des (sekitar 0,15%, dihitung dari dua judul Kontan). CNBC Indonesia mencatat posisi penutupan Rp18.435","src":"https://investasi.kontan.co.id/news/rupiah-spot-ditutup-di-rp-18457-per-dolar-as-senin-2812-terlemah-sepanjang-masa"},
 {"label":"IHSG","value":"5.173,9","unit":"","change":"−0,30%","dir":"down","note":"Penutupan Senin 28 Des, hari bursa pertama usai libur Natal (CNBC Indonesia: \"Awal Pekan, IHSG Ditutup Melemah 0,30% ke Level 5.173,86\")","src":"https://www.cnbcindonesia.com/market/20261228154949-17-797806/awal-pekan-ihsg-ditutup-melemah-030-ke-level-517386"},
 {"label":"Brent","value":"US$90,34","unit":"/barel","change":"stabil–turun","dir":"down","note":"Angka penutupan terakhir yang ditemukan tetap dari judul Kontan 24 Des (\"Brent ke US$ 90,34 per Barel\"). Untuk perdagangan 28 Des, Kontan memberitakan harga minyak \"stabil\" dan \"turun\" serta CNBC Indonesia \"Harga Minyak Dunia Turun\", tetapi tanpa angka di judul; isi halaman tidak dapat dibuka pada run ini","src":"https://internasional.kontan.co.id/news/harga-minyak-dunia-stabil-pasar-abaikan-serangan-as-ke-kuba-dan-pantau-selat-hormuz"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia dan Bisnis; tidak ada RDG dalam jendela ini. RDG berikutnya mengikuti jadwal RDG 2027 yang diumumkan BI (CNBC Indonesia, 24 Des; Antara); tidak ditemukan berita perubahan BI-Rate sesudah 16 Des","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian "berita 28 Desember 2026"/"news December 28 2026" + 16 pencarian "Senin (28/12/2026)"/"December 28, 2026"
# (3 pencarian Reuters/AP/BBC ditolak) + 3 pencarian "nasional Senin 28 Desember 2026" + 5 pencarian data pasar/BI-Rate; masing-masing 10 judul
headlinesRead = 40*10
dropped = ['Program penghapusan sanksi pajak, setoran batu bara (radar), klaim Filipina atas Sabah dan pernyataan Prabowo soal korupsi-judol — hanya CNBC Indonesia',
           'Vape narkoba untuk malam Tahun Baru, ganjil genap Jakarta — hanya Kompas',
           'Keracunan MBG berkurang sejak ganti Kapolri, emas dunia anjlok, Agrinas Palma — hanya Kontan',
           'RUU Pemilu dan putusan MK, fatwa MUI soal LDII, hasil Liga Inggris Arsenal–Palace — hanya CNN Indonesia',
           'Konservasi laut 12,4 juta ha KKP, pemecatan 70 personel Polda Riau — hanya Antara',
           'Kecelakaan Hiace vs truk di Tol Batang, jadwal pengumuman CPNS dan 35 ribu formasi berpotensi kosong — hanya Detik',
           'Penangkapan 61 pelaku kejahatan jalanan, dosen Unila tersangka pelecehan, bisnis narkoba keluarga Ledi — hanya Liputan6',
           'Banjir Sungai Penuh, penutupan jalur Gumitir, penggabungan Jasamarga Transjawa — hanya Bisnis',
           'Kerusuhan Papua, KPK gadungan Madiun, Trulek Jawa punah — hanya Tempo',
           'Ledakan di pinggiran Beirut, pemilu presiden Serbia, serangan kuil Sikh di California, perang Iran — hanya Al Jazeera',
           'Badai di AS timur laut, hedge fund bertemu pejabat Trump — hanya Bloomberg',
           'Eksekusi mati di Jepang, pelonggaran ekspor senjata AS ke Jepang–Korsel, DeepSeek pakai cip Huawei — hanya Nikkei Asia',
           'Menteri Pendidikan Jepang mundur, MPU Aceh larang konvoi Tahun Baru — hanya Tirto',
           'Batu raksasa Sesar Lembang, LPDP sanksi sembilan penerima — hanya Republika']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

method = ('Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) '
          '+ 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik). Hari ini tidak ada daftar Terpopuler yang berhasil dibaca, sehingga komponen popularitas bernilai 0 '
          'untuk semua topik dan skor maksimum 0,85. Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media. '
          'Judul dikumpulkan lewat pencarian khusus situs per tanggal tanpa kata kunci topik.')
new=dict(old)
new.update({
 "updated":"2026-12-29T06:00:00+07:00",
 "updatedLabel":"Selasa, 29 Desember 2026 · 06.00 WIB",
 "window":"Jendela berita: 28 Des 2026 00.00 – 29 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-28T00:00:00+07:00","end":"2026-12-29T05:30:00+07:00","researched":"29 Desember 2026, 05.23–06.10 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":method,
 "headline":sys.argv[3],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print({k:v for k,v in stats.items() if k!='dropped'}); print(links)
