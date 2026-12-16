import json, sys, itertools
OLD = sys.argv[1]; OUT = sys.argv[2]
old = json.load(open(OLD))

A='antara';D='detik';K='kompas';C='cnbc';KT='kontan';B='bisnis';T='tempo';L='liputan6';CN='cnn';KU='kumparan';KD='katadata';TI='tirto';R='republika';AJ='aljazeera';BL='bloomberg'

def a(o,t,u,pop=False): return {"o":o,"t":t,"u":u,"pop":pop}

T_ = []
def topic(id,label,scope,cat,group,focus,entities,summary,arts):
    T_.append(dict(id=id,label=label,scope=scope,cat=cat,group=group,focus=focus,entities=entities,summary=summary,articles=arts))

ANT='https://www.antaranews.com/'
DN='https://news.detik.com/berita/'
DF='https://finance.detik.com/'
LP='https://www.liputan6.com/news/read/'
RN='https://news.republika.co.id/berita/'
AJN='https://www.aljazeera.com/news/'

topic('makar','Kasus makar Listyo Sigit: tiga perwira polisi jadi tersangka baru, lima orang lingkar Istana diperiksa','id','hukum','politik',['politik'],
 ['Listyo Sigit','Bareskrim','Polri'],
 'Bareskrim menetapkan tiga tersangka baru dalam kasus dugaan makar Listyo Sigit dkk, yakni seorang jenderal bintang dua dan dua komisaris besar, serta memeriksa lima orang dari lingkar Istana. Penyidik juga mengungkap grup WhatsApp "Garda Melati" yang dipakai menghimpun informasi soal Presiden.',
 [a(C,'Polri Tetapkan 3 Tersangka Baru Kasus Makar Listyo Sigit, Ini Namanya','https://www.cnbcindonesia.com/news/20261215210521-4-794536/polri-tetapkan-3-tersangka-baru-kasus-makar-listyo-sigit-ini-namanya'),
  a(C,'Ini Peran 3 Tersangka Baru DM, RW, dan EP di Kasus Makar Listyo Sigit','https://www.cnbcindonesia.com/news/20261215212812-4-794537/ini-peran-3-tersangka-baru-dm-rw-dan-ep-di-kasus-makar-listyo-sigit'),
  a(D,"Tersangka Makar Bikin Grup WA 'Garda Melati', Himpun Info soal Presiden",DN+'d-8799879/tersangka-makar-bikin-grup-wa-garda-melati-himpun-info-soal-presiden'),
  a(D,'Bareskrim: 5 Orang Lingkar Istana Diperiksa Terkait Kasus Makar Listyo dkk',DN+'d-8799866/bareskrim-5-orang-lingkar-istana-diperiksa-terkait-kasus-makar-listyo-dkk'),
  a(A,'Polri tetapkan tiga polisi sebagai tersangka baru kasus makar',ANT+'berita/5922776/polri-tetapkan-tiga-polisi-sebagai-tersangka-baru-kasus-makar',True),
  a(K,'Peran Irjen Dedy Murti Haryadi di Kasus Makar: Ikut Rapat hingga Siapkan Kendaraan','https://nasional.kompas.com/read/2026/12/15/20530211/peran-irjen-dedy-murti-haryadi-di-kasus-makar-ikut-rapat-hingga-siapkan'),
  a(K,'3 Tersangka Anyar Kasus Makar, Garda Melati Disebut, Orang Istana Diperiksa','https://nasional.kompas.com/read/2026/12/16/05425561/3-tersangka-anyar-kasus-makar-garda-melati-disebut-orang-istana-diperiksa'),
  a(K,'Ini Fungsi Grup WhatsApp "Garda Melati" dalam Kasus Makar Listyo dkk','https://nasional.kompas.com/read/2026/12/16/07103751/ini-fungsi-grup-whatsapp-garda-melati-dalam-kasus-makar-listyo-cs'),
  a(B,'Bareskrim Tetapkan 3 Tersangka Baru Kasus Dugaan Makar: 1 Irjen dan 2 Kombes','https://kabar24.bisnis.com/read/20261215/16/2029891/bareskrim-tetapkan-3-tersangka-baru-kasus-dugaan-makar-1-irjen-dan-2-kombes'),
  a(T,'Dari Makar ke MBG, Benarkah Prabowo Mencampuri Kasus Listyo','https://www.tempo.co/hukum/dari-makar-ke-mbg-benarkah-prabowo-mencampuri-kasus-listyo-2310081'),
  a(R,'Bareskrim Polri Periksa Lima Pejabat Istana Terkait Kasus Makar',RN+'tq3zag484/bareskrim-polri-periksa-lima-pejabat-istana-terkait-kasus-makar')])

topic('g20','Hari terakhir KTT G20 Miami: Trump sorot Xi, Putin hadir, Prabowo bahas middle powers dan himpun investasi','world','geopolitik','politik',['politik','ekonomi'],
 ['G20','Prabowo','Trump','Xi Jinping','Putin'],
 'KTT G20 di Miami ditutup dengan pembahasan Ukraina, kecerdasan buatan, dan ketahanan energi; Trump menempatkan Xi Jinping di sorotan sementara sekutu AS tersisih, dan Putin memperingatkan risiko kekacauan. Prabowo memaparkan capaian ekonomi, berdiskusi dengan pemimpin MIKTA, dan diplomasinya disebut menghimpun potensi investasi hampir US$300 miliar.',
 [a(AJ,'Ukraine, AI, energy security dominate final day of G20 discussions',AJN+'2026/12/15/ukraine-ai-energy-security-dominate-final-day-of-g20-discussions'),
  a(D,'Foto KTT G20 Disorot: Trump-Xi di Depan, PM Inggris-Jepang Paling Belakang','https://news.detik.com/internasional/d-8798754/foto-ktt-g20-disorot-trump-xi-di-depan-pm-inggris-jepang-paling-belakang',True),
  a(A,'Momen Prabowo foto bersama pemimpin dunia di KTT G20 Miami AS',ANT+'berita/5921027/momen-prabowo-foto-bersama-pemimpin-dunia-di-ktt-g20-miami-as',True),
  a(A,'Prabowo dan pemimpin MIKTA berdiskusi bahas kekuatan "middle powers"',ANT+'berita/5922995/prabowo-dan-pemimpin-mikta-berdiskusi-bahas-kekuatan-middle-powers'),
  a(A,'Singapura desak anggota G20 tak ciptakan hambatan perdagangan baru',ANT+'berita/5921903/singapura-desak-anggota-g20-tak-ciptakan-hambatan-perdagangan-baru'),
  a(A,'Prabowo pamerkan capaian perekonomian RI di depan pimpinan negara G20',ANT+'video/5921675/prabowo-pamerkan-capaian-perekonomian-ri-di-depan-pimpinan-negara-g20'),
  a(BL,'Trump Elevates Xi to G20 Spotlight While Sidelining US Allies','https://www.bloomberg.com/news/articles/2026-12-15/trump-wraps-debut-g20-day-china-xi-miami-doral-florida-leaders'),
  a(BL,'Trump, Xi to Discuss AI Safety as G20 Leaders Warn of Risks','https://www.bloomberg.com/news/articles/2026-12-15/trump-xi-to-discuss-ai-guardrails-as-g20-leaders-warn-of-risks'),
  a(BL,'China Puts US Carmakers in Crosshairs Ahead of Xi-Trump Meeting','https://www.bloomberg.com/news/articles/2026-12-15/china-puts-us-carmakers-in-crosshairs-ahead-of-xi-trump-meeting'),
  a(C,'Putin Muncul di G20, Beri Warning Kekacauan-Singgung Perang Nuklir','https://www.cnbcindonesia.com/news/20261215064836-4-794160/putin-muncul-di-g20-beri-warning-kekacauan-singgung-perang-nuklir'),
  a(R,'Diplomasi Prabowo Himpun Potensi Investasi Hampir 300 Miliar Dolar AS','https://ekonomi.republika.co.id/berita/tq42ss416/diplomasi-prabowo-himpun-potensi-investasi-hampir-300-miliar-dolar-as')])

