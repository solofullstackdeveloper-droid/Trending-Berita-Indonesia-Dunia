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
KON='https://investasi.kontan.co.id/news/'
BMK='https://market.bisnis.com/read/20261222/'

# Artikel yang judulnya jelas membahas dua topik (dipakai di keduanya -> kaitan "co")
cnbc_video_minyak = a(C,'Video: Risiko Lonjakan Harga Minyak, IHSG Anjlok & Rupiah Melemah',CNB+'market/20261222124717-19-796329/video-risiko-lonjakan-harga-minyak-ihsg-anjlok-rupiah-melemah')
cnbc_ojk_minyak = a(C,'OJK Terbitkan Aturan Operasi Bursa Mineral - Harga Minyak Dunia Naik',CNB+'news/20261222163703-8-796426/ojk-terbitkan-aturan-operasi-bursa-mineral--harga-minyak-dunia-naik')
bl_brief = a(BL,'Chip Selloff Stalls Year-End Rally; Congress Passes China Chip Curbs; Trump to Meet Eisenkot','https://www.bloomberg.com/news/videos/2026-12-22/bloomberg-brief-12-22-2026-video')

topic('satgaspkh','Prabowo saksikan Satgas PKH serahkan denda Rp23,97 triliun dan 445 ribu hektare kawasan hutan ke negara di Kejagung','id','hukum','politik',['politik','ekonomi'],
 ['Prabowo Subianto','Satgas PKH','Kejagung'],
 'Presiden Prabowo datang ke Kejaksaan Agung untuk menyaksikan Satgas Penertiban Kawasan Hutan menyerahkan uang denda Rp23,97 triliun ke kas negara serta mengembalikan penguasaan sekitar 445 ribu hektare lahan. Tumpukan uang yang dipajang menjadi sorotan media, dan Presiden menyebut total sitaan satgas mencapai sekitar Rp80 triliun dalam dua tahun.',
 [a(A,'Prabowo bangga Satgas PKH selamatkan Rp23,97 triliun uang negara',ANT+'5933417/prabowo-bangga-satgas-pkh-selamatkan-rp2397-triliun-uang-negara'),
  a(A,'Presiden bangga Satgas PKH selamatkan Rp23,97 triliun uang negara','https://megapolitan.antaranews.com/berita/571085/presiden-bangga-satgas-pkh-selamatkan-rp2397-triliun-uang-negara'),
  a(K,'Prabowo Tiba di Kejagung untuk Saksikan Penyerahan Denda Rp 23,9 Triliun ke Negara','https://nasional.kompas.com/read/2026/12/22/16270401/prabowo-tiba-di-kejagung-untuk-saksikan-penyerahan-denda-rp-239-triliun-ke'),
  a(C,'Video: Penyerahan Duit Denda RP 23,9 Triliun, Prabowo Puji Satgas PKH',CNB+'news/20261222175927-8-796454/video-penyerahan-duit-denda-rp-239-triliun-prabowo-puji-satgas-pkh'),
  a(C,'Penampakan Gunungan Uang Rp 23,9 T Diserahkan Kejagung ke Negara',CNB+'news/20261222170637-7-796452/penampakan-gunungan-uang-rp-239-t-diserahkan-kejagung-ke-negara'),
  a(B,'Prabowo Saksikan Penyerahan Rp23,97 Triliun dan 445.000 Hektare Penertiban Kawasan Hutan','https://kabar24.bisnis.com/read/20261222/16/2031558/prabowo-saksikan-penyerahan-rp2397-triliun-dan-445000-hektare-penertiban-kawasan-hutan'),
  a(L,'Negara Dapat Rp 23,9 T dari Penertiban Kawasan Hutan',L6+'news/read/8358707/negara-dapat-rp-239-t-dari-penertiban-kawasan-hutan'),
  a(CN,'VIDEO: Presiden Ungkap Sitaan Satgas PKH, Rp 80 Triliun Dalam 2 Tahun',CNI+'tv/20261222195437-400-1442016/video-presiden-ungkap-sitaan-satgas-pkh-rp-80-triliun-dalam-2-tahun'),
  a(CN,'Penampakan Tumpukan Uang Rp23,9 Triliun Hasil Denda di Kejagung',CNI+'nasional/20261222162237-12-1441928/penampakan-tumpukan-uang-rp239-triliun-hasil-denda-di-kejagung'),
  a(KU,'Foto: Tumpukan Uang Rp 23,97 Triliun Hasil Kinerja Satgas PKH Diserahkan ke Kas Negara',KUM+'syawal-darisman/foto-tumpukan-uang-rp-23-97-triliun-hasil-kinerja-satgas-pkh-diserahkan-ke-kas-negara-28ockspmiXO'),
  a(KU,'Rp 23,9 T Sitaan Satgas PKH Diserahkan ke Kas Negara, 445 Ribu Hektare Hutan Dikuasai Kembali',KUM+'kumparannews/rp-23-9-t-sitaan-satgas-pkh-diserahkan-ke-kas-negara-445-ribu-hektare-hutan-dikuasai-kembali-28oYsCy5P1i'),
  a(KT,'Satgas PKH Serahkan Rp 23,97 Triliun dan Kuasai Kembali 445.416 Hektare Lahan','https://nasional.kontan.co.id/news/satgas-pkh-serahkan-rp-2397-triliun-dan-kuasai-kembali-445416-hektare-lahan'),
  a(T,'Prabowo Saksikan Satgas PKH Setor Rp 23,97 T ke Negara',TMP+'hukum/prabowo-saksikan-satgas-pkh-setor-rp-23-97-t-ke-negara-2311507')])