BBM_IHSG = a(KT,'IHSG Melemah Lagi, Wacana Pengurangan Subsidi BBM Jadi Sentimen Pasar','https://investasi.kontan.co.id/news/ihsg-melemah-lagi-wacana-pengurangan-subsidi-bbm-jadi-sentimen-pasar')
topic('hargabbm','Kabar kenaikan harga BBM subsidi hingga 30% pada 2027: pemerintah membantah, opsi tetap terbuka','id','energi','energi',['energi','ekonomi'],
 ['BBM subsidi','Pertamina','Bakom','Kemenkeu'],
 'Beredar kabar pemerintah akan menaikkan harga BBM bersubsidi hingga 30% pada 2027; Bakom dan Pertamina Patra Niaga menyatakan belum ada rencana, tetapi Wamenkeu menyebut opsi kenaikan Pertalite tetap ada. Wacana ini ikut menekan IHSG, di tengah beban subsidi energi yang membengkak akibat pelemahan kurs.',
 [a(D,'Bakom Buka Suara soal Kabar BBM Subsidi Naik 30% Tahun Depan',DF+'energi/d-8799671/bakom-buka-suara-soal-kabar-bbm-subsidi-naik-30-tahun-depan'),
  a(D,'Wamenkeu Bicara Kemungkinan Harga Pertalite Naik: Opsi Itu Ada',DF+'energi/d-8799436/wamenkeu-bicara-kemungkinan-harga-pertalite-naik-opsi-itu-ada'),
  a(D,'Video: Kurs Melemah Bikin Subsidi Energi Bengkak Melampaui Pagu APBN','https://20.detik.com/detikupdate/20261215-261215067/video-kurs-melemah-bikin-subsidi-energi-bengkak-melampaui-pagu-apbn'),
  a(KD,'Pemerintah Dikabarkan Bakal Naikkan Harga BBM Bersubsidi hingga 30% pada 2027','https://katadata.co.id/berita/energi/6b21062e11541/pemerintah-dikabarkan-bakal-naikkan-harga-bbm-bersubsidi-hingga-30-pada-2027',True),
  a(A,'Pertamina Patra Niaga tanggapi isu kenaikan harga BBM pada 2027',ANT+'video/5922917/pertamina-patra-niaga-tanggapi-isu-kenaikan-harga-bbm-pada-2027'),
  a(TI,'Bakom Sebut Belum Ada Rencana Kenaikan Harga BBM pada 2027','https://tirto.id/bakom-sebut-belum-ada-rencana-kenaikan-harga-bbm-pada-2027-ieSz'),
  BBM_IHSG,
  a(B,'Pemerintah akan Bayar Subsidi-Kompensasi Rp100 Triliun Lebih ke Pertamina-PLN Desember 2027','https://ekonomi.bisnis.com/read/20261215/9/2029658/pemerintah-akan-bayar-subsidi-kompensasi-rp100-triliun-lebih-ke-pertamina-pln-desember-2027')])

topic('nataru','Persiapan angkutan libur Nataru: pelabuhan alternatif, lintasan feri baru, tol gratis, dan modifikasi cuaca','id','sosial','umum',[],
 ['Nataru','Pelindo','ASDP'],
 'Menjelang libur Natal dan Tahun Baru, Pelindo menyiapkan pelabuhan alternatif, ASDP membuka lintasan Jawa-Bali baru dan memberi diskon tiket feri, serta Tol Palembang-Betung dibuka gratis. BNPB menyiapkan modifikasi cuaca di Sumatera, sementara otoritas pelabuhan mengingatkan penipuan tiket kapal.',
 [a(D,'Pelindo Siapkan Pelabuhan Alternatif untuk Urai Kepadatan Nataru',DN+'d-8799880/pelindo-siapkan-pelabuhan-alternatif-untuk-urai-kepadatan-nataru'),
  a(D,'ASDP Buka 2 Lintasan Penyeberangan Baru Jawa-Bali, Cegah Penumpukan saat Nataru',DF+'berita-ekonomi-bisnis/d-8799554/asdp-buka-2-lintasan-penyeberangan-baru-jawa-bali-cegah-penumpukan-saat-nataru'),
  a(D,'Ada Diskon Tiket Kapal Feri 21% Selama Nataru, Berlaku di 7 Lintasan',DF+'infrastruktur/d-8799816/ada-diskon-tiket-kapal-feri-21-selama-nataru-berlaku-di-7-lintasan'),
  a(D,'Buruan! Tiket Kapal Diskon 30% Nataru Masih Tersisa Banyak',DF+'berita-ekonomi-bisnis/d-8799883/buruan-tiket-kapal-diskon-30-nataru-masih-tersisa-banyak'),
  a(TI,'Pelindo Siapkan Pelabuhan Alternatif Hadapi Lonjakan Arus Nataru','https://tirto.id/pelindo-siapkan-pelabuhan-alternatif-hadapi-lonjakan-arus-nataru-ieSn'),
  a(A,'Urai kemacetan Jalintim saat libur akhir tahun, Tol Palembang-Betung sepanjang 69,19 km resmi dibuka gratis',ANT+'foto/5922665/urai-kemacetan-jalintim-saat-libur-akhir-tahun-tol-palembang-betung-sepanjang-6919-km-resmi-dibuka-gratis'),
  a(A,'Kesiapan untuk kelancaran mobilitas masyarakat libur Natal 2026',ANT+'infografik/5920195/kesiapan-untuk-kelancaran-mobilitas-masyarakat-libur-natal-2026'),
  a(R,'Tol Palembang-Betung Dibuka Gratis untuk Dukung Kelancaran Arus Libur Nataru','https://visual.republika.co.id/berita/tq3hfe375/tol-palembangbetung-dibuka-gratis-untuk-dukung-kelancaran-arus-libur-nataru'),
  a(KD,'ASDP Tetapkan Sejumlah Syarat Agar Mobil Listrik Bisa Naik Kapal Penyebrangan','https://katadata.co.id/berita/industri/6b213e432aabe/asdp-tetapkan-sejumlah-syarat-agar-mobil-listrik-bisa-naik-kapal-penyebrangan'),
  a(K,'Jelang Nataru, BNPB Siapkan Modifikasi Cuaca di Sumatera, Ini Wilayah yang Diwaspadai','https://regional.kompas.com/read/2026/12/15/075203078/jelang-nataru-bnpb-siapkan-modifikasi-cuaca-di-sumatera-ini-wilayah-yang'),
  a(K,'Rawan Penipuan Tiket Kapal Nataru, KSOP Samarinda Minta Operator Buat Kanal Resmi','https://regional.kompas.com/read/2026/12/15/181539778/rawan-penipuan-tiket-kapal-nataru-ksop-samarinda-minta-operator-buat-kanal'),
  a(T,'Apa Akibatnya Jika Truk Dibatasi Selama Libur Akhir Tahun','https://www.tempo.co/ekonomi/apa-akibatnya-jika-truk-dibatasi-selama-libur-akhir-tahun-2310093')])

topic('narkoba','Kartel narkoba "Bad Boy": Adly Fairuz dijerat pasal berlapis, 12 polisi diusut Propam','id','hukum','umum',[],
 ['Adly Fairuz','Polri','BNN'],
 'Pesinetron Adly Fairuz ditangkap dan dijerat pasal berlapis karena diduga terlibat jaringan narkoba Malaysia-Indonesia "Bad Boy", termasuk menerima Rp10 miliar dari bandar. Sesuai arahan Kapolri, 12 polisi diperiksa Propam terkait bandar tersebut, dan DPR mengapresiasi pembongkaran kartel 1,68 ton sabu di Kalimantan Timur.',
 [a(CN,'VIDEO: Adly Fairuz Diduga Terlibat Jaringan Narkoba Internasional','https://www.cnnindonesia.com/tv/20261215114135-400-1438997/video-adly-fairuz-diduga-terlibat-jaringan-narkoba-internasional'),
  a(D,'Jejak Adly Fairuz yang Terseret Kartel Narkoba, Dulu Gagal di Pileg & Pilkada',DN+'d-8798768/jejak-adly-fairuz-yang-terseret-kartel-narkoba-dulu-gagal-di-pileg-pilkada',True),
  a(D,"Sesuai Arahan Kapolri, 12 Polisi Diusut Propam Terkait Bandar Narkoba 'Maboy'!",DN+'d-8799159/sesuai-arahan-kapolri-12-polisi-diusut-propam-terkait-bandar-narkoba-maboy',True),
  a(R,"Pesinetron Adly Fairuz Ikut Ditangkap Terkait Kartel Narkoba 'Bad Boy', Bareskrim Beberkan Perannya",'https://ameera.republika.co.id/berita/tq33ns409/pesinetron-adly-fairuz-ikut-ditangkap-terkait-kartel-narkoba-bad-boy-bareskrim-beberkan-perannya'),
  a(R,'BNN Jerat Selebritas Adly Fairuz Pasal Berlapis Terkait Bandar Narkoba',RN+'tq3xzh484/bnn-jerat-selebritas-adly-fairuz-pasal-berlapis-terkait-bandar-narkoba'),
  a(R,'Menyusuri Jalur Narkoba Malaysia-Indonesia','https://analisis.republika.co.id/berita/tq3yr6393/menyusuri-jalur-narkoba-malaysiaindonesia'),
  a(T,'Peran Adly Fairuz dalam Kasus Jaringan Narkoba Malaysia-RI','https://www.tempo.co/hukum/peran-adly-fairuz-dalam-kasus-jaringan-narkoba-malaysia-ri-2310245'),
  a(A,'Anggota DPR apresiasi Kapolri bongkar kartel 1,68 ton sabu di Kaltim',ANT+'berita/5922605/anggota-dpr-apresiasi-kapolri-bongkar-kartel-168-ton-sabu-di-kaltim')])