topic('superleague','Super League: Persija gebuk Persijap 4-1 dan rebut puncak klasemen; Persik tumbangkan Persebaya 2-0','id','olahraga','umum',[],
 ['Persija','Super League'],
 'Pekan Super League Selasa ditutup dengan kemenangan Persija 4-1 atas Persijap yang membawa Macan Kemayoran ke puncak klasemen. Persik Kediri menang 2-0 di kandang Persebaya, PSIM menundukkan Garudayaksa FC 3-1, sementara Dewa United dan PSS bermain imbang; Persib dituntut menang atas Bhayangkara FC pada Rabu.',
 [a(A,'Persik Kediri permalukan tuan rumah Persebaya 2-0',ANT+'5933432/persik-kediri-permalukan-tuan-rumah-persebaya2-0'),
  a(A,'PSIM Yogyakarta tekuk Garudayaksa FC 3-1 di Stadion Sultan Agung',ANT+'5933138/psim-yogyakarta-tekuk-garudayaksa-fc-3-1-di-stadion-sultan-agung'),
  a(D,'Hasil Super League: Dewa United dan PSS Imbang, PSIM Menang','https://sport.detik.com/sepakbola/liga-indonesia/d-8809539/hasil-super-league-dewa-united-dan-pss-imbang-psim-menang'),
  a(D,'Persebaya Vs Persik: Jam Berapa dan Tayang di Mana?','https://www.detik.com/jatim/sepakbola/d-8809020/persebaya-vs-persik-jam-berapa-dan-tayang-di-mana'),
  a(D,'Persija Puncaki Klasemen, Persib Wajib Menang Lawan Bhayangkara FC','https://www.detik.com/jabar/sepakbola/d-8809967/persija-puncaki-klasemen-persib-wajib-menang-lawan-bhayangkara-fc'),
  a(K,'Hasil Persebaya Vs Persik 0-2, Bajul Ijo Tertahan di Peringkat 16','https://bola.kompas.com/read/2026/12/22/21113218/hasil-persebaya-vs-persik-0-2-bajul-ijo-tertahan-di-peringkat-16'),
  a(K,'Hasil PSIM Vs Garudayaksa 3-1: Pulga Vidal 2 Gol, Laskar Mataram Segel Tripoin','https://bola.kompas.com/read/2026/12/22/17302958/hasil-psim-vs-garudayaksa-3-1-pulga-vidal-2-gol-laskar-mataram-segel-tripoin'),
  a(K,'Jadwal Siaran Langsung PSIM Vs Garudayaksa di Super League','https://bola.kompas.com/read/2026/12/22/14114808/jadwal-siaran-langsung-psim-vs-garudayaksa-di-super-league'),
  a(K,'Link Live Streaming Persijap Vs Persija di Super League Malam Ini','https://bola.kompas.com/read/2026/12/22/16165048/link-live-streaming-persijap-vs-persija-di-super-league-malam-ini'),
  a(K,'Link live streaming Dewa United Vs Bali United di Super League Hari Ini','https://bola.kompas.com/read/2026/12/22/14352158/link-live-streaming-dewa-united-vs-bali-united-di-super-league-hari-ini'),
  a(CN,'Hasil Super League: Gebuk Persijap 4-1, Persija Rebut Puncak Klasemen',CNI+'olahraga/20261222205342-142-1442045/hasil-super-league-gebuk-persijap-4-1-persija-rebut-puncak-klasemen'),
  a(CN,'Link Live Streaming Dewa United vs Bali United di Super League',CNI+'olahraga/20261222125105-142-1441768/link-live-streaming-dewa-united-vs-bali-united-di-super-league'),
  a(R,'Persija Pesta Empat Gol ke Gawang Persijap, Macan Kemayoran Kukuh di Puncak Klasemen','https://news.republika.co.id/berita/tqgfza348/persija-pesta-empat-gol-ke-gawang-persijap-macan-kemayoran-kukuh-di-puncak-klasemen'),
  a(B,'Prediksi Persijap vs Persija: Misi Macan Kemayoran Akhiri Tahun dengan Manis','https://bola.bisnis.com/read/20261222/398/2031417/prediksi-persijap-vs-persija-misi-macan-kemayoran-akhiri-tahun-dengan-manis'),
  a(B,'Prediksi Dewa United vs Bali United, Head to Head dan Susunan Pemain','https://bola.bisnis.com/read/20261222/398/2031416/prediksi-dewa-united-vs-bali-united-head-to-head-dan-susunan-pemain')])

topic('ihsg','IHSG ditutup melemah 0,10% ke 5.186 jelang libur Natal; saham teknologi pimpin koreksi, asing net sell','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','Saham teknologi'],
 'IHSG sempat turun 0,52% di sesi pertama sebelum ditutup melemah tipis 0,10% ke 5.186,45 pada Selasa. Sektor teknologi memimpin koreksi, saham TLKM dan AMMN membebani indeks, dan investor asing mencatat jual bersih sekitar Rp140 miliar menjelang libur Natal.',
 [a(C,'IHSG Ditutup Melemah 0,10% ke Level 5.186,45',CNB+'market/20261222160336-17-796410/ihsg-ditutup-melemah-010-ke-level-518645'),
  a(C,'Akhir Sesi I IHSG Melemah 0,52% ke Level 5.164',CNB+'market/20261222120348-17-796301/akhir-sesi-i-ihsg-melemah-052-ke-level-5164'),
  cnbc_video_minyak,
  a(KT,'Saham-Saham Ini Banyak Diborong Asing Saat IHSG Terkoreksi ke 5.186, Selasa (22/12)',KON+'saham-saham-ini-banyak-diborong-asing-saat-ihsg-terkoreksi-ke-5186-selasa-2212'),
  a(KT,'Indeks Sektor Transportasi Pimpin 6 Sektor Naik, Teknologi Turun 1,06%',KON+'indeks-sektor-transportasi-pimpin-6-sektor-naik-teknologi-turun-106'),
  a(KT,'IHSG Turun 0,52% Sesi I Selasa (22/12), EMTK, DEWA dan AKRA Masuk Top Losers LQ45',KON+'ihsg-turun-052-sesi-i-selasa-2212-emtk-dewa-dan-akra-masuk-top-losers-lq45'),
  a(KT,'IHSG Terkoreksi 0,10% ke 5.186 Disertai Net Sell Asing, Cek Saham yang Banyak Dijual',KON+'ihsg-terkoreksi-010-ke-5186-disertai-net-sell-asing-cek-saham-yang-banyak-dijual'),
  a(KT,'IHSG Ditutup Melemah 5.186, Berikut Proyeksi untuk Rabu (23/12)',KON+'ihsg-ditutup-melemah-5186-berikut-proyeksi-untuk-rabu-2312'),
  a(B,'IHSG Ditutup Melemah ke 5.186,45, Terganjal Laju TLKM & AMMN Cs',BMK+'7/2031550/ihsg-ditutup-melemah-ke-518645-terganjal-laju-tlkm-ammn-cs'),
  a(B,'Pergerakan IHSG dan Rekomendasi Saham Hari Ini, Selasa 22 Desember 2026',BMK+'7/2031407/pergerakan-ihsg-dan-rekomendasi-saham-hari-ini-selasa-22-desember-2026'),
  a(B,'Indeks Bisnis-27 Dibuka Menguat, Saham KLBF, DEWA hingga AMRT Jadi Pendorong',BMK+'7/2031436/indeks-bisnis-27-dibuka-menguat-saham-klbf-dewa-hingga-amrt-jadi-pendorong'),
  a(B,'IHSG Berpotensi Menguat, Cek Saham BMRI, ICBP, Hingga INDY',BMK+'7/2031391/ihsg-berpotensi-menguat-cek-saham-bmri-icbp-hingga-indy'),
  a(TI,'IHSG Berbalik Melemah ke Level 5.189,884 Usai Dibuka Menguat',TIR+'ihsg-berbalik-melemah-ke-level-5189884-usai-dibuka-menguat-ie4b'),
  a(L,'IHSG Melemah ke 5.186, Sektor Saham Teknologi Pimpin Koreksi',L6+'bisnis/read/8358719/ihsg-melemah-ke-5186-sektor-saham-teknologi-pimpin-koreksi'),
  a(CN,'IHSG Melemah Tipis ke 5.186 Selasa Sore',CNI+'ekonomi/20261222161748-92-1441924/ihsg-melemah-tipis-ke-5186-selasa-sore'),
  a(KD,'IHSG Loyo Jelang Natal: Asing Net Sell Rp140 M, Saham BBRI dan BRPT Ramai Dijual',KDA+'finansial/bursa/6b2a574fd66f0/ihsg-loyo-jelang-natal-asing-net-sell-rp140-m-saham-bbri-dan-brpt-ramai-dijual')])

topic('sentul','Trafo Gardu Induk PLN Sentul meledak dan terbakar, listrik sejumlah wilayah Bogor padam','id','energi','energi',['energi'],
 ['PLN','Gardu Induk Sentul'],
 'Trafo mobile di Gardu Induk Sentul, Bogor, meledak dan terbakar pada Selasa malam sehingga listrik di Babakan Madang dan sekitarnya padam. PLN meminta maaf, pemadam kebakaran dikerahkan, dan pasokan dinyatakan berangsur normal dalam sekitar dua jam, sementara penyebabnya masih diusut.',
 [a(D,'PLN Buka Suara soal Gardu Induk Sentul Kebakaran, Penyebab Lagi Diusut','https://finance.detik.com/energi/d-8809852/pln-buka-suara-soal-gardu-induk-sentul-kebakaran-penyebab-lagi-diusut'),
  a(K,'Kebakaran Gardu Induk PLN Sentul Diduga Diawali Ledakan, Listrik Sejumlah Wilayah Padam','https://bandung.kompas.com/read/2026/12/22/211709078/kebakaran-gardu-induk-pln-sentul-diduga-diawali-ledakan-listrik-sejumlah'),
  a(KT,'Sempat Padam, PLN Klaim Pasokan Listrik di Sentul Bogor Berangsur Normal dalam 2 Jam','https://industri.kontan.co.id/news/sempat-padam-pln-klaim-pasokan-listrik-di-sentul-bogor-berangsur-normal-dalam-2-jam'),
  a(L,'Trafo Gardu Induk Sentul Meledak, PLN Minta Maaf',L6+'bisnis/read/8358854/trafo-gardu-induk-sentul-meledak-pln-minta-maaf'),
  a(L,'Listrik Kembali Menyala Usai Kebakaran Trafo Gardu Induk Sentul','https://liputan6.com/regional/read/8358871/listrik-kembali-menyala-usai-kebakaran-trafo-gardu-induk-sentul'),
  a(L,'Damkar Dikerahkan, Penyebab Gardu PLN Sentul Terbakar Belum Terungkap',L6+'regional/read/8358858/damkar-dikerahkan-penyebab-gardu-pln-sentul-terbakar-belum-terungkap'),
  a(L,'Trafo Mobile Gardu Induk Sentul Meledak, Sejumlah Wilayah Bogor Padam',L6+'bisnis/read/8358825/trafo-mobile-gardu-induk-sentul-meledak-sejumlah-wilayah-bogor-padam'),
  a(R,'PLN Gerak Cepat Atasi Ledakan Trafo Mobile di Sentul','https://ekonomi.republika.co.id/berita/tqg9gz522/pln-gerak-cepat-atasi-ledakan-trafo-mobile-di-sentul'),
  a(R,'Warganet Dengar Ledakan di Sentul, Ini Kata PLN','https://ekonomi.republika.co.id/berita/tqg984370/warganet-dengar-ledakan-di-sentul-ini-kata-pln'),
  a(R,'Gardu Listrik di Sentul Meledak dan Terbakar, Listrik Babakan Madang dan Sekitarnya Padam','https://rejabar.republika.co.id/berita/tqg9ph282/gardu-listrik-di-sentul-meledak-dan-terbakar-listrik-babakan-madang-dan-sekitarnya-padam'),
  a(R,'Gardu Induk Sentul Meledak Ganggu Pasokan Listrik di Bogor, Ini yang Dilakukan PLN','https://rejabar.republika.co.id/berita/tqgaoy282/gardu-induk-sentul-meledak-ganggu-pasokan-listrik-di-bogor-ini-yang-dilakukan-pln')])

topic('silva','Sidang perdana 4 terdakwa pembunuhan Silva di PN Surabaya digelar tertutup dan maraton; Hotman Paris protes','id','hukum','umum',[],
 ['Silva','PN Surabaya','Hotman Paris'],
 'Empat terdakwa kasus kematian Silva didakwa melakukan pembunuhan berencana dalam sidang perdana yang digelar tertutup di PN Surabaya dan langsung masuk tahap pembuktian; putusan dijadwalkan 7 Januari 2027. Kuasa hukum keluarga, Hotman Paris, memprotes sidang tertutup dan sempat cekcok dengan petugas, sementara di Malang digelar praperadilan seorang tersangka lain.',
 [a(K,'Sidang Praperadilan Terkait Kasus Kematian Silva di Malang, Pihak Tersangka Bawa 12 Bukti','https://regional.kompas.com/read/2026/12/22/124418278/sidang-praperadilan-terkait-kasus-kematian-silva-di-malang-pihak-tersangka'),
  a(B,'Sidang Perdana 4 Terdakwa Kasus Silva Digelar Tertutup di PN Surabaya','https://surabaya.bisnis.com/read/20261222/531/2031569/sidang-perdana-4-terdakwa-kasus-silva-digelar-tertutup-di-pn-surabaya'),
  a(L,'Kekecewaan Hotman Paris di Sidang Kematian Silva',L6+'regional/read/8358313/kekecewaan-hotman-paris-di-sidang-kematian-silva'),
  a(L,'Ketegaran Mistiani Menjemput Keadilan untuk Silva',L6+'regional/read/8358306/ketegaran-mistiani-menjemput-keadilan-untuk-silva'),
  a(L,'Sidang Pembunuhan Silva Langsung Masuk Tahap Pembuktian',L6+'regional/read/8358698/sidang-pembunuhan-silva-langsung-masuk-tahap-pembuktian'),
  a(L,'Sidang Kasus Silva Sempat Memanas, Hotman Paris Cekcok dengan Petugas',L6+'regional/read/8358435/sidang-kasus-silva-sempat-memanas-hotman-paris-cekcok-dengan-petugas'),
  a(L,'4 Terdakwa Pembunuh Silva Minta Maaf di Persidangan',L6+'regional/read/8358418/4-terdakwa-pembunuh-silva-minta-maaf-di-persidangan'),
  a(L,'Sidang Kematian Silva Digelar hingga 7 Januari 2027, Ini Jadwal Lengkapnya',L6+'regional/read/8358743/sidang-kematian-silva-digelar-hingga-7-januari-2027-ini-jadwal-lengkapnya'),
  a(CN,'Sidang Kasus Silva Digelar Maraton, Putusan Dijadwalkan 7 Januari 2027',CNI+'nasional/20261222204902-12-1442042/sidang-kasus-silva-digelar-maraton-putusan-dijadwalkan-7-januari-2027'),
  a(KU,'Sidang 4 Terdakwa Pembunuhan Silva Tertutup di PN Surabaya, Hotman Paris Minta Terbuka',KUM+'ahmad-romadoni/sidang-4-terdakwa-pembunuhan-silva-tertutup-di-pn-surabaya-hotman-paris-minta-terbuka-28oRUJyBSLQ'),
  a(KU,'4 Terdakwa Bullying Silva Didakwa Lakukan Pembunuhan Berencana',KUM+'muhammad-lutfan-darmawan/4-terdakwa-bullying-silva-didakwa-lakukan-pembunuhan-berencana-28oWuQwT1KS')])