IRISR1 = a(TI,'Reaksi Iran Usai Eisenkot Jadi PM Israel Gantikan Netanyahu','https://tirto.id/reaksi-iran-usai-eisenkot-jadi-pm-israel-gantikan-netanyahu-ieRV')
IRISR2 = a(A,'Teheran peringatkan pemimpin baru Israel agar tak serang Iran',ANT+'berita/5921270/teheran-peringatkan-pemimpin-baru-israel-agar-tak-serang-iran')
topic('iran','Perang Iran-AS: Teheran bergerak menembus blokade laut, kapal LNG Qatar terkena di Hormuz','world','geopolitik','politik',['politik','energi'],
 ['Iran','Amerika Serikat','Israel','Selat Hormuz'],
 'Iran menyatakan langkah untuk menetralkan blokade laut AS sedang berjalan dan mengancam kapal perang AS yang mendekat, sementara sebuah kapal pengangkut LNG Qatar terkena benda tak dikenal di Selat Hormuz. Di sisi lain Teheran menyatakan bersedia berunding bila ada jaminan tidak diserang dan memperingatkan pemimpin baru Israel.',
 [a(AJ,'Iran says steps to neutralise US naval blockade are underway',AJN+'liveblog/2026/12/16/iran-war-live-tehran-moves-to-break-the-blockade-as-orders-go-out'),
  a(AJ,'Iran war updates: Vessels hit in Hormuz; Houthi missile downed near Riyadh',AJN+'liveblog/2026/12/15/iran-war-live-rezaei-threatens-to-hit-any-location-used-for-us-attacks'),
  a(AJ,"Qatar LNG carrier hit by 'unidentified object' in Strait of Hormuz",AJN+'2026/12/15/qatar-lng-gas-carrier-hit-by-unidentified-object-in-strait-of-hormuz'),
  a(D,'Iran Mau Porak-porandakan Blokade: Kapal AS Mendekat, Siap-siap Disikat','https://news.detik.com/internasional/d-8799085/iran-mau-porak-porandakan-blokade-kapal-as-mendekat-siap-siap-disikat',True),
  a(A,'Iran bersedia negosiasi damai dengan AS jika dijamin tidak diserang',ANT+'berita/5921402/iran-bersedia-negosiasi-damai-dengan-as-jika-dijamin-tidak-diserang',True),
  IRISR2, IRISR1,
  a(R,'Empat Syarat Wujudkan Perdamaian di Timur Tengah, Iran Bukan Musuh Abadi Negara Arab?',RN+'tq48zn320/empat-syarat-wujudkan-perdamaian-di-timur-tengah-iran-bukan-musuh-abadi-negara-arab')])

topic('papua','Pemulihan Wamena: Rp790 miliar untuk rumah dan gereja, Rp1,9 triliun jalan Papua, penyebar hoaks diminta dihukum','id','politik','politik',['politik'],
 ['Wapres Amran','Prabowo','Papua','Wamena'],
 'Pemerintah menganggarkan Rp790 miliar untuk memperbaiki rumah, gereja, dan infrastruktur di Wamena serta menyiapkan tambahan Rp1,9 triliun untuk jalan di Papua. Wapres Amran memimpin rapat percepatan pemulihan dan meminta penyebar hoaks pemicu kerusuhan dihukum berat, sementara aparat masih bersiaga di kantor PBB Jakarta usai demo mahasiswa Papua.',
 [a(L,'Pesan Tegas Amran untuk Penyebar Hoaks Pemicu Rusuh Papua',LP+'8354534/pesan-tegas-amran-untuk-penyebar-hoaks-pemicu-rusuh-papua'),
  a(L,'Ribuan Aparat Masih Siaga di Kantor PBB Usai Demo Mahasiswa Papua',LP+'8354597/ribuan-aparat-masih-siaga-di-kantor-pbb-usai-demo-mahasiswa-papua'),
  a(A,'Wapres minta penyebar hoaks pemicu kericuhan di Wamena dihukum berat',ANT+'video/5922686/wapres-minta-penyebar-hoaks-pemicu-kericuhan-di-wamena-dihukum-berat'),
  a(A,'Pemerintah siapkan Rp790 M untuk perbaikan infrastruktur di Wamena',ANT+'video/5921861/pemerintah-siapkan-rp790-m-untuk-perbaikan-infrastruktur-di-wamena'),
  a(KD,'Dipimpin Wapres Amran, Dirut BULOG Ikuti Rapat Percepatan Pemulihan Wamena','https://katadata.co.id/berita/daerah/6b213160e0320/dipimpin-wapres-amran-dirut-bulog-ikuti-rapat-percepatan-pemulihan-wamena'),
  a(R,'Perbaiki Rumah Hingga Gereja di Papua, Wapres Amran Anggarkan Rp 790 Miliar',RN+'tq48yi484/perbaiki-rumah-hingga-gereja-di-papua-wapres-amran-anggarkan-rp-790-miliar'),
  a(R,'Wapres Amran Siapkan Tambahan Rp1,9 Triliun untuk Bangun Jalan di Papua','https://ekonomi.republika.co.id/berita/tq47ou416/wapres-amran-siapkan-tambahan-rp19-triliun-untuk-bangun-jalan-di-papua'),
  a(B,'Prabowo Siapkan Rp1,9 Triliun untuk Bangun Infrastruktur Jalan di Papua','https://ekonomi.bisnis.com/read/20261215/47/2029745/prabowo-siapkan-rp19-triliun-untuk-bangun-infrastruktur-jalan-di-papua')])

topic('ihsg','IHSG melemah tiga hari beruntun ke 5.120, sempat anjlok 2% di sesi pagi','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','investor asing'],
 'IHSG ditutup turun hampir 1% ke level 5.120 pada Selasa, pelemahan tiga hari berturut-turut setelah sempat anjlok 2% di pagi hari, mengikuti bursa Asia dan prospek kebijakan moneter global yang ketat. Saham bank besar menjadi pemberat dan asing melepas sejumlah saham.',
 [a(C,'IHSG Ditutup Melemah Nyaris 1% ke Level 5.120','https://www.cnbcindonesia.com/market/20261215160400-17-794443/ihsg-ditutup-melemah-nyaris-1-ke-level-5120'),
  a(C,'Breaking! IHSG Anjlok 2%, Ini Penyebabnya','https://www.cnbcindonesia.com/market/20261215095808-17-794228/breaking-ihsg-anjlok-2-ini-penyebabnya'),
  a(C,'IHSG Dibuka Hijau, Menguat 0,11% ke Level 5.176,12','https://www.cnbcindonesia.com/market/20261215085637-17-794194/ihsg-dibuka-hijau-menguat-011-ke-level-517612'),
  a(C,'IHSG Nyaris Turun 1%, Asing lepas 10 Saham Ini','https://www.cnbcindonesia.com/market/20261216065045-17-794566/ihsg-nyaris-turun-1-asing-lepas-10-saham-ini'),
  a(C,'Bursa Asia Dibuka Merah Terseret Wall Street, Kospi Longsor 1,35%','https://www.cnbcindonesia.com/market/20261215075634-17-794179/bursa-asia-dibuka-merah-terseret-wall-street-kospi-longsor-135'),
  BBM_IHSG,
  a(KT,'IHSG Turun 3 Hari Berturut-turut, Cek Saham Net Buy Terbesar Asing, Selasa (15/12)','https://investasi.kontan.co.id/news/ihsg-turun-3-hari-berturut-turut-cek-saham-net-buy-terbesar-asing-selasa-1512'),
  a(KT,'Daftar Saham LQ45 PER Terendah & Tertinggi (15 Desember 2026), DEWA dan AMRT Tertekan','https://investasi.kontan.co.id/news/daftar-saham-lq45-per-terendah-tertinggi-15-desember-2026-dewa-dan-amrt-tertekan'),
  a(A,'IHSG melemah ikuti Asia imbas prospek kebijakan moneter global ketat',ANT+'berita/5921333/ihsg-melemah-ikuti-asia-imbas-prospek-kebijakan-moneter-global-ketat',True),
  a(KD,'Sinyal IHSG Jelang Akhir Tahun, Saham Bank Jumbo BBRI, BBCA, BMRI Ramai Diburu','https://katadata.co.id/finansial/bursa/6b211f6dd1625/sinyal-ihsg-jelang-akhir-tahun-saham-bank-jumbo-bbri-bbca-bmri-ramai-diburu'),
  a(B,'Rekomendasi Saham dan Pergerakan IHSG Hari Ini Rabu 16 Desember 2026','https://market.bisnis.com/read/20261216/7/2029918/rekomendasi-saham-dan-pergerakan-ihsg-hari-ini-rabu-16-desember-2026')])

topic('judol','Sindikat judi online enam negara: 279 WNA tersangka dilimpahkan dan dicegah seumur hidup','id','hukum','umum',[],
 ['Bareskrim','Imigrasi','279 WNA'],
 'Bareskrim melimpahkan 279 warga negara asing tersangka jaringan judi online lintas enam negara yang dibongkar di Jakarta ke kejaksaan. Imigrasi mencegah mereka seumur hidup, dan para tersangka terancam hukuman hingga sembilan tahun penjara.',
 [a(L,'Imigrasi Cegah Seumur Hidup 279 WNA Tersangka Judi Online',LP+'8354753/imigrasi-cegah-seumur-hidup-279-wna-tersangka-judi-online'),
  a(KD,'Jaringan Judol 6 Negara Terbongkar di Jakarta, 279 WNA Terancam 9 Tahun Penjara','https://katadata.co.id/digital/teknologi/6b211bd750898/jaringan-judol-6-negara-terbongkar-di-jakarta-279-wna-terancam-9-tahun-penjara'),
  a(A,'Bareskrim limpahkan 279 WNA tersangka judol ke Kejari Jakbar',ANT+'video/5922698/bareskrim-limpahkan-279-wna-tersangka-judol-ke-kejari-jakbar'),
  a(C,'Polri Limpahkan 279 WNA Tersangka Judol Internasional ke Kejagung','https://www.cnbcindonesia.com/tech/20261215143308-37-794393/polri-limpahkan-279-wna-tersangka-judol-internasional-ke-kejagung'),
  a(KU,'Foto: Sindikat Judol Internasional Terbongkar, 279 WNA Jadi Tersangka','https://kumparan.com/magang-foto/foto-sindikat-judol-internasional-terbongkar-279-wna-jadi-tersangka-28ljP3dHuk3')])