topic('nataru','Pengamanan dan arus libur Natal-Tahun Baru: Operasi Lilin dimulai, 666 ribu kendaraan tinggalkan Jakarta, jalur Puncak ditutup malam tahun baru','id','sosial','umum',[],
 ['Polri','Operasi Lilin','Nataru'],
 'Polri memulai Operasi Lilin dengan sekitar 145 ribu personel, mendirikan pos-pos pengamanan, dan menyiapkan penutupan jalur Puncak Bogor pada malam tahun baru. Sekitar 666 ribu kendaraan tercatat keluar Jakarta pada H-7 hingga H-4 Natal, penumpang kapal mulai memadati Tanjung Priok, dan sejumlah ruas tol fungsional serta jembatan dibuka untuk libur.',
 [a(A,'Sebanyak 666 ribu kendaraan keluar Jakarta pada H-7 hingga H-4 Natal',ANT+'5933507/sebanyak-666-ribu-kendaraan-keluar-jakarta-pada-h-7-hingga-h-4-natal'),
  a(CN,'Operasi Lilin Musi 2026 Resmi Dimulai Amankan Nataru di Palembang',CNI+'nasional/20261222121633-20-1441765/operasi-lilin-musi-2026-resmi-dimulai-amankan-nataru-di-palembang'),
  a(CN,'Jadwal Pembatasan Truk Nataru 2026/2027 Terbaru dan Window Time',CNI+'otomotif/20261222175313-649-1441969/truk-nataru-dilonggarkan-menperin-minta-industri-tak-langgar-odol'),
  a(KU,'Polisi: Jalur Puncak Bogor Ditutup saat Malam Tahun Baru 2027',KUM+'kumparannews/polisi-jalur-puncak-bogor-ditutup-saat-malam-tahun-baru-2027-28oVJ9JKG5n'),
  a(KU,'Polres Kepulauan Seribu Siapkan 5 Pos Pengamanan, Antisipasi Lonjakan Wisatawan Nataru',KUM+'tim-kumparan/polres-kepulauan-seribu-siapkan-5-pos-pengamanan-antisipasi-lonjakan-wisatawan-nataru-28oXCdZhPmW'),
  a(KU,'Foto: 145 Ribu Personel Bersiap Amankan Nataru 2026/2027',KUM+'magang-foto/foto-145-ribu-personel-bersiap-amankan-nataru-2026-2027-28oTFYJiyl7'),
  a(T,'Apel Pengamanan Natal dan Tahun Baru di Monas',TMP+'foto/arsip/apel-pengamanan-natal-dan-tahun-baru-di-monas-2311468'),
  a(R,'Jelang Nataru, Penumpang Kapal Mulai Padati Pelabuhan Tanjung Priok','https://visual.republika.co.id/berita/tqgfqx375/jelang-nataru-penumpang-kapal-mulai-padati-pelabuhan-tanjung-priok'),
  a(R,'Jembatan Kewek Diuji Coba, Siap Dibuka Kembali Saat Libur Nataru','https://rejogja.republika.co.id/berita/tqga6d282/jembatan-kewek-diuji-coba-siap-dibuka-kembali-saat-libur-nataru'),
  a(R,'Jalur Tol Fungsional Trihanggo-Sleman Dibuka Gratis hingga 5 Januari 2027','https://visual.republika.co.id/berita/tqg533375/jalur-tol-fungsional-trihanggosleman-dibuka-gratis-hingga-5-januari-2027')])

topic('rupiah','Rupiah melemah ke kisaran Rp18.426–18.446 per dolar AS, dibayangi risiko fiskal dan Timur Tengah','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','Timur Tengah'],
 'Rupiah dibuka di kisaran Rp18.400–18.412 lalu ditutup melemah ke Rp18.446 per dolar AS (Kontan, Republika) atau Rp18.426 menurut CNBC Indonesia. Pelemahan dikaitkan dengan risiko fiskal, ketegangan Timur Tengah yang mengangkat harga minyak, dan penantian data inflasi AS.',
 [a(KT,'Rupiah Ditutup Melemah ke Rp 18.446 Per Dolar AS Hari Ini (22/12), Won Terkapar',KON+'rupiah-ditutup-melemah-ke-rp-18446-per-dolar-as-hari-ini-2212-won-terkapar'),
  a(R,'Rupiah Melemah ke Rp 18.446 per Dolar AS, Dibayangi Risiko Fiskal dan Timur Tengah','https://ekonomi.republika.co.id/berita/tqg0w5370/rupiah-melemah-ke-rp-18446-per-dolar-as-dibayangi-risiko-fiskal-dan-timur-tengah'),
  a(C,'Rupiah Ditutup Rp18.426 per Dolar AS Sore Ini',CNB+'market/20261222151044-17-796386/rupiah-ditutup-rp18426-per-dolar-as-sore-ini'),
  a(C,'Rupiah Pagi Ini Dibuka Rp18.400 per Dolar AS',CNB+'market/20261222090413-17-796214/rupiah-pagi-ini-dibuka-rp18400-per-dolar-as'),
  cnbc_video_minyak,
  a(KD,'Rupiah Dibuka Melemah ke 18.412 per US$, Pasar Menanti Data Inflasi AS',KDA+'finansial/keuangan/6b29e4f9cd39b/rupiah-dibuka-melemah-ke-18412-per-us-pasar-menanti-data-inflasi-as'),
  a(B,'Nilai Tukar Rupiah terhadap Dolar AS Hari Ini, Selasa 22 Desember 2026',BMK+'93/2031315/nilai-tukar-rupiah-terhadap-dolar-as-hari-ini-selasa-22-desember-2026')])

topic('yaqut','Eks Menag Yaqut divonis 6 tahun penjara dalam kasus kuota haji, ajukan banding','id','hukum','politik',['politik'],
 ['Yaqut Cholil Qoumas','Kuota haji'],
 'Majelis hakim memvonis mantan Menteri Agama Yaqut Cholil Qoumas enam tahun penjara dalam perkara korupsi kuota haji, lebih ringan dari tuntutan jaksa, dengan menilai unsur kerugian keuangan negara terbukti. Yaqut menyatakan akan mengajukan banding.',
 [a(KD,'Eks Menag Yaqut akan Ajukan Banding Vonis 6 Tahun dalam Kasus Kuota Haji',KDA+'berita/nasional/6b2a504559bdf/eks-menag-yaqut-akan-ajukan-banding-vonis-6-tahun-dalam-kasus-kuota-haji'),
  a(KD,'Eks Menag Yaqut Divonis 6 Tahun Penjara dalam Kasus Kuota Haji',KDA+'berita/nasional/6b2a36b735385/eks-menag-yaqut-divonis-6-tahun-penjawa-dalam-kasus-kuota-haji'),
  a(KD,'Vonis Yaqut Lebih Ringan dari Tuntutan Jaksa, Ini Alasan Hakim',KDA+'berita/nasional/6b2a4ac90a784/vonis-yaqut-lebih-ringan-dari-tuntutan-jaksa-ini-alasan-hakim'),
  a(TI,'Eks Menag Yaqut Cholil Qoumas Jalani Vonis Hari Ini',TIR+'eks-menag-yaqut-cholil-qoumas-jalani-vonis-hari-ini-ie4j'),
  a(R,'Yaqut Cholil Qoumas Ajukan Banding Atas Vonis 6 Tahun Penjara','https://news.republika.co.id/berita/tqg9dk409/yaqut-cholil-qoumas-ajukan-banding-atas-vonis-6-tahun-penjara'),
  a(R,'Hakim Yakin Unsur Rugikan Keuangan Negara Terbukti di Vonis Yaqut','https://news.republika.co.id/berita/tqg1q7377/hakim-yakin-unsur-rugikan-keuangan-negara-terbukti-di-vonis-yaqut'),
  a(KU,'Jelang Vonis, Gus Yaqut: Hasbunallah Wani’mal Wakil, Allah Sebaik-baiknya Penolong',KUM+'zahit-arofat/jelang-vonis-gus-yaqut-hasbunallah-wanimal-wakil-allah-sebaik-baiknya-penolong-28oTCfJl4vJ')])