topic('cuaca','Hujan deras picu banjir dan longsor di Jakarta, Bogor, dan Bandung Raya','id','sosial','umum',[],
 ['BMKG','Jakarta','Bogor','Bandung'],
 'Hujan lebat merendam 15 RT di Jakarta dan permukiman di Kebon Pala, membuat Kali Pesanggrahan meluap di Cilebut, serta memicu longsor parkiran wisma di Bogor. Di Bandung Raya ratusan rumah terendam dan longsor terjadi di empat wilayah, sementara BMKG memperingatkan cuaca ekstrem di Jakarta.',
 [a(D,'Kali Pasanggrahan Meluap, 35 Rumah di Cilebut Bogor Terendam Banjir',DN+'d-8799952/kali-pasanggrahan-meluap-35-rumah-di-cilebut-bogor-terendam-banjir'),
  a(D,'Detik-detik Parkiran Wisma di Bogor Longsor Timbun 5 Motor',DN+'d-8799956/detik-detik-parkiran-wisma-di-bogor-longsor-timbun-5-motor'),
  a(D,'Parkiran Wisma di Bogor Longsor dan Timbun 5 Motor, Mobil Nyaris Terjun',DN+'d-8799863/parkiran-wisma-di-bogor-longsor-dan-timbun-5-motor-mobil-nyaris-terjun'),
  a(B,'Cuaca Ekstrem Kepung Bandung Raya: Ratusan Rumah Terendam Banjir, Longsor di 4 Wilayah','https://bandung.bisnis.com/read/20261215/549/2029767/cuaca-ekstrem-kepung-bandung-raya-ratusan-rumah-terendam-banjir-longsor-di-4-wilayah'),
  a(K,'BMKG Peringatkan Cuaca Ekstrem di Jakarta Hari Ini, Hujan Guyur 6 Wilayah','https://megapolitan.kompas.com/read/2026/12/16/06192541/bmkg-peringatkan-cuaca-ekstrem-di-jakarta-hari-ini-hujan-guyur-6-wilayah'),
  a(CN,'Banjir Rendam 15 RT di Jakarta Imbas Guyuran Hujan Deras','https://www.cnnindonesia.com/nasional/20261216105254-20-1439452/banjir-rendam-15-rt-di-jakarta-imbas-guyuran-hujan-deras'),
  a(KU,'Foto: Air Setinggi 1 Meter Rendam Permukiman Warga Kebon Pala','https://kumparan.com/magang-foto/foto-air-setinggi-1-meter-rendam-permukiman-warga-kebon-pala-28lgnOLQmQ0')])

topic('silva','Kasus pembunuhan Silva di Malang: rencana sidang tertutup dikritik DPR, Komnas HAM turun tangan','id','hukum','umum',[],
 ['Silva','Komisi III DPR','Komnas HAM'],
 'Rencana sidang tertutup bagi empat terdakwa pembunuhan Silva, korban perundungan di Malang, membuat ibu korban menangis dan dikritik Komisi III DPR yang khawatir hukuman ringan. Kuasa hukum keluarga menyebut enam orang lain diduga juga dianiaya, dan Komnas HAM memantau kasus ini ke Dinas Pendidikan Jatim.',
 [a(L,'Habiburokhman Khawatir Terdakwa Kasus Silva Hanya Dihukum Setengah',LP+'8354635/habiburokhman-khawatir-terdakwa-kasus-silva-hanya-dihukum-setengah'),
  a(L,'Sidang Pembunuhan Silva Digelar Tertutup, Begini Reaksi Sang Ibu',LP+'8354559/sidang-pembunuhan-silva-digelar-tertutup-begini-reaksi-sang-ibu'),
  a(L,'Hotman Ungkap 6 Orang Diduga Juga Dianiaya Terdakwa Pembunuhan Silva',LP+'8354550/hotman-ungkap-6-orang-diduga-juga-dianiaya-terdakwa-pembunuhan-silva'),
  a(D,'Ibu Silva Nangis Saat Tahu Sidang 4 Pelaku Pembunuhan Anaknya Bakal Tertutup',DN+'d-8799130/ibu-silva-nangis-saat-tahu-sidang-4-pelaku-pembunuhan-anaknya-bakal-tertutup',True),
  a(CN,'Komisi III DPR Kritik Rencana Sidang Tertutup Kasus Perundungan Malang','https://www.cnnindonesia.com/nasional/20261215114430-32-1438999/komisi-iii-dpr-kritik-rencana-sidang-tertutup-kasus-perundungan-malang'),
  a(A,'Pantau kasus Silva, Komnas HAM temui Disdik Jatim',ANT+'berita/5922602/pantau-kasus-silva-komnas-ham-temui-disdik-jatim')])

topic('bbmnataru','Pertamina tambah pasokan Pertalite dan solar, siagakan 1.848 SPBU 24 jam untuk Nataru','id','energi','energi',['energi'],
 ['Pertamina','Nataru'],
 'Pertamina Patra Niaga menambah pasokan Pertalite dan solar, menyiagakan 1.848 SPBU selama 24 jam, serta menyiapkan motoris BBM dan tangki modular untuk mengantisipasi lonjakan konsumsi saat libur Natal dan Tahun Baru.',
 [a(C,'Pertamina Siapkan Motoris BBM-Tangki Modular di Nataru, Ini Rinciannya','https://www.cnbcindonesia.com/news/20261215182221-4-794509/pertamina-siapkan-motoris-bbm-tangki-modular-di-nataru-ini-rinciannya'),
  a(D,'Pertamina Patra Niaga Siapkan Pasokan BBM Jelang Libur Nataru',DF+'energi/d-8799869/pertamina-patra-niaga-siapkan-pasokan-bbm-jelang-libur-nataru'),
  a(D,'1.848 SPBU Siaga 24 Jam, Ini Strategi Pertamina Hadapi Libur Nataru',DF+'energi/d-8799570/1-848-spbu-siaga-24-jam-ini-strategi-pertamina-hadapi-libur-nataru'),
  a(KD,'Pertamina Tambah Pasokan Pertalite dan Solar Jelang Nataru','https://katadata.co.id/berita/energi/6b21261488c95/pertamina-tambah-pasokan-pertalite-dan-solar-jelang-nataru'),
  a(T,'Pertamina Pastikan Ketersediaan Stok BBM saat Libur','https://www.tempo.co/ekonomi/pertamina-pastikan-ketersediaan-stok-bbm-saat-libur-2310293')])

topic('israel','Israel di bawah PM Eisenkot: serangan ke Gaza berlanjut, Uni Eropa desak hentikan kekerasan sambil siapkan pemulihan hubungan','world','geopolitik','politik',['politik'],
 ['Israel','Eisenkot','Uni Eropa','Palestina'],
 'Uni Eropa mendesak Israel menghentikan kekerasan di Tepi Barat dan Gaza, meski Brussel juga menyiapkan pemulihan hubungan dengan pemerintahan baru Eisenkot. Media mencatat serangan di Gaza tidak berhenti dengan 33 orang tewas dalam sepekan, sementara Iran memperingatkan pemimpin baru Israel.',
 [a(A,'Uni Eropa desak Israel hentikan kekerasan di Tepi Barat dan Jalur Gaza',ANT+'berita/5922992/uni-eropa-desak-israel-hentikan-kekerasan-di-tepi-barat-dan-jalur-gaza'),
  a(AJ,"EU and Israel to reset ties as Kallas says new government 'wants change'",AJN+'2026/12/15/eu-and-israel-to-reset-ties-kallas-says-new-government-wants-change'),
  a(R,'Eisenkot Sama Saja dengan Netanyahu Soal Gaza: Serangan tak Berhenti, 33 Terbunuh dalam Sepekan',RN+'tq41vq409/eisenkot-sama-saja-dengan-netanyahu-soal-gaza-serangan-tak-berhenti-33-terbunuh-dalam-sepekan'),
  IRISR1, IRISR2])

topic('rusukr','Rusia-Ukraina gelar pertukaran tawanan terbesar dan sepakati gencatan senjata masa liburan','world','geopolitik','politik',['politik'],
 ['Rusia','Ukraina','Putin'],
 'Rusia dan Ukraina melakukan pertukaran tawanan perang terbesar sejak perang dimulai, dan Ukraina mengonfirmasi tiga gencatan senjata selama masa liburan. Namun Putin dilaporkan menargetkan merebut seluruh Donbas pada Juni.',
 [a(AJ,'Russia and Ukraine conduct largest prisoner swap of war',AJN+'2026/12/15/russia-and-ukraine-conduct-largest-prisoner-swap-of-war'),
  a(R,'Rusia dan Ukraina Gelar Pertukaran Tawanan Perang Terbesar',RN+'tq43sv484/rusia-dan-ukraina-gelar-pertukaran-tawanan-perang-terbesar'),
  a(A,'Ukraina konfirmasi tiga gencatan senjata masa liburan dengan Rusia',ANT+'berita/5921792/ukraina-konfirmasi-tiga-gencatan-senjata-masa-liburan-dengan-rusia'),
  a(BL,'Putin Tells Aides He’ll Take All of Ukraine’s Donbas by June','https://www.bloomberg.com/news/articles/2026-12-15/putin-tells-aides-he-ll-take-all-of-ukraine-s-donbas-by-june')])