topic('bencana','Pemulihan pascabencana Sumatra: Aceh Tengah perpanjang tanggap darurat, BNPB salurkan Rp350 miliar, 45 jembatan dipulihkan','id','sosial','umum',[],
 ['BNPB','Tito Karnavian','Aceh Tengah'],
 'Aceh Tengah memperpanjang status tanggap darurat 14 hari karena enam desa masih terisolasi. BNPB menyalurkan Rp350 miliar dan Kasatgas Tito Karnavian meminta pembangunan hunian tetap dipercepat sambil mengapresiasi pemulihan 45 jembatan, sedangkan Menteri Desa menilai 29 desa yang hilang perlu dibangun kembali di lokasi yang lebih aman.',
 [a(A,'Mendes: Pemulihan 29 desa hilang perlu diarahkan ke lokasi lebih aman',ANT+'5933450/mendes-pemulihan-29-desa-hilang-perlu-diarahkan-ke-lokasi-lebih-aman'),
  a(L,'BNPB Salurkan Rp 350 Miliar, Kasatgas Tito Minta Huntap Dipercepat','https://berita.liputan6.com/peristiwa/read/8358840/bnpb-salurkan-rp-350-miliar-kasatgas-tito-minta-huntap-dipercepat'),
  a(CN,'6 Desa Masih Terisolir, Aceh Tengah Perpanjang Status Tanggap Darurat',CNI+'nasional/20261222153646-20-1441885/6-desa-masih-terisolir-aceh-tengah-perpanjang-status-tanggap-darurat'),
  a(CN,'Tito Apresiasi Pemulihan 45 Jembatan Terdampak Bencana Sumatra',CNI+'nasional/20261222192539-20-1442001/tito-apresiasi-pemulihan-45-jembatan-terdampak-bencana-sumatra'),
  a(TI,'Aceh Tengah Perpanjang Status Tanggap Darurat Bencana 14 Hari',TIR+'aceh-tengah-perpanjang-status-tanggap-darurat-bencana-14-hari-ie5b')])

topic('minyak','Harga minyak dunia naik dan bertahan di atas US$90 per barel karena kekhawatiran pasokan dari Timur Tengah','world','energi','energi',['energi','ekonomi'],
 ['Minyak mentah','Timur Tengah'],
 'Harga minyak dunia menguat dan bertahan di atas US$90 per barel setelah serangan di kawasan Timur Tengah menambah kekhawatiran gangguan pasokan. Media nasional mengaitkan risiko lonjakan harga minyak dengan pelemahan IHSG dan rupiah.',
 [a(TI,'Harga Minyak Dunia Stabil di Tengah Ketegangan Timur Tengah',TIR+'harga-minyak-dunia-stabil-di-tengah-ketegangan-timur-tengah-ie4m'),
  a(L,'Harga Minyak Dunia Melesat Tersengat Ketidakpastian Soal Pasokan',L6+'bisnis/read/8358195/harga-minyak-dunia-melesat-tersengat-ketidakpastian-soal-pasokan'),
  a(KT,'Harga Minyak Dunia Ditutup Naik, Serangan di Timur Tengah Picu Kekhawatiran Pasokan','https://internasional.kontan.co.id/news/harga-minyak-dunia-ditutup-naik-serangan-di-timur-tengah-picu-kekhawatiran-pasokan'),
  cnbc_video_minyak, cnbc_ojk_minyak])

topic('chipas','Kongres AS loloskan pembatasan ekspor chip AI ke China; saham teknologi Asia dan Wall Street anjlok, Uni Eropa keberatan','world','teknologi','ekonomi',['ekonomi'],
 ['Amerika Serikat','China','Chip AI','Saham teknologi'],
 'Kongres AS meloloskan rancangan pembatasan ekspor chip AI Nvidia dan AMD ke China, memicu aksi jual saham chip di Wall Street dan bursa Asia. Langkah ini dinilai menguji gencatan dagang AS-China menjelang tenggat 10 Januari dan menuai keberatan dari Uni Eropa.',
 [a(BL,'US Chip Curbs Targeting China Draw EU Backlash','https://www.bloomberg.com/news/newsletters/2026-12-22/us-chip-curbs-targeting-china-draw-eu-backlash'),
  bl_brief,
  a(BL,'EE.UU. endurece controles sobre chips de Nvidia y AMD para China y se expone a represalias de Pekín','https://www.bloomberg.com/news/articles/2026-12-22/ee-uu-aprueba-nuevas-restricciones-a-chips-de-nvidia-y-amd-en-china'),
  a(NK,'US chip crackdown tests China trade truce ahead of Jan. 10 deadline','https://asia.nikkei.com/politics/international-relations/us-china-tensions/us-chip-crackdown-tests-china-trade-truce-ahead-of-jan.-10-deadline'),
  a(NK,'Asian tech stocks slump as US passes AI chip export control bill','https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill'),
  a(KT,'Wall Street Tertekan, Saham Chip AI Anjlok Usai DPR AS Perketat Ekspor ke China',KON+'wall-street-tertekan-saham-chip-ai-anjlok-usai-dpr-as-perketat-ekspor-ke-china')])

topic('pangan','Stok pangan dan pupuk dinyatakan aman jelang Nataru meski harga sebagian bahan pokok naik','id','ekonomi','ekonomi',['ekonomi'],
 ['Zulkifli Hasan','Pupuk Indonesia','Nataru'],
 'Menko Pangan Zulkifli Hasan menyatakan stok pangan cukup selama Natal dan Tahun Baru meskipun harga sejumlah komoditas naik; harga daging ayam di Majalengka misalnya menembus Rp45 ribu per kilogram. Pupuk Indonesia memastikan stok pupuk 1,78 juta ton untuk petani.',
 [a(TI,'Zulhas Klaim Stok Pangan Cukup saat Nataru meski Harga Naik',TIR+'zulhas-klaim-stok-pangan-cukup-saat-nataru-meski-harga-naik-ie4f'),
  a(R,'Jelang Nataru, Harga Daging Ayam di Majalengka Tembus Rp 45 Ribu per Kilogram','https://rejabar.republika.co.id/berita/tqg9tx282/jelang-nataru-harga-daging-ayam-di-majalengka-tembus-rp-45-ribu-per-kilogram'),
  a(R,'Jelang Nataru, Dirut Pupuk Indonesia Pastikan Pasokan untuk Petani Aman','https://ekonomi.republika.co.id/berita/tqgeti483/jelang-nataru-dirut-pupuk-indonesia-pastikan-pasokan-untuk-petani-aman'),
  a(B,'Rahmad Pribadi Pastikan Stok Pupuk 1,78 Juta Ton Jelang Nataru','https://ekonomi.bisnis.com/read/20261222/12/2031444/rahmad-pribadi-pastikan-stok-pupuk-178-juta-ton-jelang-nataru')])

topic('eisenkot','PM Israel Eisenkot bertemu Trump di Florida dalam lawatan luar negeri pertamanya','world','geopolitik','umum',['politik'],
 ['Gadi Eisenkot','Donald Trump','Israel'],
 'Perdana Menteri Israel Gadi Eisenkot menjadikan Amerika Serikat tujuan lawatan luar negeri pertamanya dan bertemu Presiden Donald Trump di Florida.',
 [a(AJ,'Live: Israel’s Eisenkot meets Trump, marking first foreign trip as PM','https://www.aljazeera.com/news/liveblog/2026/12/22/live-israels-eisenkot-to-meet-trump-marking-first-foreign-trip-as-pm'),
  a(T,'Trump dan Eisenkot Dijadwalkan Bersua untuk Pertama Kalinya di Florida',TMP+'internasional/dw/trump-dan-eisenkot-dijadwalkan-bersua-untuk-pertama-kalinya-di-florida-12776'),
  bl_brief])

topic('malaysia','PM Malaysia Anwar Ibrahim rombak kabinet di tengah krisis politik setelah sekutu keluar','world','geopolitik','umum',['politik'],
 ['Anwar Ibrahim','Malaysia'],
 'Perdana Menteri Malaysia Anwar Ibrahim merombak kabinet dan mengklaim pemerintahannya masih didukung mayoritas setelah keluarnya salah satu sekutu koalisi, yang dinilai mempersulit jalannya menuju periode kedua.',
 [a(KD,'PM Malaysia Anwar Ibrahim Rombak Kabinet, Klaim Pemerintahan Masih Kuat',KDA+'berita/internasional/6b29f9e6398f1/pm-malaysia-anwar-ibrahim-rombak-kabinet-klaim-pemerintahan-masih-kuat'),
  a(T,'Krisis Politik Malaysia, Anwar Ibrahim Klaim Masih Didukung Mayoritas',TMP+'internasional/dw/krisis-politik-malaysia-anwar-ibrahim-klaim-masih-didukung-mayoritas-12772'),
  a(NK,"Malaysia's Anwar faces tougher path to 2nd term after ally's exit",'https://asia.nikkei.com/politics/malaysia-s-anwar-faces-tougher-path-to-2nd-term-after-ally-s-exit')])

topic('mktni','MK batasi ketat peran TNI di ranah sipil dan minta UU khusus tugas perbantuan','id','hukum','politik',['politik'],
 ['Mahkamah Konstitusi','TNI'],
 'Mahkamah Konstitusi membatasi ketat keterlibatan TNI di ranah sipil dan menyatakan perlu undang-undang khusus untuk tugas perbantuan atau operasi militer selain perang. Koalisi masyarakat sipil menyoroti celah hukum yang masih tersisa.',
 [a(KD,'MK Soroti Batas Kewenangan Militer, Perlu Bentuk UU Tugas Perbantuan TNI',KDA+'berita/nasional/6b2a909347d9a/mk-soroti-batas-kewenangan-militer-perlu-bentuk-uu-tugas-perbantuan-tni'),
  a(TI,'MK Batasi Ketat TNI di Ranah Sipil, Koalisi Soroti Celah Hukum',TIR+'mk-batasi-ketat-tni-di-ranah-sipil-koalisi-soroti-celah-hukum-ie41'),
  a(T,'MK Minta Ada UU Khusus Operasi Militer Selain Perang TNI',TMP+'politik/mk-minta-ada-uu-khusus-operasi-militer-selaing-perang-tni-2311517')])

topic('hariibu','Peringatan Hari Ibu 22 Desember','id','sosial','umum',[],
 ['Hari Ibu'],
 'Hari Ibu diperingati dengan beragam kegiatan, dari pesan Wapres Amran Sulaiman, tradisi anak membasuh kaki ibu, hingga penyerahan 527 sertifikat tanah PTSL kepada ratusan ibu di Bandung.',
 [a(K,'Senyum Bahagia Ratusan Ibu di Bandung Terima 527 Sertifikat PTSL dari Cucun di Hari Ibu','https://nasional.kompas.com/read/2026/12/22/20420011/senyum-bahagia-ratusan-ibu-di-bandung-terima-527-sertifikat-ptsl-dari-cucun'),
  a(L,'Ini Pesan Wapres Amran di Hari Ibu',L6+'news/read/8358850/ini-pesan-wapres-amran-di-hari-ibu'),
  a(T,'Anak Membasuh Kaki Ibu Sebagai Tanda Bakti di Hari Ibu',TMP+'foto/arsip/anak-membasuh-kaki-ibu-sebagai-tanda-bakti-di-hari-ibu-2311486')])

topic('carol','Christmas Carol Colossal di Bundaran HI diikuti 3.000 peserta, melampaui target','id','sosial','umum',[],
 ['Pemprov DKI','Natal'],
 'Puncak Christmas Carol Colossal 2026 di Bundaran HI diikuti sekitar 3.000 peserta dan 70 paduan suara, melampaui target panitia; lalu lintas kembali lancar setelah acara usai.',
 [a(K,'Christmas Carol di Bundaran HI Lampaui Target, Diikuti 3.000 Peserta dan 70 Paduan Suara','https://megapolitan.kompas.com/read/2026/12/22/20410801/christmas-carol-di-bundaran-hi-lampaui-target-diikuti-3000-peserta-dan-70'),
  a(KU,'Foto: Meriah Christmas Carol Colossal 2026 di Bundaran HI',KUM+'kumparannews/foto-meriah-christmas-carol-colossal-2026-di-bundaran-hi-28oauvUkhuu'),
  a(KU,'Puncak Christmas Carol Colossal 2026, Bundaran HI Ramai-Meriah',KUM+'muhammad-lutfan-darmawan/puncak-christmas-carol-colossal-2026-bundaran-hi-ramai-meriah-28ocRygsY4H'),
  a(KU,'Christmas Carol Colossal Selesai, Keramaian Bundaran HI Bubar-Lalin Mulai Lancar',KUM+'muhammad-lutfan-darmawan/christmas-carol-colossal-selesai-keramaian-bundaran-hi-bubar-lalin-mulai-lancar-28ocq2OL9sn')])

topic('prabowokorupsi','Prabowo tegaskan berantas korupsi tanpa pandang bulu, mengaku pernah hendak disogok US$1 miliar','id','politik','politik',['politik'],
 ['Prabowo Subianto','Korupsi'],
 'Presiden Prabowo menegaskan pemberantasan korupsi dilakukan tanpa pandang bulu dan bercerita pernah hendak disogok US$1 miliar.',
 [a(A,'Prabowo tegaskan berantas korupsi tanpa pandang bulu',ANT+'5933495/prabowo-tegaskan-berantas-korupsi-tanpa-pandang-bulu'),
  a(L,'Prabowo: Saya Mau Disogok 1 Miliar Dolar AS',L6+'news/read/8358841/prabowo-saya-mau-disogok-1-miliar-dolar-as')])

topic('mahasiswadesa','Prabowo minta mahasiswa turun ke desa dan sawah membantu petani dan nelayan','id','politik','politik',['politik'],
 ['Prabowo Subianto','Mahasiswa'],
 'Presiden Prabowo meminta mahasiswa dikirim ke desa dan sawah untuk membantu petani dan nelayan.',
 [a(A,'Presiden minta mahasiswa turun ke desa bantu petani dan nelayan','https://megapolitan.antaranews.com/berita/571079/presiden-minta-mahasiswa-turun-ke-desa-bantu-petani-dan-nelayan'),
  a(L,'Prabowo Minta Mahasiswa Dikirim ke Sawah hingga Desa',L6+'news/read/8358835/prabowo-minta-mahasiswa-dikirim-ke-sawah-hingga-desa')])