topic('amran','Amran pamit dari Kementan, tanggapi guyonan rangkap jabatan, dan digugat ke MK soal pemilihannya sebagai Wapres','id','politik','politik',['politik'],
 ['Wapres Amran','Kementan','MK'],
 'Andi Amran Sulaiman berpamitan dan meminta maaf kepada jajaran Kementerian Pertanian setelah menjadi Wapres, serta menanggapi guyonan Prabowo soal Wapres merangkap Mentan. Dua warga mengajukan uji materi ke Mahkamah Konstitusi agar pemilihan Amran sebagai Wapres dinyatakan inkonstitusional.',
 [a(A,'Amran minta maaf ke jajaran Kementan saat jadi Menteri Pertanian',ANT+'video/5921702/amran-minta-maaf-ke-jajaran-kementan-saat-jadi-menteri-pertanian'),
  a(KU,'Foto: Momen Amran Peluk dan Minta Maaf ke Pegawai Kementan','https://kumparan.com/syawal-darisman/foto-momen-amran-peluk-dan-minta-maaf-ke-pegawai-kementan-28lhPQcg4U5'),
  a(CN,'Amran Respons Guyon Prabowo soal Wapres Merangkap Mentan','https://www.cnnindonesia.com/ekonomi/20261215104148-92-1438958/amran-respons-guyon-prabowo-soal-wapres-merangkap-mentan'),
  a(K,'2 WNI Minta MK Nyatakan Pemilihan Amran sebagai Wapres Inkonstitusional','https://nasional.kompas.com/read/2026/12/15/18305231/2-wni-minta-mk-nyatakan-pemilihan-amran-sebagai-wapres-inkonstitusional')])

topic('rupiah','Rupiah menguat tipis ke kisaran Rp18.400-an menjelang pengumuman BI-Rate','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','Bank Indonesia'],
 'Rupiah bergerak menguat tipis pada Selasa di tengah lonjakan imbal hasil SUN dan sikap menunggu pasar, lalu kembali menguat ke sekitar Rp18.400 per dolar AS pada Rabu pagi menjelang pengumuman hasil Rapat Dewan Gubernur Bank Indonesia.',
 [a(KT,'Kurs Rupiah Menguat di Tengah Lonjakan Yield SUN, Selasa (15/12)','https://pusatdata.kontan.co.id/news/kurs-rupiah-menguat-di-tengah-lonjakan-yield-sun-selasa-1512'),
  a(B,'Rupiah Hari Ini Dibuka Menguat Tipis ke Rp18.430 per Dolar AS','https://market.bisnis.com/read/20261215/93/2029640/rupiah-hari-ini-dibuka-menguat-tipis-ke-rp18430-per-dolar-as'),
  a(C,'Rupiah Ditutup ke Posisi Rp18.410 per Dolar AS','https://www.cnbcindonesia.com/market/20261215150224-17-794409/rupiah-ditutup-ke-posisi-rp18410-per-dolar-as'),
  a(K,'Rupiah Menguat ke Rp 18.400 Per Dollar AS Jelang Pengumuman BI Rate','https://money.kompas.com/read/2026/12/16/092445026/rupiah-menguat-ke-rp-18400-per-dollar-as-jelang-pengumuman-bi-rate')])

topic('avengers','Demam "Avengers: Doomsday": premiere dunia, format IMAX, dan rumor pemeran Doctor Doom','world','hiburan','umum',[],
 ['Avengers: Doomsday','Marvel'],
 'Film "Avengers: Doomsday" menggelar premiere dunia di Los Angeles dan ramai dibicarakan, mulai dari insiden streamer yang berteriak ke para pemeran, perbandingan format IMAX, hingga jawaban sutradara soal rumor Cillian Murphy sebagai Doctor Doom.',
 [a(D,'Streamer Kai Cenat Teriak ke Cast Avengers: Doomsday, RDJ Langsung Matikan Live','https://www.detik.com/pop/movie/d-8798801/streamer-kai-cenat-teriak-ke-cast-avengers-doomsday-rdj-langsung-matikan-live',True),
  a(A,'IMAX vs Infinity Vision, apa bedanya untuk Avengers: Doomsday?',ANT+'berita/5921135/imax-vs-infinity-vision-apa-bedanya-untuk-avengers-doomsday',True),
  a(R,'Sutradara Avengers: Doomsday Jawab Rumor Keterlibatan Cillian Murphy sebagai Doctor Doom','https://ameera.republika.co.id/berita/tq34o7425/sutradara-avengers-doomsday-jawab-rumor-keterlibatan-cillian-murphy-sebagai-doctor-doom'),
  a(KU,"Foto: Bintang MCU Hadiri World Premiere 'Avengers: Doomsday' di Los Angeles",'https://kumparan.com/syawal-darisman/foto-bintang-mcu-hadiri-world-premiere-avengers-doomsday-di-los-angeles-28ljUUvcOhT')])

topic('haji','Persiapan haji 2027: BPKH transfer Rp12 triliun, 17 calon petugas gugur saat diklat','id','sosial','umum',[],
 ['Kemenhaj','BPKH'],
 'BPKH mentransfer hampir Rp12 triliun untuk penyelenggaraan ibadah haji 2027 dan Kemenhaj menargetkan pembayaran layanan sebelum akhir tahun. Menteri Haji mengungkap 17 calon petugas gugur saat diklat, dan jemaah diimbau menyiapkan fisik karena musim haji 2027 masih jatuh di musim panas.',
 [a(K,'Menhaj Ungkap 17 Petugas Haji 2027 Gugur Saat Diklat, Mayoritas karena Sakit','https://nasional.kompas.com/read/2026/12/15/10235731/menhaj-ungkap-17-petugas-haji-2027-gugur-saat-diklat-mayoritas-karena-sakit'),
  a(TI,'Haji 2027 Masih Musim Panas, Jemaah Diimbau Mempersiapkan Fisik','https://tirto.id/haji-2027-masih-musim-panas-jemaah-diimbau-mempersiapkan-fisik-ieRr'),
  a(R,'BPKH Transfer Hampir Rp12 Triliun untuk Penyelenggaraan Ibadah Haji 2027','https://republika.co.id/page/shorts/yt-tq3fr21981478980/bpkh-transfer-hampir-rp12-triliun-untuk-penyelenggaraan-ibadah-haji-2027'),
  a(R,'Kemenhaj Targetkan Pembayaran Layanan Haji pada Akhir Tahun 2026','https://republika.co.id/page/shorts/yt-tq41a1514914839/kemenhaj-targetkan-pembayaran-layanan-haji-pada-akhir-tahun-2026'),
  a(R,'Sugiono Petugas Haji Harus Memastikan Kekhusyukan Ibadah Jamaah','https://republika.co.id/page/shorts/yt-tq41a71927632732/sugiono-petugas-haji-harus-memastikan-kekhusyukan-ibadah-jamaah'),
  a(R,'M Rahul Dorong Percepatan Embarkasi Haji Pekanbaru, Target Mulai 2027','https://daerah.republika.co.id/berita/tq47lk456/m-rahul-dorong-percepatan-embarkasi-haji-pekanbaru-target-mulai-2027')])

topic('marapi','Gunung Marapi di Sumatera Barat erupsi, semburkan abu setinggi 2,2 km','id','sosial','umum',[],
 ['Gunung Marapi','PVMBG'],
 'Gunung Marapi di Sumatera Barat erupsi pada Selasa sore dengan kolom abu setinggi sekitar 2.200 meter; status gunung tetap Waspada dan warga diminta menjauhi radius bahaya.',
 [a(A,'Gunung Marapi Sumbar erupsi setinggi 2,2 kilometer Selasa sore',ANT+'berita/5922389/gunung-marapi-sumbar-erupsi-setinggi-22-kilometer-selasa-sore'),
  a(C,'Gunung Marapi di Sumbar Erupsi, Status Waspada dan Warga Diminta Ini','https://www.cnbcindonesia.com/news/20261215193822-4-794529/gunung-marapi-di-sumbar-erupsi-status-waspada-dan-warga-diminta-ini'),
  a(CN,'Gunung Marapi di Sumbar Erupsi, Semburkan Abu Setinggi 2.200 Meter','https://www.cnnindonesia.com/nasional/20261215191428-20-1439254/gunung-marapi-di-sumbar-erupsi-semburkan-abu-setinggi-2200-meter')])

topic('iklim','Prospek iklim BMKG: El Nino mereda, 2027 diperkirakan lebih basah, risiko karhutla tetap tinggi','id','sosial','umum',[],
 ['BMKG','El Nino'],
 'BMKG memaparkan kapan fenomena El Nino berakhir dan memperkirakan 2027 akan lebih basah sehingga sejumlah wilayah diminta bersiaga, sementara pakar mengingatkan El Nino dan kerusakan ekosistem memperbesar risiko kebakaran hutan dan lahan.',
 [a(CN,'Kapan Fenomena El Nino Berakhir? Ini Kata BMKG','https://www.cnnindonesia.com/teknologi/20261215113428-641-1438993/kapan-fenomena-el-nino-berakhir-ini-kata-bmkg'),
  a(C,'BMKG Ungkap 2027 RI Bakal Lebih Basah-Minta Wilayah Ini Siap Siaga','https://www.cnbcindonesia.com/news/20261215162245-4-794465/bmkg-ungkap-2027-ri-bakal-lebih-basah-minta-wilayah-ini-siap-siaga'),
  a(R,'El Nino dan Kerusakan Ekosistem Turut Perbesar Risiko Karhutla',RN+'tq49yn484/el-nino-dan-kerusakan-ekosistem-turut-perbesar-risiko-karhutla')])