topic('dedymurti','Irjen Dedy Murti, tersangka kasus makar, jalani sidang etik dan dipecat dari Polri','id','hukum','umum',[],
 ['Polri','Dedy Murti'],
 'Irjen Dedy Murti, tersangka kasus makar, menjalani sidang kode etik dan diputus diberhentikan dari Polri.',
 [a(CN,'Irjen Dedy Murti Jalani Sidang Etik Kasus Makar Hari Ini',CNI+'nasional/20261222112526-12-1441730/irjen-dedy-murti-jalani-sidang-etik-kasus-makar-hari-ini'),
  a(KU,'Tersangka Kasus Makar Irjen Dedy Murti Dipecat dari Polri',KUM+'muhammad-lutfan-darmawan/tersangka-kasus-makar-irjen-dedy-murti-dipecat-dari-polri-28obAOSdVr5')])

topic('kaltim',"Kejagung geledah rumah dinas dan rumah pribadi Gubernur Kaltim Rudy Mas'ud, dugaan permainan tender",'id','hukum','politik',['politik'],
 ['Kejagung',"Rudy Mas'ud"],
 "Kejaksaan Agung menggeledah rumah dinas dan rumah pribadi Gubernur Kalimantan Timur Rudy Mas'ud; Tempo menyoroti dugaan permainan tender di lingkaran gubernur.",
 [a(K,"Kejagung Geledah Rumdin dan Rumah Pribadi Gubernur Kaltim Rudy Mas'ud",'https://nasional.kompas.com/read/2026/12/22/18284621/kejagung-geledah-rumdin-dan-rumah-pribadi-gubernur-kaltim-rudy-masud'),
  a(T,'Dugaan Permainan Tender di Lingkaran Gubernur Kaltim',TMP+'hukum/dugaan-permainan-tender-di-lingkaran-gubernur-kaltim-2311477')])

topic('kpu','Afifuddin dicopot dari Ketua KPU terkait pencalonan Gibran; August Mellaz jadi Plt','id','politik','politik',['politik'],
 ['KPU','DKPP','Gibran Rakabuming'],
 'Setelah putusan DKPP terkait pencalonan Gibran, Afifuddin dicopot dari kursi Ketua KPU dan August Mellaz ditunjuk sebagai pelaksana tugas; Tempo mempertanyakan mengapa DKPP tidak memecat semua anggota KPU.',
 [a(KU,'August Mellaz Jabat Plt Ketua KPU usai Afifuddin Dicopot terkait Pencalonan Gibran',KUM+'zahit-arofat/august-mellaz-jabat-plt-ketua-kpu-usai-afifuddin-dicopot-terkait-pencalonan-gibran-28oXaSGTjBO'),
  a(T,'Pencalonan Gibran. Mengapa DKPP Tak Pecat Semua Anggota KPU?','https://tempo.co/politik/pencalonan-gibran-mengapa-dkpp-tak-pecat-semua-anggota-kpu--2311323')])

topic('banknataru','Bank siapkan uang tunai triliunan rupiah dan layanan khusus untuk lonjakan transaksi libur Nataru','id','ekonomi','ekonomi',['ekonomi'],
 ['Perbankan','Nataru'],
 'Bank-bank besar menyiapkan uang tunai hingga triliunan rupiah dan layanan khusus untuk mengantisipasi lonjakan transaksi selama libur Natal dan Tahun Baru.',
 [a(B,'Antisipasi Lonjakan Transaksi, Tiga Bank Besar Siapkan Layanan Nataru','https://finansial.bisnis.com/read/20261222/90/2031446/antisipasi-lonjakan-transaksi-tiga-bank-besar-siapkan-layanan-nataru'),
  a(T,'Libur Nataru, Bank Sediakan Triliunan Uang Tunai. Tanda Apa?',TMP+'ekonomi/libur-nataru-bank-sediakan-triliunan-uang-tunai-tanda-apa--2311310')])

topic('bursamineral','OJK terbitkan empat aturan baru operasi bursa mineral','id','ekonomi','ekonomi',['ekonomi','energi'],
 ['OJK','Bursa mineral'],
 'Otoritas Jasa Keuangan menerbitkan empat aturan baru yang menjadi dasar operasi bursa komoditas mineral.',
 [a(T,'OJK Rilis 4 Aturan Baru Bursa Mineral',TMP+'ekonomi/ojk-rilis-4-aturan-baru-bursa-mineral--2311445'),
  cnbc_ojk_minyak])

topic('emas','Harga emas terus turun; 2026 berpotensi jadi tahun terburuk dalam 13 tahun','world','ekonomi','ekonomi',['ekonomi'],
 ['Emas'],
 'Harga emas dunia terus melemah sehingga 2026 berpotensi menjadi tahun terburuk bagi emas dalam 13 tahun, sementara harga emas perhiasan di dalam negeri naik tipis.',
 [a(C,'Harga Emas Terus Rontok, 2026 Jadi Tahun Terburuk dalam 13 Tahun?',CNB+'research/20261222063535-128-796180/harga-emas-terus-rontok-2026-jadi-tahun-terburuk-dalam-13-tahun'),
  a(B,'Harga Emas Perhiasan Hari Ini Selasa 22 Desember 2026 Naik Tipis',BMK+'235/2031374/harga-emas-perhiasan-hari-ini-selasa-22-desember-2026-naik-tipis')])

topic('panasbumi','Satu abad panas bumi Indonesia: Pertamina kelola kapasitas 1.986,7 MW','id','energi','energi',['energi'],
 ['Pertamina','Panas bumi'],
 'Pertamina memperingati satu abad pengembangan panas bumi di Indonesia dan menyebut kapasitas panas bumi yang dikelolanya mencapai 1.986,7 MW.',
 [a(KD,'Satu Abad Panas Bumi Indonesia, Pertamina Kelola Kapasitas 1.986,7 MW',KDA+'berita/energi/6b2a77ca719a5/satu-abad-panas-bumi-indonesia-pertamina-kelola-kapasitas-1986-7-mw'),
  a(CN,'Pertamina Peringati Satu Abad Panas Bumi RI, Warisan Energi Masa Depan',CNI+'ekonomi/20261222195624-85-1442017/pertamina-peringati-satu-abad-panas-bumi-ri-warisan-energi-masa-depan')])

topic('gempa','Gempa M5,1 guncang Selat Sunda dekat Tanggamus; pakar sebut lokasinya di sumber megathrust','id','sosial','umum',[],
 ['BMKG','Gempa'],
 'Gempa bermagnitudo 5,1 mengguncang Selat Sunda di dekat Tanggamus, Lampung; BMKG merilis analisisnya dan pakar menyebut lokasinya berada di zona sumber megathrust.',
 [a(C,'Gempa M5,1 Guncang Selat Sunda, Pakar: Lokasi di Sumber Megathrust',CNB+'news/20261222172015-4-796443/gempa-m51-guncang-selat-sunda-pakar-lokasi-di-sumber-megathrust'),
  a(L,'Analisis BMKG Gempa Magnitudo 5,1 Guncang Tanggamus',L6+'regional/read/8358711/analisis-bmkg-gempa-magnitudo-51-guncang-tanggamus')])

topic('cuaca','BMKG peringatkan hujan lebat disertai petir di banyak wilayah dari Aceh hingga Papua','id','sosial','umum',[],
 ['BMKG','Hujan lebat'],
 'BMKG kembali mengeluarkan peringatan hujan lebat disertai petir untuk banyak wilayah dari Aceh hingga Papua, termasuk peringatan dini per jam untuk sejumlah kabupaten di Jawa Tengah.',
 [a(C,'Aceh Hingga Papua, BMKG Beri Peringatkan Hujan Lebat Hari Ini',CNB+'tech/20261222100608-37-796242/aceh-hingga-papua-bmkg-beri-peringatkan-hujan-lebat-hari-ini'),
  a(KD,'Peringatan BMKG: Kabupaten Boyolali, Grobogan, dan Semarang Berpotensi Diguyur Hujan Lebat Disertai Petir Siang Ini','https://databoks.katadata.co.id/lingkungan/statistik/2e0140f83cfbad8/peringatan-bmkg-kabupaten-boyolali-kabupaten-grobogan-dan-kabupaten-semarang-berpotensi-diguyur-hujan-lebat-disertai-petir-siang-ini-mulai-pukul-13-30-wib')])

topic('ligainggris','Liga Inggris: Chelsea kalah 0-2 dari Aston Villa','world','olahraga','umum',[],
 ['Chelsea','Aston Villa'],
 'Chelsea takluk 0-2 dari Aston Villa di kandang sendiri, hasil yang mengubah susunan papan atas klasemen Liga Inggris.',
 [a(D,'Klasemen Liga Inggris usai Chelsea Dikalahkan Aston Villa','https://sport.detik.com/sepakbola/liga-inggris/d-8808609/klasemen-liga-inggris-usai-chelsea-dikalahkan-aston-villa'),
  a(K,'Hasil dan Klasemen Liga Inggris Usai Skor Chelsea Vs Aston Villa 0-2','https://bola.kompas.com/read/2026/12/22/05343288/hasil-dan-klasemen-liga-inggris-usai-skor-chelsea-vs-aston-villa-0-2')])

radar = [
 {"o":"Kontan","t":"Pertamina Perkuat Bisnis Inti dengan Pangkas 63 Anak Usaha","u":"https://industri.kontan.co.id/news/pertamina-perkuat-bisnis-inti-dengan-pangkas-63-anak-usaha"},
 {"o":"Kontan","t":"Tambah Pembangkit Gas, Biaya Bahan Bakar PLN Berpotensi Naik US$ 3,9 Miliar per Tahun","u":"https://industri.kontan.co.id/news/tambah-pembangkit-gas-biaya-bahan-bakar-pln-berpotensi-naik-us-39-miliar-per-tahun"},
 {"o":"Kontan","t":"Kapasitas Pabrik Baterai IBC Ditargetkan Naik Jadi 15 GWh pada 2027","u":"https://industri.kontan.co.id/news/kapasitas-pabrik-baterai-ibc-ditargetkan-naik-jadi-15-gwh-pada-2027"},
 {"o":"Antara","t":"Denmark tunda peluncuran pusat data karena tekanan konsumsi listrik","u":"https://www.antaranews.com/berita/5933522/denmark-tunda-peluncuran-pusat-data-karena-tekanan-konsumsi-listrik"},
 {"o":"Nikkei Asia","t":"Japan plans rapid renewable buildup to power AI data centers","u":"https://asia.nikkei.com/business/energy/japan-plans-rapid-renewable-buildup-to-power-ai-data-centers"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti dua pencarian khusus situs per tanggal 22 Des tanpa kata kunci topik ("berita 22 Desember 2026" dan "Selasa (22/12/2026)")'
SRCH = 'Dua pencarian khusus situs per tanggal 22 Des tanpa kata kunci topik ("berita 22 Desember 2026" dan "Selasa (22/12/2026)")'
GAB = '; ditambah pencarian gabungan "Rabu (23/12/2026)" untuk dini hari 23 Des (bersama Antara, Detik, Kompas, CNN Indonesia, Liputan6, Kumparan)'
vias = {k:(FETCH, False, False) for k in ['cnbc','katadata','republika']}
vias.update({
 'antara':(FETCH+GAB,False,False),
 'detik':(FETCH+GAB+'; judul bertanggal sebelum 22 Des diabaikan',False,False),
 'cnn':(FETCH+GAB+'; URL bertanggal sebelum 20261222 diabaikan',False,False),
 'liputan6':(FETCH+GAB,False,False),
 'kumparan':(FETCH+GAB,False,False),
 'kompas':(SRCH+GAB,False,False),
 'tempo':(SRCH,False,False),
 'tirto':(SRCH+'; pencarian kedua hanya menghasilkan halaman jadwal salat sehingga diabaikan',False,False),
 'kontan':(SRCH+'; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH+'; URL bertanggal sebelum 20261222 diabaikan',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 22 Des (URL bertanggal 2026/12/22)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 22 Des (URL bertanggal 2026-12-22)',False,False),
 'nikkei':('Satu pencarian khusus situs per tanggal 22 Des; judul tanpa tanggal di URL',False,False),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian (HTTP 400)',False,True),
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
 {"label":"Rupiah spot","value":"Rp18.446","unit":"/US$","change":"-0,24%","dir":"down","note":"Penutupan Selasa 22 Des, melemah dari Rp18.402 (Kontan, Republika); CNBC Indonesia mencatat Rp18.426. Tekanan dari risiko fiskal dan Timur Tengah","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-melemah-ke-rp-18446-per-dolar-as-hari-ini-2212-won-terkapar"},
 {"label":"IHSG","value":"5.186,45","unit":"","change":"-0,10%","dir":"down","note":"Penutupan Selasa 22 Des; sempat turun 0,52% di sesi I, sektor teknologi memimpin koreksi dan asing net sell (CNBC Indonesia, Kontan, Bisnis)","src":"https://www.cnbcindonesia.com/market/20261222160336-17-796410/ihsg-ditutup-melemah-010-ke-level-518645"},
 {"label":"Brent","value":">US$90","unit":"/barel","change":"naik","dir":"up","note":"Kontan melaporkan harga minyak bertahan di atas US$90 per barel dan ditutup naik karena serangan di Timur Tengah memicu kekhawatiran pasokan; angka penutupan persis belum terbaca karena halaman berita tidak dapat dibuka pada run ini","src":"https://internasional.kontan.co.id/news/harga-minyak-stabil-di-atas-us-90-ekspor-saudi-tertinggi-sejak-februari"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%), dilaporkan CNBC Indonesia dan Kontan; tidak ada RDG dalam jendela ini, RDG berikutnya pada Januari 2027","src":"https://www.cnbcindonesia.com/market/20261216154145-17-794819/simak-keputusan-lengkap-bi-kerek-suku-bunga-acuan-jadi-625"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 + 13 pencarian putaran 2 + 1 pencarian gabungan "Rabu (23/12/2026)"; masing-masing 10 judul
headlinesRead = 16*10 + 13*10 + 1*10
dropped = ['Perang Iran-AS (serangan IRGC ke Kuwait, drone di Irak) — hanya Al Jazeera',
           'Fenomena solstis 22 Desember — hanya Detik',
           'Kasus tewasnya Steven di rumah Enji — hanya Kompas dalam jendela ini',
           'Dewan Pers dan pendirian perusahaan pers — hanya Tempo']
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":dropped}

new=dict(old)
new.update({
 "updated":"2026-12-23T06:00:00+07:00",
 "updatedLabel":"Rabu, 23 Desember 2026 · 06.00 WIB",
 "window":"Jendela berita: 22 Des 2026 00.00 – 23 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-22T00:00:00+07:00","end":"2026-12-23T05:30:00+07:00","researched":"23 Desember 2026, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":old['method'],
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