topic('ubs','UBS terseret kasus penyelundupan emas Rp2,2 triliun dari produsen RI ke New York','world','hukum','ekonomi',['ekonomi'],
 ['UBS','emas'],
 'Bank Swiss UBS terseret kasus penyelundupan emas senilai sekitar Rp2,2 triliun ke New York yang melibatkan produsen emas asal Indonesia; media menguraikan kronologi dan modus pengirimannya.',
 [a(C,'Kronologi Produsen RI UBS Gold Terseret Skandal Emas Rp2,2 T di AS','https://www.cnbcindonesia.com/news/20261215200258-4-794532/kronologi-produsen-ri-ubs-gold-terseret-skandal-emas-rp22-t-di-as'),
  a(D,'Geger! UBS Terseret Kasus Penyelundupan Emas Rp 2,2 T ke New York',DF+'berita-ekonomi-bisnis/d-8798956/geger-ubs-terseret-kasus-penyelundupan-emas-rp-2-2-t-ke-new-york',True),
  a(D,'Modus Penyelundupan Emas Rp 2,2 T di New York yang Seret UBS',DF+'berita-ekonomi-bisnis/d-8799982/modus-penyelundupan-emas-rp-2-2-t-di-new-york-yang-seret-ubs')])

topic('skkmigas','SKK Migas teken 35 perjanjian komersial gas senilai Rp127 triliun','id','energi','energi',['energi','ekonomi'],
 ['SKK Migas'],
 'SKK Migas menandatangani 35 dokumen dan perjanjian komersial gas dengan potensi pendapatan sekitar Rp127 triliun.',
 [a(KD,'SKK Migas: 35 Dokumen Komersial Gas Diteken, Potensi Pendapatan Rp127 Triliun','https://katadata.co.id/berita/energi/6b213594d2235/skk-migas-35-dokumen-komersial-gas-diteken-potensi-pendapatan-rp127-triliun'),
  a(B,'SKK Migas Teken 35 Perjanjian Komersial Gas Senilai Rp127,18 Triliun','https://ekonomi.bisnis.com/read/20261215/44/2029763/skk-migas-teken-35-perjanjian-komersial-gas-senilai-rp12718-triliun')])

topic('wallst','Wall Street: laporan Oracle redakan kekhawatiran AI, tetapi sinyal kenaikan bunga The Fed menekan saham','world','ekonomi','ekonomi',['ekonomi'],
 ['Wall Street','Oracle','The Fed'],
 'Proyeksi pendapatan Oracle meredakan kekhawatiran soal investasi AI, tetapi pernyataan pejabat The Fed bahwa kenaikan suku bunga masih diperlukan membuat saham AS tertekan; sejumlah bank investasi memangkas target S&P 500 untuk 2027.',
 [a(KT,'Proyeksi Pendapatan Oracle Redakan Kekhawatiran Investasi AI, Wall Street Menguat','https://investasi.kontan.co.id/news/proyeksi-pendapatan-oracle-redakan-kekhawatiran-investasi-ai-wall-street-menguat'),
  a(KT,'J.P. Morgan dan Jefferies Pangkas Target S&P 500 2027, Prospek Saham AS Mulai Suram','https://internasional.kontan.co.id/news/jp-morgan-dan-jefferies-pangkas-target-sp-500-2027-prospek-saham-as-mulai-suram'),
  a(BL,'US Stocks Tumble on Rate Hike Fears; Oracle Up on Earnings','https://www.bloomberg.com/news/articles/2026-12-15/us-stock-futures-rise-as-oracle-boosts-ai-trade-optimism'),
  a(BL,'Fed’s Williams Says More Rate Hikes Needed to Tame Persistent Inflation','https://www.bloomberg.com/news/articles/2026-12-15/fed-s-williams-says-more-tightening-needed-to-curb-inflation')])

topic('lpem','Tiga pimpinan LPEM UI diberhentikan mendadak di tengah sentilan Prabowo','id','politik','politik',['politik','ekonomi'],
 ['LPEM UI','Prabowo'],
 'Tiga pimpinan lembaga riset ekonomi LPEM FEB UI diganti secara mendadak, memunculkan pertanyaan soal adanya tekanan setelah Presiden Prabowo menyentil kajian lembaga tersebut.',
 [a(T,'Setelah Tiga Pemimpin LPEM UI Diberhentikan Mendadak','https://www.tempo.co/ekonomi/setelah-tiga-pemimpin-lpem-ui-diberhentikan-mendadak-2310079'),
  a(TI,'LPEM UI Ganti Pimpinan di Tengah Sentilan Prabowo, Ada Tekanan?','https://tirto.id/lpem-ui-ganti-pimpinan-di-tengah-sentilan-prabowo-ada-tekanan-ieQW')])

topic('mbg','Program MBG: BGN perketat tata kelola 2027 di tengah polemik dalang keracunan','id','politik','politik',['politik'],
 ['MBG','BGN'],
 'Badan Gizi Nasional mewajibkan yayasan dan mitra Makan Bergizi Gratis memenuhi syarat baru untuk 2027, sementara tudingan soal pihak yang menjadi dalang kasus keracunan MBG menuai sorotan.',
 [a(CN,'BGN Perkuat Tata Kelola MBG 2027, Yayasan & Mitra Wajib Penuhi Syarat','https://www.cnnindonesia.com/nasional/20261215135301-25-1439078/bgn-perkuat-tata-kelola-mbg-2027-yayasan-mitra-wajib-penuhi-syarat'),
  a(T,'Tuduhan Liar Dalang Keracunan MBG','https://tempo.co/hukum/tuduhan-liar-dalang-keracunan-mbg-2310118')])

topic('imigrasi','Sidang suap izin tinggal di Imigrasi: petugas terima Rp2,4 miliar, setoran mingguan ke Kakanim Jakbar','id','hukum','umum',[],
 ['Imigrasi','Silmy Karim'],
 'Dalam persidangan kasus suap di lingkungan Imigrasi terungkap seorang petugas menerima Rp2,4 miliar berawal dari perintah "kondisikan", dan saksi menyebut setoran pungli izin tinggal Rp2 juta tiap pekan mengalir ke Kepala Kantor Imigrasi Jakarta Barat.',
 [a(L,'Berawal dari Perintah "Kondisikan", Petugas Imigrasi Terima Rp 2,4 Miliar',LP+'8354596/berawal-dari-perintah-kondisikan-petugas-imigrasi-terima-rp-24-miliar'),
  a(KU,'Saksi Sidang Silmy: Tiap Minggu, Rp 2 Juta dari Pungli Izin Tinggal Disetor ke Kakanim Jakbar','https://kumparan.com/tim-kumparan/saksi-sidang-silmy-tiap-minggu-rp-2-juta-dari-pungli-izin-tinggal-disetor-ke-kakanim-jakbar-28lldRQbpwK')])

topic('ombudsman','Penilaian Ombudsman 2026: kualitas layanan publik membaik merata, Kemensos masuk delapan besar','id','politik','politik',['politik'],
 ['Ombudsman','Kemensos'],
 'Hasil penilaian Ombudsman RI atas penyelenggaraan pelayanan publik 2026 menunjukkan perbaikan yang merata, dan Kementerian Sosial masuk delapan besar dengan opini kualitas tertinggi.',
 [a(D,'Masuk 8 Besar Penilaian Ombudsman, Kemensos Raih Opini Kualitas Tertinggi',DN+'d-8799868/masuk-8-besar-penilaian-ombudsman-kemensos-raih-opini-kualitas-tertinggi'),
  a(A,'Layanan publik nasional 2026 tunjukkan perbaikan merata',ANT+'infografik/5923016/layanan-publik-nasional-2026-tunjukkan-perbaikan-merata')])

topic('sekolahrakyat','Sekolah Rakyat: kisah murid desa dan dialog Mensos dengan orang tua di Cirebon','id','sosial','umum',[],
 ['Sekolah Rakyat','Kemensos'],
 'Program Sekolah Rakyat kembali disorot lewat kisah anak-anak desa yang menggantungkan cita-cita di sana, serta dialog Mensos Gus Ipul dengan orang tua dan siswa di Cirebon.',
 [a(L,'Kisah Anak-Anak Desa Menggantungkan Cita di Sekolah Rakyat',LP+'8354431/kisah-anak-anak-desa-menggantungkan-cita-di-sekolah-rakyat'),
  a(D,'Dialog Ortu & Siswa di Cirebon, Gus Ipul: Di Sekolah Rakyat Semua Penting',DN+'d-8799873/dialog-ortu-siswa-di-cirebon-gus-ipul-di-sekolah-rakyat-semua-penting')])

topic('waskita','Waskita Karya incar kontrak baru Rp14,5 triliun dan berencana lepas sembilan ruas tol','id','ekonomi','ekonomi',['ekonomi'],
 ['Waskita Karya'],
 'Waskita Karya menargetkan kontrak baru Rp14,5 triliun pada 2027 dan berencana melepas sembilan ruas tol untuk memperbaiki keuangannya.',
 [a(A,'Waskita bidik kontrak baru Rp14,5 triliun pada 2027',ANT+'berita/5921846/waskita-bidik-kontrak-baru-rp145-triliun-pada-2027'),
  a(D,'Waskita Mau Lepas 9 Tol, Ini Daftarnya',DF+'infrastruktur/d-8799993/waskita-mau-lepas-9-tol-ini-daftarnya')])

topic('kopdes','Koperasi Desa Merah Putih himpun 2,5 juta anggota; Bagir Manan ingatkan bukan sekadar proyek','id','ekonomi','ekonomi',['ekonomi'],
 ['Kopdes Merah Putih'],
 'Koperasi Desa Merah Putih tercatat telah menghimpun 2,5 juta anggota, sementara Bagir Manan mengingatkan agar program ini tidak sekadar menjadi proyek dan masyarakat dilibatkan sebagai partisipan.',
 [a(A,'Kopdes Merah Putih himpun 2,5 juta anggota',ANT+'infografik/5921123/kopdes-merah-putih-himpun-25-juta-anggota'),
  a(KD,'Bagir Manan Ingatkan Kopdes Bukan Hanya Proyek, Masyarakat Harus Jadi Partisipan','https://katadata.co.id/berita/nasional/6b2142dcaacd0/bagir-manan-ingatkan-kopdes-bukan-hanya-proyek-masyarakat-harus-jadi-partisipan')])

topic('mobnas','Rencana mobil nasional: pengusaha logam-mesin dan pelaku otomotif beri masukan peta jalan','id','ekonomi','ekonomi',['ekonomi'],
 ['mobil nasional'],
 'Rencana pemerintah menghadirkan mobil nasional mendapat masukan dari pengusaha industri logam dan mesin, serta dorongan agar industri kreatif otomotif masuk dalam peta jalannya.',
 [a(C,'RI Mau Punya Mobil Nasional, Ini Pesan Pengusaha Logam dan Mesin','https://www.cnbcindonesia.com/news/20261215173440-4-794494/ri-mau-punya-mobil-nasional-ini-pesan-pengusaha-logam-dan-mesin'),
  a(R,'Rifat Sungkar Dorong Industri Kreatif Otomotif Masuk Peta Jalan Mobil Nasional','https://ekonomi.republika.co.id/berita/tq3x90348/rifat-sungkar-dorong-industri-kreatif-otomotif-masuk-peta-jalan-mobil-nasional')])

topic('junaedi','Gugatan ganti rugi Rp100,2 miliar Junaedi Saibih ditolak hakim','id','hukum','umum',[],
 ['Junaedi Saibih'],
 'Majelis hakim tidak menerima gugatan ganti rugi senilai Rp100,2 miliar yang diajukan Junaedi Saibih dan menjelaskan alasan putusannya.',
 [a(L,'Gugatan Rp 100,2 Miliar Junaedi Saibih Ditolak, Hakim Ungkap Alasannya',LP+'8354779/gugatan-rp-1002-miliar-junaedi-saibih-ditolak-hakim-ungkap-alasannya'),
  a(CN,'Hakim Tak Terima Gugatan Junaedi Saibih Terkait Ganti Rugi Rp100,2 M','https://www.cnnindonesia.com/nasional/20261215164725-12-1439197/hakim-tak-terima-gugatan-junaedi-saibih-terkait-ganti-rugi-rp1002-m')])

topic('bekasi','Dua anak tewas tenggelam di lubang bekas galian di Bekasi','id','sosial','umum',[],
 ['Bekasi'],
 'Dua anak ditemukan tewas tenggelam di kubangan bekas galian di Bekasi; media menguraikan kronologi penemuan korban.',
 [a(L,'2 Anak Tewas Tenggelam di Lubang Bekas Galian Bekasi',LP+'8354693/2-anak-tewas-tenggelam-di-lubang-bekas-galian-bekasi'),
  a(A,'Kronologi penemuan korban yang tewas di lubang bekas galian di Bekasi',ANT+'berita/5921498/kronologi-penemuan-korban-yang-tewas-di-lubang-bekas-galian-di-bekasi')])

topic('f35','Trump pastikan pembelian F-35 oleh Turki siap berjalan','world','geopolitik','politik',['politik'],
 ['Trump','Turki'],
 'Presiden Trump menyatakan pembelian jet tempur F-35 oleh Turki "siap berjalan", dengan kabar sistem rudal S-400 milik Turki akan dijual.',
 [a(AJ,"Trump says Turkiye's purchase of F-35s 'all set to go'",AJN+'2026/12/15/trump-says-turkiyes-purchase-of-f-35s-all-set-to-go'),
  a(R,'Trump Pastikan F-35 Siap Diserahkan ke Turki, S-400 Dijual',RN+'tq42z8484/trump-pastikan-f35-siap-diserahkan-ke-turki-s400-dijual')])

topic('esports','Timnas esports Indonesia buka IESF WEC 2026: MLBB tumbangkan Mesir','world','olahraga','umum',[],
 ['IESF WEC 2026','timnas esports'],
 'Timnas esports Indonesia mengawali Kejuaraan Dunia IESF WEC 2026 dengan hasil campuran, termasuk kemenangan tim MLBB atas Mesir, dan dinilai memenuhi target pada hari pertama.',
 [a(A,'Timnas esports Indonesia penuhi target pada hari pertama IESF WEC 2026',ANT+'berita/5923007/timnas-esports-indonesia-penuhi-target-pada-hari-pertama-iesf-wec-2026'),
  a(A,'Tim MLBB Indonesia tumbangkan Mesir di laga pembuka WEC 2026',ANT+'video/5922548/tim-mlbb-indonesia-tumbangkan-mesir-di-laga-pembuka-wec-2026'),
  a(R,'Timnas Esports Indonesia Awali IESF WEC 2026 dengan Hasil Gado-gado','https://skor.id/posts/798145/timnas-esports-indonesia-awali-iesf-wec-2026-dengan-hasil-gado-gado')])

topic('barca','Barcelona libas Real Zaragoza 3-0 dan melaju ke 16 besar Copa del Rey','world','olahraga','umum',[],
 ['Barcelona'],
 'Barcelona menang 3-0 atas Real Zaragoza untuk lolos ke babak 16 besar Copa del Rey, laga yang juga diwarnai rekor dan debut pemain baru.',
 [a(A,'Barcelona melaju ke 16 besar Piala Raja usai libas Real Zaragoza 3-0',ANT+'berita/5923028/barcelona-melaju-ke-16-besar-piala-raja-usai-libas-real-zaragoza-3-0'),
  a(R,'Barcelona Berpesta, Catat Rekor hingga Debutkan Pemain Israel','https://skor.id/posts/798144/barcelona-berpesta-catat-rekor-hingga-debutkan-pemain-israel')])

topic('mancity','Manchester City gasak Bradford 5-0 dan melaju ke semifinal Piala Liga','world','olahraga','umum',[],
 ['Manchester City'],
 'Manchester City mengalahkan Bradford 5-0 untuk lolos ke semifinal Piala Liga Inggris, membuka peluang mengamankan setidaknya satu gelar musim ini.',
 [a(A,'Manchester City melaju ke semifinal Piala Liga usai libas Bradford 5-0',ANT+'berita/5923022/manchester-city-melaju-ke-semifinal-piala-liga-usai-libas-bradford-5-0'),
  a(R,'Manchester City Pasti Amankan 1 Gelar Musim Ini Jika Melihat Catatan Rekor','https://skor.id/posts/798141/manchester-city-pasti-amankan-1-gelar-musim-ini-jika-melihat-catatan-rekor')])

radar = [
 {"o":"Kontan","t":"PGEO dan PLN Bentuk Usaha Patungan untuk Kembangkan PLTP 45 MW di Ulubelu & Lahendong","u":"https://industri.kontan.co.id/news/pgeo-dan-pln-bentuk-usaha-patungan-untuk-kembangkan-pltp-45-mw-di-ulubelu-lahendong"},
 {"o":"Katadata","t":"CERAH: PLTS 100 GWp Butuh Persaingan Adil dengan Energi Fosil","u":"https://katadata.co.id/ekonomi-hijau/energi-baru/6b212da83d037/cerah-plts-100-gwp-butuh-persaingan-adil-dengan-energi-fosil"},
 {"o":"Katadata","t":"ARKO Resmi Masuk Daftar Saham Hijau BEI, S&P Global Soroti Peluang dan Risiko","u":"https://katadata.co.id/finansial/bursa/6b212d88e79a6/arko-resmi-masuk-daftar-saham-hijau-bei-sp-global-soroti-peluang-dan-risiko"},
 {"o":"Tirto","t":"Harga Minyak Dunia Turun ke US$84, Surplus Pasokan Tekan Pasar","u":"https://tirto.id/harga-minyak-dunia-turun-ke-us84-surplus-pasokan-tekan-pasar-ieRt"},
 {"o":"CNBC Indonesia","t":"Negeri Kaya Minyak Krisis Listrik Parah, Pasrah Menunggu Bantuan","u":"https://www.cnbcindonesia.com/news/20261215200742-4-794533/negeri-kaya-minyak-krisis-listrik-parah-pasrah-menunggu-bantuan"},
 {"o":"Bisnis Indonesia","t":"Update Harga BBM di Seluruh SPBU, Berlaku per 15 Desember 2026","u":"https://ekonomi.bisnis.com/read/20261215/44/2029603/update-harga-bbm-di-seluruh-spbu-berlaku-per-15-desember-2026"},
 {"o":"Kontan","t":"Royalti Nikel Bisa Naik Hingga 19%, Fitch Wanti-wanti Risiko bagi Emiten Tambang","u":"https://industri.kontan.co.id/news/royalti-nikel-bisa-naik-hingga-19-fitch-wanti-wanti-risiko-bagi-emiten-tambang"},
]

# ---- compute ----
outlets = old['outlets']
vias = {
 'antara':('Halaman Terkini (salinan 16 Des 06.15 WIB) termasuk bagian Terpopuler di sisi kanan, ditambah halaman Terpopuler (salinan 15 Des 19.55 WIB); judul dalam daftar populer yang lebih tua dari 15 Des 00.00 WIB dibuang', True, False),
 'detik':('Indeks detikNews (salinan 16 Des 04.41 WIB) dan indeks detikFinance (salinan 16 Des 08.13 WIB) dibaca langsung + Terpopuler (salinan 15 Des 15.41 WIB, seluruhnya dalam jendela)', True, False),
 'kompas':('Pencarian khusus situs per tanggal 15 & 16 Des (tanpa kata kunci topik); hanya URL bertanggal dalam jendela yang dipakai', False, False),
 'cnbc':('Indeks dibaca langsung (salinan 16 Des 04.46 WIB, 10 judul) + pencarian khusus situs per tanggal 15 Des', False, False),
 'kontan':('Pencarian khusus situs per tanggal 15 Des (tanpa kata kunci topik)', False, False),
 'bisnis':('Pencarian khusus situs per tanggal 15 Des (tanpa kata kunci topik); URL bertanggal 20261215/20261216', False, False),
 'tempo':('Pencarian khusus situs per tanggal 15 Des (tanpa kata kunci topik); tanggal artikel tidak tercantum di URL', False, False),
 'liputan6':('Indeks News dibaca langsung (salinan 15 Des 19.55 WIB, 20 judul + 4 Cek Fakta, semuanya 15 Des)', False, False),
 'cnn':('Indeks dibaca langsung (salinan 15 Des 12.12 WIB; 2 judul bertanggal 14 Des dibuang) + pencarian khusus situs per tanggal 15 Des', False, False),
 'kumparan':('Halaman Trending gagal dibaca (hanya kerangka situs, tanpa judul); diganti pencarian khusus situs per tanggal 15 Des', False, False),
 'katadata':('Halaman indeks dibaca langsung (salinan 16 Des 05.48 WIB, 20 judul bertanggal 15 Des) termasuk daftar Artikel Terpopuler', True, False),
 'tirto':('Pencarian khusus situs per tanggal 15 Des (tanpa kata kunci topik)', False, False),
 'republika':('Beranda dibaca langsung (salinan 16 Des 10.22 WIB, terpotong sekitar 78%); daftar Terpopuler tidak dapat diverifikasi sehingga tidak dihitung; judul skor.id di beranda Republika dihitung sebagai Republika', False, False),
 'aljazeera':('Halaman News dibaca langsung (salinan 16 Des 10.34 WIB); judul bertanggal 15–16 Des', False, False),
 'bloomberg':('Halaman Asia gagal dibaca langsung; diganti pencarian khusus situs per tanggal 15 Des (URL bertanggal 2026-12-15)', False, False),
 'nikkei':('Pencarian khusus situs per tanggal hanya memberi judul tanpa tanggal yang bisa diverifikasi; tidak dipakai', False, True),
 'reuters':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
 'ap':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
 'bbc':('Pencarian khusus situs ditolak oleh layanan pencarian', False, True),
}
for k,(via,pop,failed) in vias.items():
    o = outlets[k]; o['via']=via; o['popular']=pop
    if failed: o['failed']=True
    else: o.pop('failed',None)
name = {k:v['name'] for k,v in outlets.items()}
popularLists = ['Antara','Detik','Katadata']
nPop = len(popularLists)

for t in T_:
    os_ = sorted({a['o'] for a in t['articles']})
    t['nOutlets']=len(os_); t['nArticles']=len(t['articles'])
    t['nPopular']=len({a['o'] for a in t['articles'] if a['pop']})
    t['outletList']=sorted(name[o] for o in os_)
    assert t['nOutlets']>=2, t['id']
    assert len({a['u'] for a in t['articles']})==len(t['articles']), t['id']
mo = max(t['nOutlets'] for t in T_); ma = max(t['nArticles'] for t in T_)
for t in T_:
    s=t['nOutlets']/mo; v=t['nArticles']/ma; p=t['nPopular']/nPop
    tot=0.60*s+0.25*v+0.15*p
    t['score']={"sebaran":round(s,3),"volume":round(v,3),"populer":round(p,3),"total":round(tot,3)}
    t['w']=round(1+9*tot,1)
T_.sort(key=lambda t:(-t['score']['total'],t['id']))
nodes=[{k:t[k] for k in ['id','label','scope','cat','group','focus','entities','summary','nOutlets','nArticles','nPopular','outletList','articles','score','w']} for t in T_]

links=[]; pairs=set()
for x,y in itertools.combinations(T_,2):
    ux={a['u'] for a in x['articles']}; uy={a['u'] for a in y['articles']}
    n=len(ux&uy)
    if n:
        links.append([x['id'],y['id'],min(3,1+n),f'{n} artikel membahas keduanya','co']); pairs.add(frozenset((x['id'],y['id'])))
for x,y in itertools.combinations(T_,2):
    if frozenset((x['id'],y['id'])) in pairs: continue
    sh=[e for e in x['entities'] if e in y['entities'] and e not in ('Indonesia',)]
    if sh: links.append([x['id'],y['id'],1,'Aktor/entitas sama: '+', '.join(sh),'entity'])

allu={a['u'] for t in T_ for a in t['articles']}
metrics=[
 {"label":"Rupiah spot","value":"Rp18.420","unit":"/US$","change":"+0,07%","dir":"up","note":"Penutupan Selasa 15 Des, menguat tipis menjelang pengumuman RDG BI (Kontan); CNBC Indonesia mencatat penutupan di Rp18.410, dan rupiah menguat ke Rp18.400 pada Rabu pagi (Kompas)","src":"https://investasi.kontan.co.id/news/rupiah-spot-ditutup-menguat-007-ke-rp-18420-per-dolar-as-pada-selasa-15122026"},
 {"label":"IHSG","value":"5.120,50","unit":"","change":"−0,97%","dir":"down","note":"Penutupan Selasa 15 Des, turun tiga hari berturut-turut setelah sempat anjlok 2% di sesi pagi (CNBC Indonesia, Kontan)","src":"https://www.cnbcindonesia.com/market/20261215160400-17-794443/ihsg-ditutup-melemah-nyaris-1-ke-level-5120"},
 {"label":"Brent","value":"US$83,17","unit":"/barel","change":"−1,9%","dir":"down","note":"Penutupan Selasa 15 Des (kontrak Februari 2027), turun US$1,61 ke level terendah sejak 6 Agustus karena kekhawatiran permintaan dan surplus (Kontan mengutip Reuters, 16 Des 05.15 WIB)","src":"https://internasional.kontan.co.id/news/harga-minyak-ambruk-ke-level-terendah-4-bulan-terseret-kekhawatiran-permintaan"},
 {"label":"BI-Rate","value":"6,00%","unit":"","change":"Keputusan RDG diumumkan 16 Des siang","dir":"flat","note":"Masih level hasil RDG November (naik 25 bps); hasil RDG Desember dijadwalkan diumumkan Rabu siang 16 Des, setelah data ini diambil — ekonom terbelah antara menahan dan menaikkan (Antara, 16 Des 09.14 WIB)","src":"https://www.antaranews.com/berita/5923148/bi-rate-diproyeksikan-tetap-6-persen-peluang-naik-masih-terbuka"},
]
# headlines read: Antara 48+45, Detik 60, CNBC 10+10, Liputan6 24, CNN 10+10, Kumparan 0+10, Katadata 25, Republika ~85, Al Jazeera 23, Bloomberg 10, Kompas 20, Kontan 10, Bisnis 10, Tempo 10, Tirto 10
headlinesRead = 93+60+20+24+20+10+25+85+23+10+20+10+10+10+10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

cats = old['categories']
if not any(c['id']=='hiburan' for c in cats): cats = cats + [{"id":"hiburan","label":"Hiburan"}]

new=dict(old)
new.update({
 "updated":"2026-12-16T12:45:00+07:00",
 "updatedLabel":"Rabu, 16 Desember 2026 · 12.45 WIB",
 "window":"Jendela berita: 15 Des 2026 00.00 – 16 Des 2026 12.15 WIB",
 "cutoff":{"start":"2026-12-15T00:00:00+07:00","end":"2026-12-16T12:15:00+07:00","researched":"16 Desember 2026, 11.52–12.45 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,"categories":cats,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik, dibagi 3 daftar yang berhasil dibaca dan masih dalam jendela hari ini: Antara, Detik, Katadata). Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 15 media yang dibaca dengan cara yang sama setiap hari, bukan dari topik yang dipilih lebih dulu. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
