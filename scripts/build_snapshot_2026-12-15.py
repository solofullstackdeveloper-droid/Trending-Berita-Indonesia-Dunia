import json, sys, itertools
OLD = sys.argv[1]; OUT = sys.argv[2]
old = json.load(open(OLD))

A='antara';D='detik';K='kompas';C='cnbc';KT='kontan';B='bisnis';T='tempo';L='liputan6';CN='cnn';KU='kumparan';KD='katadata';TI='tirto';R='republika';AJ='aljazeera';BL='bloomberg'

def a(o,t,u,pop=False): return {"o":o,"t":t,"u":u,"pop":pop}

T_ = []  # topics
def topic(id,label,scope,cat,group,focus,entities,summary,arts):
    T_.append(dict(id=id,label=label,scope=scope,cat=cat,group=group,focus=focus,entities=entities,summary=summary,articles=arts))

ANT='https://www.antaranews.com/'
topic('meta','Gangguan massal WhatsApp, Instagram, Facebook, dan Threads (layanan Meta)','world','teknologi','umum',[],
 ['Meta','WhatsApp','Instagram'],
 'Layanan milik Meta mengalami gangguan serentak pada Senin siang: pengguna tidak bisa mengirim foto, video, dan dokumen di WhatsApp, sementara Instagram dan Threads gagal mengunggah konten. Meta kemudian menyampaikan penjelasan dan permintaan maaf.',
 [a(K,'Layanan Meta Down, WhatsApp, IG, Facebook, dan Threads Kompak Error di Indonesia','https://tekno.kompas.com/read/2026/12/14/12181037/layanan-meta-down-whatsapp-ig-facebook-dan-threads-kompak-error-di-indonesia'),
  a(K,'Instagram Error Juga Hari Ini, Timeline Kosong dan Tak Bisa Upload Konten','https://tekno.kompas.com/read/2026/12/14/11542787/instagram-error-juga-hari-ini-timeline-kosong-dan-tak-bisa-upload-konten'),
  a(K,'WhatsApp Error Hari Ini, Tak Bisa Kirim Foto dan Video','https://tekno.kompas.com/read/2026/12/14/11301577/whatsapp-error-hari-ini-tak-bisa-kirim-foto-dan-video'),
  a(CN,'Instagram Hingga Threads Gangguan Senin Siang, Tak Bisa Upload Konten','https://www.cnnindonesia.com/teknologi/20261214120347-185-1438548/instagram-hingga-threads-gangguan-senin-siang-tak-bisa-upload-konten'),
  a(CN,'WA Down Masih Bisa Chat, WA Business Lumpuh Total','https://www.cnnindonesia.com/teknologi/20261214125051-185-1438576/wa-down-masih-bisa-chat-wa-business-lumpuh-total'),
  a(CN,'Meta Buka Suara Usai Instagram hingga WhatsApp Kompak Down','https://www.cnnindonesia.com/teknologi/20261214131007-185-1438581/meta-buka-suara-usai-instagram-hingga-whatsapp-kompak-down'),
  a(CN,'WhatsApp Down Senin Siang, Tak Bisa Kirim Foto hingga Dokumen','https://www.cnnindonesia.com/teknologi/20261214114426-185-1438526/whatsapp-down-senin-siang-tak-bisa-kirim-foto-hingga-dokumen'),
  a(CN,'WA Down Tak Bisa Kirim Gambar hingga Dokumen, tapi Chat Masih Normal','https://www.cnnindonesia.com/teknologi/20261214121912-185-1438556/wa-down-tak-bisa-kirim-gambar-hingga-dokumen-tapi-chat-masih-normal'),
  a(C,'WhatsApp Error Tak Bisa Kirim Foto dan Video','https://www.cnbcindonesia.com/tech/20261214114749-37-793921/whatsapp-error-tak-bisa-kirim-foto-dan-video'),
  a(C,'Video: Meta Tumbang, Ribuan Pengguna Terdampak','https://www.cnbcindonesia.com/news/20261214184902-8-794122/video-meta-tumbang-ribuan-pengguna-terdampak'),
  a(B,'WA Error Hari Ini, Tak Bisa Kirim Foto? Ini Cara Mengatasinya dan Cek Penyebabnya','https://teknologi.bisnis.com/read/20261214/84/2029382/wa-error-hari-ini-tak-bisa-kirim-foto-ini-cara-mengatasinya-dan-cek-penyebabnya'),
  a(TI,'Apa WA Gangguan Hari Ini? Pengguna Keluhkan Tak Bisa Kirim Foto','https://tirto.id/apakah-whatsapp-eror-gangguan-hari-ini-14-desember-2026-penjelasan-ieN3'),
  a(TI,'FB dan IG Gangguan Hari Ini 14 Desember, Ini Penjelasan Meta','https://tirto.id/facebook-instagram-ikut-down-hari-ini-senin-14-desember-2026-ieN9'),
  a(KU,'WhatsApp, Instagram, Facebook Down Bersamaan 14 Desember 2026, Meta Minta Maaf','https://kumparan.com/thomas-bosco-pandapotan-lumban-raja/whatsapp-instagram-facebook-down-bersamaan-14-desember-2026-meta-minta-maaf-28lKCf3KA5v'),
  a(R,'WhatsApp, Instagram, Facebook Alami Eror, Warganet Tak Bisa Kirim Pesan, Foto, dan Video','https://ameera.republika.co.id/berita/tq0ux4409/whatsapp-instagram-facebook-alami-eror-warganet-tak-bisa-kirim-pesan-foto-dan-video'),
  a(D,'WhatsApp Down Siang Ini, Kirim Foto dan Video Gagal','https://www.detik.com/bali/berita/d-8797218/whatsapp-down-siang-ini-kirim-foto-dan-video-gagal'),
  a(BL,'Instagram, Facebook, WhatsApp User Reports Signal Broad Outage','https://www.bloomberg.com/news/articles/2026-12-14/instagram-facebook-whatsapp-user-reports-signal-broad-outage')])

topic('g20','Prabowo di KTT G20 Miami: komitmen investasi, perang narkoba-korupsi, dan seruan damai Timur Tengah','world','politik','politik',['politik','ekonomi'],
 ['Prabowo','Trump','Amerika Serikat','G20'],
 'Presiden Prabowo menghadiri KTT G20 di Trump Doral, Miami. Dalam pidatonya ia memaparkan pertumbuhan ekonomi dan penurunan kemiskinan, menegaskan perang terhadap korupsi dan narkoba, serta mendorong solusi dua negara untuk Palestina; di sela KTT Indonesia membawa pulang komitmen investasi besar.',
 [a(A,'Presiden Prabowo tiba di lokasi pertemuan KTT G20 Miami AS',ANT+'berita/5920799/presiden-prabowo-tiba-di-lokasi-pertemuan-ktt-g20-miami-as'),
  a(A,'Prabowo paparkan pertumbuhan ekonomi dan penurunan kemiskinan di G20',ANT+'berita/5921067/prabowo-paparkan-pertumbuhan-ekonomi-dan-penurunan-kemiskinan-di-g20'),
  a(A,'Di G20, Prabowo tegaskan RI kerja keras berantas korupsi dan narkoba',ANT+'berita/5921059/di-g20-prabowo-tegaskan-ri-kerja-keras-berantas-korupsi-dan-narkoba'),
  a(A,'Prabowo: Indonesia siap berkontribusi wujudkan damai di Timur Tengah',ANT+'berita/5921083/prabowo-indonesia-siap-berkontribusi-wujudkan-damai-di-timur-tengah'),
  a(A,'Prabowo: Jalan menuju perdamaian Palestina adalah solusi dua negara',ANT+'berita/5921079/prabowo-jalan-menuju-perdamaian-palestina-adalah-solusi-dua-negara'),
  a(A,'Di G20, Indonesia datang membawa syarat',ANT+'berita/5919183/di-g20-indonesia-datang-membawa-syarat',True),
  a(D,'Prabowo di KTT G20: Indonesia Jadi Target Besar Penyelundupan Narkoba','https://news.detik.com/berita/d-8798380/prabowo-di-ktt-g20-indonesia-jadi-target-besar-penyelundupan-narkoba'),
  a(D,'Di KTT G20, Prabowo Harap Trump Bawa Terobosan Perdamaian di Gaza','https://news.detik.com/berita/d-8798379/di-ktt-g20-prabowo-harap-trump-bawa-terobosan-perdamaian-di-gaza'),
  a(D,'Prabowo Hadiri KTT G20 di Trump Doral Miami AS','https://news.detik.com/berita/d-8798312/prabowo-hadiri-ktt-g20-di-trump-doral-miami-as'),
  a(D,'Momen Prabowo Kaget Saat Tahu Petinggi Apple Bisa Bahasa Indonesia','https://news.detik.com/berita/d-8798344/momen-prabowo-kaget-saat-tahu-petinggi-apple-bisa-bahasa-indonesia'),
  a(KT,'Prabowo Hadiri KTT G20 di Miami, Bawa Komitmen Investasi US$ 3,4 Miliar','https://nasional.kontan.co.id/news/prabowo-hadiri-ktt-g20-di-miami-bawa-komitmen-investasi-us-34-miliar'),
  a(KT,'Trump Jadikan KTT G20 Ajang Negosiasi Dagang dan Diplomasi Global','https://internasional.kontan.co.id/news/trump-jadikan-ktt-g20-ajang-negosiasi-dagang-dan-diplomasi-global'),
  a(B,'Prabowo Kantongi Komitmen Investasi Rp5.500 Triliun di Miami, Target Hilirisasi Dipangkas Jadi 10 Tahun','https://ekonomi.bisnis.com/read/20261214/9/2029312/prabowo-kantongi-komitmen-investasi-rp5500-triliun-di-miami-target-hilirisasi-dipangkas-jadi-10-tahun'),
  a(R,'Prabowo Tegaskan Perangi Korupsi dan Narkoba Demi Tarik Investasi Asing','https://news.republika.co.id/berita/tq1zoc1930000/prabowo-tegaskan-perangi-korupsi-dan-narkoba-demi-tarik-investasi-asing',True),
  a(BL,'China-EU Trade Tensions in Focus as Xi, Brussels Chiefs Meet Ahead of G-20','https://www.bloomberg.com/news/articles/2026-12-14/xi-holds-talks-with-eu-chiefs-as-brussels-toughens-trade-stance'),
  a(BL,'Stocks Rise Ahead of Busy Week; OpenAI’s New Model Wins Praise; Trump Hosts G20','https://www.bloomberg.com/news/videos/2026-12-14/bloomberg-brief-12-14-2026-video')])

topic('gaza','Serangan Israel ke Gaza dikecam; Prabowo dorong solusi dua negara','world','geopolitik','politik',['politik'],
 ['Israel','Palestina','Trump'],
 'Indonesia bersama tujuh negara Arab-Muslim mengecam serangan baru Israel ke Gaza yang menewaskan seorang anak perempuan. Di forum G20, Prabowo menegaskan solusi dua negara dan berharap Trump membawa terobosan perdamaian.',
 [a(CN,'Indonesia & 7 Negara Arab-Muslim Kutuk Serangan Baru Israel ke Gaza','https://www.cnnindonesia.com/internasional/20261214102651-120-1438491/indonesia-7-negara-arab-muslim-kutuk-serangan-baru-israel-ke-gaza'),
  a(R,'Israel Bunuh Gadis Gaza, Delapan Negara Muslim Layangkan Kecaman','https://news.republika.co.id/berita/tq1g3t393/israel-bunuh-gadis-gaza-delapan-negara-muslim-layangkan-kecaman'),
  a(A,'Prabowo: Indonesia siap berkontribusi wujudkan damai di Timur Tengah',ANT+'berita/5921083/prabowo-indonesia-siap-berkontribusi-wujudkan-damai-di-timur-tengah'),
  a(A,'Prabowo: Jalan menuju perdamaian Palestina adalah solusi dua negara',ANT+'berita/5921079/prabowo-jalan-menuju-perdamaian-palestina-adalah-solusi-dua-negara'),
  a(D,'Di KTT G20, Prabowo Harap Trump Bawa Terobosan Perdamaian di Gaza','https://news.detik.com/berita/d-8798379/di-ktt-g20-prabowo-harap-trump-bawa-terobosan-perdamaian-di-gaza')])

topic('papua','Wapres Amran ke Wamena: anggaran pemulihan Papua, bantuan beras, dan aksi massa Papua di Jakarta','id','politik','politik',['politik'],
 ['Wapres Amran','Papua','Wamena','Bulog'],
 'Dalam kunjungan kerja pertamanya, Wapres Andi Amran Sulaiman menemui pengungsi di Wamena, mengumumkan anggaran pemulihan sekitar Rp790 miliar, dan menyalurkan bantuan beras Bulog. Sementara itu massa aksi Papua bertahan di depan kantor PBB Jakarta dan aparat menyiapkan pengamanan Natal di Papua.',
 [a(A,'Gubernur Papua harap kunjungan Wapres percepat pemulihan di Papua',ANT+'berita/5919711/gubernur-papua-harap-kunjungan-wapres-percepat-pemulihan-di-papua',True),
  a(A,'Politik kemarin, Wapres Amran ke Papua hingga kepastian hak prajurit',ANT+'berita/5921107/politik-kemarin-wapres-amran-ke-papua-hingga-kepastian-hak-prajurit'),
  a(A,'Wapres lakukan kesepakatan dengan tokoh masyarakat, Wamena harus damai',ANT+'berita/5920063/wapres-lakukan-kesepakatan-dengan-tokoh-masyarakat-wamena-harus-damai'),
  a(A,'Presiden salurkan 960 ton beras bagi warga terdampak kerusuhan Wamena',ANT+'berita/5920043/presiden-salurkan-960-ton-beras-bagi-warga-terdampak-kerusuhan-wamena'),
  a(A,'Menko PMK harap Natal jadi momentum pemulihan dan perdamaian Papua',ANT+'berita/5920595/menko-pmk-harap-natal-jadi-momentum-pemulihan-dan-perdamaian-papua'),
  a(A,'Kunjungi Wamena, Wapres serukan perangi hoaks dan percepat pemulihan',ANT+'video/5920927/kunjungi-wamena-wapres-serukan-perangi-hoaks-dan-percepat-pemulihan'),
  a(A,'Kunjungan kerja Wapres Andi Amran Sulaiman ke Wamena',ANT+'foto/5919979/kunjungan-kerja-wapres-andi-amran-sulaiman-ke-wamena'),
  a(D,'Amran: Anggaran Pemulihan Papua Rp 790 M, Rumah dan Gereja Rusak Diperbaiki','https://news.detik.com/berita/d-8798354/amran-anggaran-pemulihan-papua-rp-790-m-rumah-dan-gereja-rusak-diperbaiki'),
  a(D,'Salurkan Bantuan, Wapres Amran & BULOG Percepat Pemulihan Papua Pegunungan','https://news.detik.com/berita/d-8798284/salurkan-bantuan-wapres-amran-bulog-percepat-pemulihan-papua-pegunungan'),
  a(D,'Jelang Tengah Malam, Massa Demo Papua Masih Bertahan di Depan Kantor PBB','https://news.detik.com/berita/d-8798364/jelang-tengah-malam-massa-demo-papua-masih-bertahan-di-depan-kantor-pbb'),
  a(D,'Massa Depan Kantor PBB Jakarta Bertahan, Polda Metro Kedepankan Dialog','https://news.detik.com/berita/d-8798351/massa-depan-kantor-pbb-jakarta-bertahan-polda-metro-kedepankan-dialog'),
  a(D,'19 Polisi Terluka Saat Tangani Aksi Massa Depan Kantor PBB Jakarta','https://news.detik.com/berita/d-8798342/19-polisi-terluka-saat-tangani-aksi-massa-depan-kantor-pbb-jakarta'),
  a(C,'Kunjungi Wamena, Wapres Amran Dorong Pemulihan & Kesejahteraan Rakyat','https://www.cnbcindonesia.com/news/20261214165335-4-794087/kunjungi-wamena-wapres-amran-dorong-pemulihan-kesejahteraan-rakyat'),
  a(KT,'Temui Pengungsi di Wamena, Wapres Amran Pastikan Pemulihan Berjalan Menyeluruh','https://nasional.kontan.co.id/news/temui-pengungsi-di-wamena-wapres-amran-pastikan-pemulihan-berjalan-menyeluruh'),
  a(KT,'Wapres Amran Ungkap Anggaran yang Digelontorkan Pemerintah untuk Pemulihan Wamena','https://regional.kontan.co.id/news/wapres-amran-ungkap-anggaran-yang-digelontorkan-pemerintah-untuk-pemulihan-wamena'),
  a(KU,'Polri Siapkan Pengamanan Ekstra saat Perayaan Natal di Papua','https://kumparan.com/rini-friastuti/polri-siapkan-pengamanan-ekstra-saat-perayaan-natal-di-papua-28lQz1ogPkx'),
  a(T,'Perlukah Marinir Jadi Guru Sementara di Papua','https://www.tempo.co/politik/perlukah-marinir-jadi-guru-sementara-di-papua-2309924')])

topic('wapres','Amran sebagai Wapres baru: rangkap jabatan Mentan dan harapan partai koalisi','id','politik','politik',['politik'],
 ['Wapres Amran','Golkar','PAN'],
 'Penunjukan Andi Amran Sulaiman sebagai wakil presiden masih ramai dibahas: PAN menilai tak ada larangan ia merangkap Menteri Pertanian, elite Golkar berharap ia menjaga soliditas kabinet, dan sekolah-sekolah mulai memasang fotonya.',
 [a(K,'Elite Golkar Harap Wapres Amran Ciptakan Soliditas di Pemerintahan Prabowo','https://nasional.kompas.com/read/2026/12/14/22130031/elite-golkar-harap-wapres-amran-ciptakan-soliditas-di-pemerintahan-prabowo'),
  a(L,'PAN: Tak Ada Larangan Amran Rangkap Jabatan Wapres-Mentan','https://www.liputan6.com/news/read/8353999/pan-tak-ada-larangan-amran-rangkap-jabatan-wapres-mentan'),
  a(R,'Jadi Wapres, Amran Dinilai Bisa Perkuat Ketahanan Pangan','https://ekonomi.republika.co.id/berita/tq1ffx416/jadi-wapres-amran-dinilai-bisa-perkuat-ketahanan-pangan'),
  a(R,'Sambut Wakil Presiden Baru, Siswa SD di Solo Pasang Foto Andi Amran Sulaiman','https://visual.republika.co.id/berita/tq1fhj375/sambut-wakil-presiden-baru-siswa-sd-di-solo-pasang-foto-andi-amran-sulaiman'),
  a(C,'Momen Siswa-Pegawai Gantung Foto Wapres Amran, Guru Ucap Harapan Ini','https://www.cnbcindonesia.com/news/20261214161814-7-794065/momen-siswa-pegawai-gantung-foto-wapres-amran-guru-ucap-harapan-ini')])

topic('narkoba','Kartel narkoba "Bad Boy" dibongkar: artis Adly Fairuz ditangkap, oknum aparat diduga melindungi bandar','id','hukum','umum',[],
 ['Polri','Bareskrim','Adly Fairuz','jaringan Bad Boy'],
 'Bareskrim Polri membongkar jaringan bandar narkoba "Bad Boy" di Kalimantan Timur yang terhubung ke Malaysia dan menangkap artis Adly Fairuz. Kapolri menyebut jaringan bandar berinisial MF itu dilindungi oknum aparat.',
 [a(K,'Bareskrim Tangkap Artis Adly Fairuz Terkait Kartel Bandar Narkoba Faturahman','https://nasional.kompas.com/read/2026/12/14/14420431/bareskrim-tangkap-artis-adly-fairuz-terkait-kartel-bandar-narkoba-faturahman'),
  a(K,'Artis Adly Fairuz Ditangkap Terkait Jaringan Bandar Narkoba "Bad Boy" di Kaltim','https://regional.kompas.com/read/2026/12/14/154844278/artis-adly-fairuz-ditangkap-terkait-jaringan-bandar-narkoba-bad-boy-di'),
  a(K,'Penampakan Artis Adly Fairuz Pakai Rompi Oranye, Terlibat Kasus Kartel Bandar Narkoba Kaltim','https://nasional.kompas.com/read/2026/12/14/15521591/penampakan-artis-adly-fairuz-pakai-rompi-oranye-terlibat-kasus-kartel-bandar'),
  a(K,'Kartel Narkotika "Bad Boy" Seret Artis Adly Fairuz, 2 WBP Balikpapan Diperiksa','https://regional.kompas.com/read/2026/12/14/182526578/kartel-narkotika-bad-boy-seret-artis-adly-fairuz-2-wbp-balikpapan-diperiksa'),
  a(B,'Adly Fairuz Ditangkap dalam Kasus Bandar Narkoba Bad Boy di Kaltim','https://kabar24.bisnis.com/read/20261214/16/2029436/adly-fairuz-ditangkap-dalam-kasus-bandar-narkoba-bad-boy-di-kaltim'),
  a(L,'Adly Fairuz Ditangkap Terkait Jaringan Bandar Narkoba','https://www.liputan6.com/news/read/8354025/adly-fairuz-ditangkap-terkait-jaringan-bandar-narkoba'),
  a(D,"Polri Bongkar Sindikat Narkoba 'Maboy', PKB: Berantas sampai ke Akarnya",'https://news.detik.com/berita/d-8798288/polri-bongkar-sindikat-narkoba-maboy-pkb-berantas-sampai-ke-akarnya'),
  a(A,'Kapolri ungkap jaringan bandar narkoba MF dilindungi oknum aparat',ANT+'berita/5920103/kapolri-ungkap-jaringan-bandar-narkoba-mf-dilindungi-oknum-aparat'),
  a(A,'Polisi gulung jaringan besar peredaran narkoba internasional yang terhubungan dengan Malaysia',ANT+'foto/5920239/polisi-gulung-jaringan-besar-peredaran-narkoba-internasional-yang-terhubungan-dengan-malaysia'),
  a(A,'Hukum kemarin, bandar narkoba dilindungi aparat hingga kesiapan Nataru',ANT+'berita/5921103/hukum-kemarin-bandar-narkoba-dilindungi-aparat-hingga-kesiapan-nataru')])

topic('gempa','Gempa M 5,8 di Gansu, China: korban tewas naik menjadi 61 orang','world','sosial','umum',[],
 ['China','Gansu'],
 'Gempa bermagnitudo 5,8 mengguncang Baiyin, Provinsi Gansu, China barat laut. Korban tewas terus bertambah hingga sedikitnya 61 orang dengan lebih dari seratus luka-luka, sementara evakuasi terhambat salju.',
 [a(AJ,'Earthquake in northwest China kills at least 61 people','https://www.aljazeera.com/news/2026/12/14/earthquake-in-northwest-china-kills-at-least-39'),
  a(TI,'Gempa M 5,8 Guncang Gansu Cina, 39 Meninggal dan 88 Terluka','https://tirto.id/update-gempa-cina-hari-ini-jumlah-korban-wilayah-terdampak-ieNQ'),
  a(KU,'Foto: Dikepung Salju, Tim Evakuasi China Sisir Reruntuhan Gempa yang Tewaskan 61 Orang','https://kumparan.com/dicky-adam-sidiq1543904733564/foto-dikepung-salju-tim-evakuasi-china-sisir-reruntuhan-gempa-yang-tewaskan-61-orang-28lM9uNm1qC'),
  a(CN,'Korban Tewas Gempa di China Bertambah Jadi 61 Orang','https://www.cnnindonesia.com/internasional/20261214132321-113-1438589/korban-tewas-gempa-di-china-bertambah-jadi-61-orang'),
  a(CN,'Detik-detik Gempa M 5,8 Guncang Permukiman Baiyin Gansu China','https://www.cnnindonesia.com/internasional/20261214132023-117-1438587/detik-detik-gempa-m-58-guncang-permukiman-baiyin-gansu-china'),
  a(C,'Breaking: Gempa Dahsyat M 5,8 Guncang China, Korban Tewas Tembus 39','https://www.cnbcindonesia.com/news/20261214095230-4-793848/breaking-gempa-dahsyat-m-58-guncang-china-korban-tewas-tembus-39'),
  a(C,'Potret Gempa Besar M 5,8 Guncang China, Korban-Korban Berjatuhan','https://www.cnbcindonesia.com/news/20261214102240-7-793869/potret-gempa-besar-m-58-guncang-china-korban-korban-berjatuhan'),
  a(C,'Update Terkini Gempa M 5,8 di China: 61 Orang Tewas-121 Terluka','https://www.cnbcindonesia.com/news/20261214141932-4-794006/update-terkini-gempa-m-58-di-china-61-orang-tewas-121-terluka')])

topic('heli','Pascajatuhnya helikopter TNI AD di Ciwidey: pemakaman prajurit, hak korban, dan desakan evaluasi','id','sosial','umum',[],
 ['TNI AD','Panglima TNI','DPR'],
 'Prajurit korban helikopter latih TNI AD yang jatuh di Ciwidey dimakamkan di sejumlah TMP. Panglima TNI memastikan hak para korban dipenuhi, sementara Ketua DPR dan Komisi terkait meminta evaluasi menyeluruh.',
 [a(A,'Ketua DPR minta ada evaluasi imbas helikopter TNI jatuh di Bandung',ANT+'berita/5920015/ketua-dpr-minta-ada-evaluasi-imbas-helikopter-tni-jatuh-di-bandung'),
  a(A,'Panglima TNI pastikan hak prajurit korban helikopter jatuh dipenuhi',ANT+'berita/5920167/panglima-tni-pastikan-hak-prajurit-korban-helikopter-jatuh-dipenuhi'),
  a(A,'Dua korban heli TNI AD jatuh dimakamkan di TMP Giri Tunggal Semarang',ANT+'video/5920651/dua-korban-heli-tni-ad-jatuh-dimakamkan-di-tmp-giri-tunggal-semarang'),
  a(A,'Politik kemarin, Wapres Amran ke Papua hingga kepastian hak prajurit',ANT+'berita/5921107/politik-kemarin-wapres-amran-ke-papua-hingga-kepastian-hak-prajurit'),
  a(K,'3 Prajurit TNI Korban Helikopter Jatuh Ciwidey Dimakamkan di TMP Semarang dan Cepu','https://regional.kompas.com/read/2026/12/14/135547078/3-prajurit-tni-korban-helikopter-jatuh-ciwidey-dimakamkan-di-tmp-semarang'),
  a(K,'Kapten Andri, Korban Helikopter Jatuh di Ciwidey, Dimakamkan di TMP Tasikmalaya','https://bandung.kompas.com/read/2026/12/14/122901178/kapten-andri-korban-helikopter-jatuh-di-ciwidey-dimakamkan-di-tmp'),
  a(L,'DPR Minta Evaluasi Menyeluruh Insiden Helikopter TNI Jatuh di Ciwidey','https://www.liputan6.com/news/read/8354138/dpr-minta-evaluasi-menyeluruh-insiden-helikopter-tni-jatuh-di-ciwidey'),
  a(D,'Kesaksian Warga Sebelum Heli TNI AD Jatuh di Ciwidey hingga 6 Prajurit Gugur','https://news.detik.com/berita/d-8796772/kesaksian-warga-sebelum-heli-tni-ad-jatuh-di-ciwidey-hingga-6-prajurit-gugur',True)])

topic('nataru','Persiapan Natal dan Tahun Baru: operasi pengamanan, arus mudik, dan harga pangan','id','sosial','umum',[],
 ['Polri','Nataru'],
 'Polri menyiapkan Operasi Raksha Kasih dengan ratusan ribu personel, daerah menambah pos pengamanan dan sidak pangan, antrean kendaraan di Ketapang mengular, dan DPR meminta pemerintah mengawasi permainan harga pangan menjelang Nataru.',
 [a(A,'Polri siagakan 383 ribu personel gabungan amankan mudik Nataru 2026',ANT+'video/5919955/polri-siagakan-383-ribu-personel-gabungan-amankan-mudik-nataru-2026'),
  a(A,'Kesiapan untuk kelancaran mobilitas masyarakat libur Natal 2026',ANT+'infografik/5920195/kesiapan-untuk-kelancaran-mobilitas-masyarakat-libur-natal-2026'),
  a(A,'Hukum kemarin, bandar narkoba dilindungi aparat hingga kesiapan Nataru',ANT+'berita/5921103/hukum-kemarin-bandar-narkoba-dilindungi-aparat-hingga-kesiapan-nataru'),
  a(D,'Kapolri Siapkan Operasi Raksha Kasih 2026 untuk Amankan Natal dan Tahun Baru','https://news.detik.com/berita/d-8797243/kapolri-siapkan-operasi-raksha-kasih-2026-untuk-amankan-natal-dan-tahun-baru'),
  a(R,'Polda DIY Siapkan 20 Pos Pengamanan Nataru 2026/2027 untuk Kenyamanan Wisatawan','https://news.republika.co.id/berita/tq21sf4230000/polda-diy-siapkan-20-pos-pengamanan-nataru-20262027-untuk-kenyamanan-wisatawan'),
  a(R,'KAI Bandung: 86 Ribu Tiket Diskon 30 Persen Nataru Masih Tersedia','https://news.republika.co.id/berita/tq1p9m3230000/kai-bandung-86-ribu-tiket-diskon-30-persen-nataru-masih-tersedia'),
  a(R,'Jelang Nataru, Petugas Sidak Keamanan Pangan di Pasar Boyolali','https://visual.republika.co.id/berita/tq1gst375/jelang-nataru-petugas-sidak-keamanan-pangan-di-pasar-boyolali'),
  a(R,'Antrean Kendaraan di Pelabuhan Ketapang Mencapai 85 Km','https://republika.co.id/page/shorts/yt-tq10912032584234/antrean-kendaraan-di-pelabuhan-ketapang-mencapai-85-km'),
  a(TI,'DPR Desak Pemerintah Awasi Permainan Harga Pangan Jelang Nataru','https://tirto.id/dpr-desak-pemerintah-awasi-permainan-harga-pangan-jelang-nataru-ieNL'),
  a(KD,'Wali Kota Semarang Agustina Siapkan Intervensi Harga Pangan Jelang Nataru','https://katadata.co.id/berita/daerah/6b1ff080ab3e7/wali-kota-semarang-agustina-siapkan-intervensi-harga-pangan-jelang-nataru'),
  a(T,'Siapkah SPKLU Hadapi Lonjakan Angka Pemudik Mobil Listrik','https://www.tempo.co/ekonomi/pemudik-mobil-listrik-diprediksi-melonjak-spklu-2309858'),
  a(T,'Aturan Ketat Mobil Listrik Naik Kapal Saat Libur Akhir Tahun','https://www.tempo.co/ekonomi/bagaimana-aturan-mobil-listrik-naik-kapal-2309901'),
  a(KU,'Polri Siapkan Pengamanan Ekstra saat Perayaan Natal di Papua','https://kumparan.com/rini-friastuti/polri-siapkan-pengamanan-ekstra-saat-perayaan-natal-di-papua-28lQz1ogPkx'),
  a(L,'Konsumsi Bensin Bakal Naik 4% saat Nataru','https://www.liputan6.com/bisnis/read/8354170/konsumsi-bensin-bakal-naik-4-saat-nataru'),
  a(R,'Konsumsi Bensin Naik Empat Persen saat Nataru, Pertamina Pastikan Enam Kilang Beroperasi Normal','https://ekonomi.republika.co.id/berita/tq1bwh370/konsumsi-bensin-naik-empat-persen-saat-nataru-pertamina-pastikan-enam-kilang-beroperasi-normal')])

topic('bbmpasokan','Pertamina jamin pasokan BBM dan CNG akhir tahun; konsumsi bensin diprediksi naik 4%','id','energi','energi',['energi'],
 ['Pertamina','BBM','Nataru'],
 'Pertamina memperkirakan konsumsi bensin naik sekitar 4% selama Nataru, memastikan enam kilang beroperasi normal, menyiapkan cadangan CNG, dan menyatakan kebutuhan pasokan BBM sudah terpenuhi hingga 2027.',
 [a(L,'Konsumsi Bensin Bakal Naik 4% saat Nataru','https://www.liputan6.com/bisnis/read/8354170/konsumsi-bensin-bakal-naik-4-saat-nataru'),
  a(L,'Pertamina Siapkan Cadangan CNG Hadapi Kebutuhan Akhir Tahun','https://www.liputan6.com/bisnis/read/8354117/pertamina-siapkan-cadangan-cng-hadapi-kebutuhan-akhir-tahun'),
  a(R,'Konsumsi Bensin Naik Empat Persen saat Nataru, Pertamina Pastikan Enam Kilang Beroperasi Normal','https://ekonomi.republika.co.id/berita/tq1bwh370/konsumsi-bensin-naik-empat-persen-saat-nataru-pertamina-pastikan-enam-kilang-beroperasi-normal'),
  a(KU,'Pertamina Pastikan Sudah Penuhi Kebutuhan Pasokan BBM hingga 2027','https://kumparan.com/kumparanbisnis/pertamina-pastikan-sudah-penuhi-kebutuhan-pasokan-bbm-hingga-2027-28lORDUh1Vm')])

topic('hargabbm','Opsi kenaikan harga BBM subsidi 2027 dan pencairan kompensasi BBM Rp100 triliun','id','energi','energi',['energi','ekonomi'],
 ['Pertamina','BBM subsidi','PLN'],
 'Pemerintah membuka opsi menyesuaikan harga BBM subsidi tahun depan dengan menimbang inflasi dan daya beli, dan Pertamina ikut menanggapi potensi kenaikannya. Di sisi fiskal, pemerintah akan mencairkan kompensasi BBM sekitar Rp100 triliun ke PLN dan Pertamina.',
 [a(R,'Pemerintah Buka Opsi Penyesuaian Harga BBM, Cermati Inflasi dan Daya Beli','https://news.republika.co.id/berita/tq1ux18030000/pemerintah-buka-opsi-penyesuaian-harga-bbm-cermati-inflasi-dan-daya-beli'),
  a(TI,'Pemerintah Buka Opsi Naikkan Harga BBM Subsidi Tahun Depan','https://tirto.id/pemerintah-buka-opsi-naikkan-harga-bbm-subsidi-tahun-depan-ieQo'),
  a(B,'Pertamina Bicara Soal Potensi Kenaikan Harga BBM Subsidi 2027','https://ekonomi.bisnis.com/read/20261214/44/2029421/pertamina-bicara-soal-potensi-kenaikan-harga-bbm-subsidi-2027'),
  a(KD,'Pemerintah Bakal Cairkan Kompensasi BBM Rp 100 Triliun ke PLN dan Pertamina','https://katadata.co.id/finansial/makro/6b1f9f8c1ea30/pemerintah-bakal-cairkan-kompensasi-bbm-rp-100-triliun-ke-pln-dan-pertamina')])

topic('apbn','Realisasi APBN hingga November: defisit Rp464,7 triliun, belanja MBG Rp194,3 triliun, bunga utang naik','id','ekonomi','ekonomi',['ekonomi'],
 ['Kemenkeu','APBN','MBG'],
 'Kementerian Keuangan melaporkan defisit APBN mencapai Rp464,7 triliun dengan penerimaan kurang Rp289 triliun, belanja Makan Bergizi Gratis Rp194,3 triliun, dan bunga utang naik 14,5% menjadi Rp547,2 triliun; Kemenkeu memastikan tak ada lelang SBN tambahan.',
 [a(KD,'Defisit APBN Tembus Rp 464,7 Triliun, Penerimaan Negara Kurang Rp 289 Triliun','https://katadata.co.id/finansial/makro/6b1f7e35c2ab0/defisit-apbn-tembus-rp-464-7-triliun-penerimaan-negara-kurang-rp-289-triliun'),
  a(KD,'MBG Habiskan APBN Rp 194,3 Triliun hingga 30 November 2026','https://katadata.co.id/finansial/makro/6b1fbb25d9350/mbg-habiskan-apbn-rp-194-3-triliun-hingga-30-november-2026'),
  a(CN,'Realisasi Anggaran MBG Capai Rp194,3 T hingga November 2026','https://www.cnnindonesia.com/ekonomi/20261214173341-532-1438746/realisasi-anggaran-mbg-capai-rp1943-t-hingga-november-2026'),
  a(C,'Bunga Utang RI Tembus Rp547,2 T, Naik 14,5% dalam Setahun','https://www.cnbcindonesia.com/news/20261214143841-4-794022/bunga-utang-ri-tembus-rp5472-t-naik-145-dalam-setahun'),
  a(R,'Kemenkeu Pastikan Tak Ada Lelang SBN Tambahan di Akhir 2026','https://news.republika.co.id/berita/tq1qnk8630000/kemenkeu-pastikan-tak-ada-lelang-sbn-tambahan-di-akhir-2026')])

topic('bsu','BSU Rp600 ribu mulai cair lewat Himbara dan Kantor Pos','id','ekonomi','ekonomi',['ekonomi'],
 ['BSU','Kemnaker','Kemenkeu'],
 'Bantuan Subsidi Upah Rp600 ribu mulai disalurkan melalui bank Himbara dan Kantor Pos, pekerja mengantre mencairkannya, dan Kemenkeu memastikan bantuan itu tidak dikenai pajak.',
 [a(K,'BSU 2026 Rp 600.000 Mulai Disalurkan Lewat Kantor Pos, Cek Syaratnya','https://money.kompas.com/read/2026/12/14/112416326/bsu-2026-rp-600000-mulai-disalurkan-lewat-kantor-pos-cek-syaratnya'),
  a(B,'BSU Kemnaker Cair Hari Ini 14 Desember 2026 via Himbara, Cek Namamu di Sini','https://kabar24.bisnis.com/read/20261214/243/2029372/bsu-kemnaker-cair-hari-ini-14-desember-2026-via-himbara-cek-namamu-di-sini'),
  a(C,'Penampakan Pekerja Jakarta Ramai Antre Cairkan BSU Rp600.000','https://www.cnbcindonesia.com/news/20261214152340-7-794041/penampakan-pekerja-jakarta-ramai-antre-cairkan-bsu-rp600000'),
  a(KD,'Kemenkeu Pastikan BSU Rp 600 Ribu Tak Akan Dikenai Pajak','https://katadata.co.id/finansial/makro/6b1fa2d55b1cf/kemenkeu-pastikan-bsu-rp-600-ribu-tak-akan-dikenai-pajak')])

topic('pasar','IHSG dan rupiah melemah di awal pekan menjelang RDG Bank Indonesia','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','rupiah','Bank Indonesia'],
 'IHSG sempat dibuka menguat namun ditutup turun 0,46% ke 5.170 dengan aksi jual asing, sementara rupiah spot melemah ke kisaran Rp18.433 per dolar AS menjelang Rapat Dewan Gubernur BI.',
 [a(KT,'IHSG Terkoreksi 0,46% ke 5.170 di Awal Pekan, Cek Saham Net Sell Terbesar Asing','https://investasi.kontan.co.id/news/ihsg-terkoreksi-046-ke-5170-di-awal-pekan-cek-saham-net-sell-terbesar-asing'),
  a(KT,'Rupiah Spot Ditutup Melemah 0,14% ke Rp 18.433 per Dolar AS pada Senin (14/12/2026)','https://investasi.kontan.co.id/news/rupiah-spot-ditutup-melemah-014-ke-rp-18433-per-dolar-as-pada-senin-14122026'),
  a(B,'IHSG Dibuka Menguat 0,62% ke 5.259 Senin (14/12), Saham AMMN hingga PGAS Ngegas','https://market.bisnis.com/read/20261214/7/2029299/ihsg-dibuka-menguat-062-ke-5259-senin-1412-saham-ammn-hingga-pgas-ngegas'),
  a(B,'IHSG Ditutup Melemah ke 5.170, Saham BBCA, BBRI & BREN Kompak Merah','https://market.bisnis.com/read/20261214/7/2029429/ihsg-ditutup-melemah-ke-5170-saham-bbca-bbri-bren-kompak-merah'),
  a(C,'Akhir Sesi I IHSG Menguat Tipis 0,01% ke Level 5.195','https://www.cnbcindonesia.com/market/20261214120513-17-793933/akhir-sesi-i-ihsg-menguat-tipis-001-ke-level-5195'),
  a(C,'IHSG Ditutup Melemah 0,46% ke Level 5.170,50','https://www.cnbcindonesia.com/market/20261214153230-17-794061/ihsg-ditutup-melemah-046-ke-level-517050'),
  a(C,'Rupiah Ditutup ke Level Rp18.405/US$ Sore Ini','https://www.cnbcindonesia.com/market/20261214150120-17-794031/rupiah-ditutup-ke-level-rp18405-us--sore-ini'),
  a(C,'Transaksi Bursa RI Pernah Cuma Rp6 T, Terendah dalam 5 Tahun?','https://www.cnbcindonesia.com/market/20261214163401-17-794077/transaksi-bursa-ri-pernah-cuma-rp6-t-terendah-dalam-5-tahun')])

topic('minyak','Harga minyak dunia bergejolak: rebound ke US$85 lalu stabil dekati level terendah 4 bulan','world','energi','energi',['energi','ekonomi'],
 ['Brent','Houthi','OPEC'],
 'Setelah anjlok lebih dari 7% pekan lalu, Brent sempat melonjak ke sekitar US$85 karena ancaman serangan Houthi ke Arab Saudi, lalu ditutup nyaris datar di US$84,78 di tengah kekhawatiran surplus pasokan.',
 [a(KT,'Harga Minyak Stabil, Dekati Level Terendah dalam 4 Bulan di Tengah Surplus Minyak','https://internasional.kontan.co.id/news/harga-minyak-stabil-dekati-level-terendah-dalam-4-bulan-di-tengah-surplus-minyak'),
  a(CN,'Harga Minyak Dunia Meledak ke US$85 Usai Amblas Lebih dari 7 Persen','https://www.cnnindonesia.com/ekonomi/20261214114648-85-1438528/harga-minyak-dunia-meledak-ke-us-85-usai-amblas-lebih-dari-7-persen'),
  a(TI,'Harga Minyak Dunia Naik Dipicu Ancaman Serangan Houthi ke Saudi','https://tirto.id/harga-minyak-dunia-naik-dipicu-ancaman-serangan-houthi-ke-saudi-ieNT')])

topic('iran','Perang Iran: serangan ke Houthi, kapal tanker terbakar di Hormuz, dan klaim serangan drone ke Kuwait','world','geopolitik','politik',['politik','energi'],
 ['Iran','Houthi','Amerika Serikat','Selat Hormuz'],
 'Konflik kawasan Teluk berlanjut: serangan udara menyasar Houthi di Yaman, lebih banyak tanker terbakar di Selat Hormuz, Iran mengklaim serangan drone ke pangkalan udara Kuwait, dan AS membantah klaim Iran soal kapal terkena ranjau.',
 [a(AJ,'Air strikes target Houthis in Yemen; more tankers on fire in Hormuz','https://www.aljazeera.com/news/liveblog/2026/12/14/iran-war-live-araghchi-urges-talks-houthis-fire-four-missiles-at-marib'),
  a(AJ,'Iran claims drone attack on Kuwaiti airbase','https://www.aljazeera.com/news/2026/12/14/iran-claims-drone-attack-on-kuwaiti-airbase'),
  a(A,'AS bantah klaim Iran terkait 5 kapal terkena ranjau di Selat Hormuz',ANT+'berita/5920151/as-bantah-klaim-iran-terkait-5-kapal-terkena-ranjau-di-selat-hormuz'),
  a(TI,'Harga Minyak Dunia Naik Dipicu Ancaman Serangan Houthi ke Saudi','https://tirto.id/harga-minyak-dunia-naik-dipicu-ancaman-serangan-houthi-ke-saudi-ieNT')])

topic('israel','Gejolak politik Israel: Netanyahu lengser dan diinvestigasi, loyalisnya berdemo menolak pemerintahan Eisenkot','world','geopolitik','politik',['politik'],
 ['Netanyahu','Eisenkot','Israel','Trump'],
 'Pendukung Netanyahu berdemo menolak pemerintahan baru Gadi Eisenkot hingga puluhan orang ditahan. Kabinet menyetujui penyelidikan negara atas kegagalan 7 Oktober, Netanyahu menghadapi investigasi besar, dan Trump akan menjamu Eisenkot di Mar-a-Lago.',
 [a(D,'Demo Loyalis Netanyahu Tolak Pemerintah Eisenkot Memanas, 30 Orang Ditahan','https://news.detik.com/internasional/d-8796773/demo-loyalis-netanyahu-tolak-pemerintah-eisenkot-memanas-30-orang-ditahan',True),
  a(R,'Belum Sepekan Lengser, Netanyahu Kini Hadapi Investigasi Besar-besaran','https://news.republika.co.id/berita/tq231e451/belum-sepekan-lengser-netanyahu-kini-hadapi-investigasi-besarbesaran'),
  a(AJ,'Israeli cabinet approves state inquiry into October 7 attack failures','https://www.aljazeera.com/news/2026/12/14/israeli-cabinet-approves-state-inquiry-into-october-7-attack-failures'),
  a(AJ,'Trump to host Israeli Prime Minister Gadi Eisenkot at Mar-a-Lago next week','https://www.aljazeera.com/news/2026/12/14/trump-to-host-israeli-prime-minister-gadi-eisenkot-at-mar-a-lago-next-week'),
  a(BL,'Anti-Government Protest Rocks Tel Aviv','https://www.bloomberg.com/news/videos/2026-12-14/anti-government-protest-rocks-tel-aviv-video')])

topic('aceh','Revisi UU Pemerintahan Aceh: dana otsus naik jadi 2,25% dan dibawa ke paripurna','id','hukum','politik',['politik'],
 ['DPR','Kemendagri','Aceh'],
 'Baleg DPR dan pemerintah menyepakati revisi UU Pemerintahan Aceh yang menaikkan dana otonomi khusus menjadi 2,25% mulai 2028 dan mengubah pengelolaannya; Mendagri setuju RUU dibawa ke rapat paripurna.',
 [a(A,'RUU Pemerintahan Aceh atur dana otsus naik jadi 2,25 persen mulai 2028',ANT+'berita/5920659/ruu-pemerintahan-aceh-atur-dana-otsus-naik-jadi-225-persen-mulai-2028'),
  a(D,'DPR Sepakati Dana Otsus Aceh 2,25 Persen dalam Revisi UU Pemerintahan Aceh','https://news.detik.com/berita/d-8798349/dpr-sepakati-dana-otsus-aceh-2-25-persen-dalam-revisi-uu-pemerintahan-aceh'),
  a(L,'Mendagri Tito Setuju RUU Pemerintahan Aceh Dibawa ke Sidang Paripurna','https://berita.liputan6.com/amp/8354240/mendagri-tito-setuju-ruu-pemerintahan-aceh-dibawa-ke-sidang-paripurna'),
  a(L,'Pengelolaan Dana Otsus Aceh Berubah, Tak Lagi di Kemendagri','https://liputan6.com/news/read/8354193/pengelolaan-dana-otsus-aceh-berubah-tak-lagi-di-kemendagri')])

topic('pidanamati','DPR jadwalkan pengesahan RUU Tata Cara Pelaksanaan Pidana Mati pada 15 Desember','id','hukum','politik',['politik'],
 ['DPR'],
 'DPR akan mengesahkan RUU Tata Cara Pelaksanaan Pidana Mati pada Selasa, 15 Desember, dengan syarat eksekusi yang diperketat.',
 [a(A,'DPR RI sahkan RUU Tata Cara Pelaksanaan Pidana Mati Selasa 15 Desember',ANT+'video/5919895/dpr-ri-sahkan-ruu-tata-cara-pelaksanaan-pidana-mati-selasa-15-desember'),
  a(KD,'DPR Sahkan RUU Pidana Mati Besok, Perketat Syarat Eksekusi','https://katadata.co.id/berita/nasional/6b1fc33232649/dpr-sahkan-ruu-pidana-mati-besok-perketat-syarat-eksekusi')])

topic('riAS','RI-AS sepakati tujuh kerja sama strategis senilai sekitar Rp62 triliun','world','ekonomi','ekonomi',['ekonomi','energi'],
 ['Amerika Serikat','Indonesia'],
 'Indonesia dan Amerika Serikat menyepakati tujuh kerja sama strategis bernilai sekitar Rp62 triliun yang mencakup sektor energi hingga pertahanan.',
 [a(A,'RI-AS sepakati tujuh kerja sama strategis senilai Rp62 triliun',ANT+'berita/5919131/ri-as-sepakati-tujuh-kerja-sama-strategis-senilai-rp62-triliun',True),
  a(A,'RI-AS sepakati tujuh kerja sama strategis senilai Rp62,95 triliun',ANT+'video/5920411/ri-as-sepakati-tujuh-kerja-sama-strategis-senilai-rp6295-triliun'),
  a(KD,'RI - AS Sepakati 7 Kerja Sama Jumbo Rp 62,5 T: Sektor Energi hingga Pertahanan','https://katadata.co.id/berita/industri/6b1fab87d00d2/ri-as-sepakati-7-kerja-sama-jumbo-rp-62-5-t-sektor-energi-hingga-pertahanan')])

topic('kopdes','Koperasi Desa Merah Putih: omzet tumbuh, gudang KUD direvitalisasi, KUR diusulkan dalam bentuk barang','id','ekonomi','ekonomi',['ekonomi'],
 ['Kopdes Merah Putih','Kemenkop'],
 'Kementerian Koperasi melaporkan omzet dan transaksi Kopdes Merah Putih terus naik, berencana mengubah gudang KUD menjadi pusat logistik, dan mengusulkan KUR disalurkan dalam bentuk barang.',
 [a(KT,'Menkop Ungkap Omzet Kopdes Merah Putih Telah Capai Rp524 Miliar','https://nasional.kontan.co.id/news/menkop-ungkap-omzet-kopdes-merah-putih-telah-capai-rp524-miliar'),
  a(KD,'Transaksi Kopdes Merah Putih Tembus Rp 140 Miliar','https://katadata.co.id/berita/industri/6b1f9cdd51d4a/transaksi-kopdes-merah-putih-tembus-rp-140-miliar'),
  a(R,'Kemenkop Revitalisasi Gudang KUD Jadi Pusat Logistik Koperasi Merah Putih','https://news.republika.co.id/berita/tq1rch4930000/kemenkop-revitalisasi-gudang-kud-jadi-pusat-logistik-koperasi-merah-putih'),
  a(R,'Menkop Usul KUR Disalurkan dalam Bentuk Barang untuk Dukung Koperasi Desa','https://news.republika.co.id/berita/tq1pyf4530000/menkop-usul-kur-disalurkan-dalam-bentuk-barang-untuk-dukung-koperasi-desa'),
  a(T,'Sosialisasi MBG dan Koperasi Desa Lewat Pendidikan Karakter','https://www.tempo.co/politik/pendidikan-karakter-sosialisasi-mbg-koperasi-desa-2309881')])

topic('cuaca','Prakiraan hujan lebat dan ancaman banjir Jabodetabek','id','sosial','umum',[],
 ['BMKG','Jabodetabek'],
 'BMKG memperingatkan hujan lebat di Jabodetabek dan sejumlah wilayah lain pada 14–16 Desember, sementara analisis media menyoroti alih fungsi lahan dan cuaca ekstrem sebagai pemicu banjir.',
 [a(A,'BMKG prakirakan sejumlah wilayah Jakarta hujan ringan pada Selasa',ANT+'berita/5921075/bmkg-prakirakan-sejumlah-wilayah-jakarta-hujan-ringan-pada-selasa'),
  a(A,'Kiat jaga kesehatan saat musim hujan',ANT+'infografik/5918887/kiat-jaga-kesehatan-saat-musim-hujan'),
  a(R,'Prakiraan Cuaca Jakarta Selasa: Hujan Ringan Guyur Lima Wilayah, Jakarta Utara Berawan','https://news.republika.co.id/berita/tq1yae5530000/prakiraan-cuaca-jakarta-selasa-hujan-ringan-guyur-lima-wilayah-jakarta-utara-berawan',True),
  a(CN,'Waspada Hujan Lebat Hari Ini, Cek Daftar Wilayahnya','https://www.cnnindonesia.com/teknologi/20261214061857-641-1438401/bmkg-prediksi-13-wilayah-diguyur-hujan-lebat-hari-ini'),
  a(C,'Daftar Wilayah RI yang Diguyur Hujan Hari ini, Jabodetabek Lebat','https://www.cnbcindonesia.com/tech/20261214095240-37-793849/daftar-wilayah-ri-yang-diguyur-hujan-hari-ini-jabodetabek-lebat'),
  a(K,'BMKG: Waspada Hujan Lebat di Jabodetabek 15-16 Desember, Cek Wilayahnya','https://megapolitan.kompas.com/read/2026/12/14/19145931/bmkg-waspada-hujan-lebat-di-jabodetabek-15-16-desember-cek-wilayahnya'),
  a(TI,'Kala Alih Fungsi Lahan & Cuaca Ekstrem Bidani Banjir Jabodetabek','https://tirto.id/kala-alih-fungsi-lahan-cuaca-ekstrem-bidani-banjir-jabodetabek-iePq')])

topic('superleague','BRI Super League: Persib tekuk PSS dan naik ke empat besar, Dewa United puncaki klasemen','id','olahraga','umum',[],
 ['Persib','Dewa United','Super League'],
 'Persib menang 4-2 atas PSS Sleman dan masuk empat besar, Dewa United menggusur Persija dari puncak klasemen usai menang 6-0, sementara Persita bermain imbang dengan Bhayangkara FC.',
 [a(A,'Persib rotasi pemain untuk tetap bugar hadapi jadwal ekstrem',ANT+'berita/5921091/persib-rotasi-pemain-untuk-tetap-bugar-hadapi-jadwal-ekstrem'),
  a(A,'Jadwal Super League: Persija jamu Madura United, Persib jumpa Arema',ANT+'berita/5921087/jadwal-super-league-persija-jamu-madura-united-persib-jumpa-arema'),
  a(A,'Klasemen Super League: Dewa United di peringkat teratas',ANT+'berita/5921071/klasemen-super-league-dewa-united-di-peringkat-teratas'),
  a(A,'Bhayangkara harus lebih efektif lagi selesaikan peluang gol',ANT+'berita/5921063/bhayangkara-harus-lebih-efektif-lagi-selesaikan-peluang-gol'),
  a(A,'Polrestabes Bandung: 2.605 personel amankan laga Persib vs PSS Sleman',ANT+'berita/5919763/polrestabes-bandung-2605-personel-amankan-laga-persib-vs-pss-sleman'),
  a(A,'BRI Super League: Persita Tangerang imbang melawan Bhayangkara Lampung FC',ANT+'foto/5920719/bri-super-league-persita-tangerang-imbang-melawan-bhayangkara-lampung-fc'),
  a(R,'Tekuk PSS Sleman 4-2, Persib Merangsek ke Empat Besar Super League','https://news.republika.co.id/berita/tq1i8z348/tekuk-pss-sleman-42-persib-merangsek-ke-empat-besar-super-league'),
  a(R,'Dewa United Gusur Persija dari Puncak Klasemen Super League Usai Pesta Gol 6-0','https://news.republika.co.id/berita/tq23821230000/dewa-united-gusur-persija-dari-puncak-klasemen-super-league-usai-pesta-gol-60'),
  a(R,'Jadwal Ekstrem Desember, Persib Bandung Rotasi Pemain Jaga Kebugaran','https://news.republika.co.id/berita/tq20do2730000/jadwal-ekstrem-desember-persib-bandung-rotasi-pemain-jaga-kebugaran'),
  a(R,'Jadwal Super League Pekan 15: Persija Jamu Madura United, Persib Tantang Arema','https://news.republika.co.id/berita/tq1yzg1430000/jadwal-super-league-pekan-15-persija-jamu-madura-united-persib-tantang-arema',True),
  a(R,'Bhayangkara FC Akui Masih Tumpul, Oscar Bruzon Soroti Efektivitas Peluang Gol','https://news.republika.co.id/berita/tq1xle730000/bhayangkara-fc-akui-masih-tumpul-oscar-bruzon-soroti-efektivitas-peluang-gol',True),
  a(R,'Persita Tangerang Buka Peluang Rekrut Pemain Baru demi Bersaing di Papan Atas','https://news.republika.co.id/berita/tq1wwd9030000/persita-tangerang-buka-peluang-rekrut-pemain-baru-demi-bersaing-di-papan-atas',True),
  a(R,'Osmar Loss Sesumbar Dewa United Dibangun untuk Juara Super League','https://news.republika.co.id/berita/tq1wc310030000/osmar-loss-sesumbar-dewa-united-dibangun-untuk-juara-super-league',True),
  a(L,'Tekuk PSS Sleman, Persib Bandung Merangsek ke 4 Besar BRI Super League 2026/2027','https://www.liputan6.com/bola/read/8354231/tekuk-pss-sleman-persib-bandung-merangsek-ke-4-besar-bri-super-league-20262027'),
  a(TI,'Sanksi Peralta Berlaku 3 Laga, Absen di Laga Persib vs PSS','https://tirto.id/sanksi-peralta-berlaku-3-laga-absen-di-persib-vs-pss-hari-ini-iePn'),
  a(B,'Prediksi Persib vs PSS, Head to Head dan Susunan Pemain, Maung Bandung Bidik Empat Besar','https://bola.bisnis.com/read/20261214/398/2029452/prediksi-persib-vs-pss-head-to-head-dan-susunan-pemain-maung-bandung-bidik-empat-besar'),
  a(D,'Persib Bandung Vs PSS Sleman Tayang di TV Mana? Cek Jam Kick Off','https://www.detik.com/jabar/sepakbola/d-8797600/persib-bandung-vs-pss-sleman-tayang-di-tv-mana-cek-jam-kick-off'),
  a(CN,'Link Live Streaming Persita vs Bhayangkara FC di Super League','https://www.cnnindonesia.com/olahraga/20261214134509-142-1438600/link-live-streaming-persita-vs-bhayangkara-fc-di-super-league')])

topic('madrid','Real Madrid gasak Osasuna dan pangkas jarak dengan Barcelona','world','olahraga','umum',[],
 ['Real Madrid','Osasuna'],
 'Real Madrid berpesta gol atas Osasuna di Liga Spanyol sehingga jarak poin dengan pemuncak klasemen Barcelona menyempit.',
 [a(A,'Real Madrid libas Osasuna 5-0, pangkas jarak dengan Barcelona',ANT+'berita/5918911/real-madrid-libas-osasuna-5-0-pangkas-jarak-dengan-barcelona',True),
  a(D,'Madrid Vs Osasuna: El Real Berpesta Lima Gol','https://sport.detik.com/sepakbola/liga-spanyol/d-8796778/madrid-vs-osasuna-el-real-berpesta-lima-gol',True)])

topic('goldenboy','Pau Cubarsi raih penghargaan Golden Boy 2026','world','olahraga','umum',[],
 ['Pau Cubarsi','Barcelona'],
 'Bek muda Barcelona Pau Cubarsi dinobatkan sebagai peraih Golden Boy 2026, melanjutkan dominasi pemain Barcelona pada penghargaan tersebut.',
 [a(A,'Pau Cubarsi dianugerahi penghargaan Golden Boy 2026',ANT+'berita/5921111/pau-cubarsi-dianugerahi-penghargaan-golden-boy-2026'),
  a(R,'Pau Cubarsi Raih Golden Boy 2026, Dominasi Barcelona Berlanjut','https://news.republika.co.id/berita/tq22gj4330000/pau-cubarsi-raih-golden-boy-2026-dominasi-barcelona-berlanjut')])

topic('u17','Italia juara Piala Dunia U-17 2026 setelah kalahkan Spanyol','world','olahraga','umum',[],
 ['Italia','Spanyol'],
 'Italia menjuarai Piala Dunia U-17 2026 dengan mengalahkan Spanyol di final, melengkapi gelar Eropa yang diraih tahun ini.',
 [a(B,'Sapu Bersih Eropa dan Dunia, Italia Sempurnakan 2026 dengan Gelar Piala Dunia U-17','https://bola.bisnis.com/read/20261214/395/2029397/sapu-bersih-eropa-dan-dunia-italia-sempurnakan-2026-dengan-gelar-piala-dunia-u-17'),
  a(TI,'Kalahkan Spanyol di Final, Italia Juara Piala Dunia U17 2026','https://tirto.id/kalahkan-spanyol-di-final-italia-juara-piala-dunia-u17-2026-ieNP')])

topic('azure','Gangguan Microsoft Azure batalkan ratusan penerbangan IndiGo di India','world','teknologi','umum',[],
 ['Microsoft','IndiGo'],
 'Gangguan layanan cloud Microsoft Azure membuat ratusan penerbangan maskapai IndiGo di India dibatalkan dan puluhan ribu penumpang terdampak.',
 [a(KU,'Microsoft Azure Down Bikin 287 Pesawat IndiGo di India Batal Terbang, 51.264 Penumpang Terdampak','https://kumparan.com/thomas-bosco-pandapotan-lumban-raja/microsoft-azure-down-bikin-287-pesawat-indigo-di-india-batal-terbang-51-264-penumpang-terdampak-28lPRfZ5TPz'),
  a(L,'297 Penerbangan IndiGo di India Batal Imbas Gangguan Microsoft','https://www.liputan6.com/global/read/8354131/297-penerbangan-indigo-di-india-batal-imbas-gangguan-microsoft')])

topic('serbia','Pascaledakan pabrik bahan peledak di Serbia: pengamanan diperketat, bantuan mengalir','world','sosial','umum',[],
 ['Serbia'],
 'Serbia memperketat pengamanan fasilitas militer setelah ledakan mematikan di pabrik bahan peledak, sementara bantuan untuk para korban terus berdatangan.',
 [a(AJ,'Serbia bolsters security at military facilities following deadly blast','https://www.aljazeera.com/news/2026/12/14/serbia-bolsters-security-at-military-facilities-following-deadly-blast'),
  a(KU,'Foto: Gunungan Bantuan untuk Korban Ledakan Pabrik Bahan Peledak Serbia','https://kumparan.com/syawal-darisman/foto-gunungan-bantuan-untuk-korban-ledakan-pabrik-bahan-peledak-serbia-28lSEe2THpj')])

topic('ipb','Kasus dua mahasiswi IPB tewas tertabrak: massa aksi minta polisi kawal kasus','id','hukum','umum',[],
 ['IPB','Polresta Bogor'],
 'Penabrak dua mahasiswi IPB hingga tewas dirawat karena patah tulang kaki, sementara Kapolresta Bogor menemui massa aksi dan berjanji mengawal penanganan kasus.',
 [a(L,'Penabrak 2 Mahasiswi IPB hingga Tewas Alami Patah Tulang Kaki','https://www.liputan6.com/news/read/8353669/penabrak-2-mahasiswi-ipb-hingga-tewas-alami-patah-tulang-kaki'),
  a(D,'Temui Massa Aksi, Kapolresta Bogor Janji Kawal Kasus Tewasnya 2 Mahasiswi IPB','https://news.detik.com/berita/d-8798355/temui-massa-aksi-kapolresta-bogor-janji-kawal-kasus-tewasnya-2-mahasiswi-ipb')])

topic('haji','Kemenhaj cabut izin 15 KBIHU dan ungkap ASN manipulasi kuota haji','id','hukum','umum',[],
 ['Kemenhaj','KBIHU'],
 'Kementerian Haji mencabut izin 15 kelompok bimbingan ibadah haji karena manipulasi data dan pemalsuan mahram, serta mengungkap dua ASN yang memanipulasi kuota dan memalsukan dokumen.',
 [a(R,'Kemenhaj Cabut Izin 15 KBIHU, Temukan Manipulasi Data hingga Pemalsuan Mahram','https://khazanah.republika.co.id/berita/tq1cz5502/kemenhaj-cabut-izin-15-kbihu-temukan-manipulasi-data-hingga-pemalsuan-mahram'),
  a(L,'2 ASN Kemenhaj Manipulasi Kuota Haji dan Palsukan Dokumen','https://www.liputan6.com/news/read/8354252/2-asn-kemenhaj-manipulasi-kuota-haji-dan-palsukan-dokumen')])

radar = [
 {"o":"Bisnis Indonesia","t":"Genjot Produksi Minyak, ESDM Legalisasi 45.000 Sumur Rakyat","u":"https://ekonomi.bisnis.com/read/20261214/44/2029423/genjot-produksi-minyak-esdm-legalisasi-45000-sumur-rakyat"},
 {"o":"Antara","t":"Konstruksi pabrik kimia Chandra Asri capai 90 persen","u":ANT+"berita/5920163/konstruksi-pabrik-kimia-chandra-asri-capai-90-persen"},
 {"o":"Antara","t":"Kementerian ESDM catat harga minyak RI turun jadi 95,11 dolar AS/barel","u":ANT+"berita/5919723/kementerian-esdm-catat-harga-minyak-ri-turun-jadi-9511-dolar-as-barel"},
 {"o":"Republika","t":"Undangan Daftar Penyedia Terseleksi (DPT) Pengembang Pembangkit Listrik IPP Tenaga Minihidro (PLTM)","u":"https://www.republika.co.id/berita/tpxljt325/undangan-daftar-penyedia-terseleksi-dpt-pengembang-pembangkit-listrik-ppl-independent-power-produceripp-pembangkit-listrik-tenaga-minihidropltm"},
 {"o":"Republika","t":"Dunia Berlomba Kembangkan Panas Bumi, Akademisi ITB: yang Ditolak Cuma di Indonesia","u":"https://ekonomi.republika.co.id/berita/tq1h7n487/dunia-berlomba-kembangkan-panas-bumi-akademisi-itb-yang-ditolak-cuma-di-indonesia"},
 {"o":"Republika","t":"Cegah Penyalahgunaan BBM dan LPG Bersubsidi, Pertamina Dorong Sinergi dengan Pemda dan Aparat","u":"https://ekonomi.republika.co.id/berita/tq1a2q349/cegah-penyalahgunaan-bbm-dan-lpg-bersubsidi-pertamina-dorong-sinergi-dengan-pemda-dan-aparat"},
 {"o":"Republika","t":"PIS Raih 7 Penghargaan atas Kontribusi Keberlanjutan di ICSA 2026","u":"https://esgnow.republika.co.id/berita/tq1hic522/pis-raih-7-penghargaan-atas-kontribusi-keberlanjutan-di-icsa-2026"},
 {"o":"Republika","t":"Safe Harbour Jadi Strategi Indonesia Perluas Pasar Karbon Global","u":"https://esgnow.republika.co.id/berita/tq1156416/safe-harbour-jadi-strategi-indonesia-perluas-pasar-karbon-global"},
 {"o":"Al Jazeera","t":"UK accuses Russia of cyberattack on energy sector this summer","u":"https://www.aljazeera.com/news/2026/12/14/uk-accuses-russia-of-cyberattack-on-energy-sector"},
 {"o":"Al Jazeera","t":"Two killed, dozens trapped after Indian coal mine explosion","u":"https://www.aljazeera.com/news/2026/12/14/forty-indian-coal-miners-feared-trapped-after-mine-explosion"},
]

# ---- compute ----
outlets = old['outlets']
vias = {
 'antara':('Halaman Terkini + bagian Terpopuler dibaca langsung (15 Des dini hari) ditambah salinan halaman Terpopuler 14 Des 18.46 WIB; hanya judul dalam jendela yang dipakai', True, False),
 'detik':('Indeks detikNews dibaca langsung (salinan 15 Des 04.13 WIB) + Terpopuler (salinan 14 Des 05.40 WIB, 13 judul dalam jendela) + pencarian khusus situs per tanggal; indeks finance berupa salinan 14 Des 05.23 WIB tanpa judul dalam jendela', True, False),
 'kompas':('Pencarian khusus situs per tanggal 14 & 15 Des (tanpa kata kunci topik); hanya URL bertanggal dalam jendela yang dipakai', False, False),
 'cnbc':('Indeks dibaca langsung (salinan 14 Des 17.00 WIB, 10 judul) + pencarian khusus situs per tanggal', False, False),
 'kontan':('Pencarian khusus situs per tanggal 14 Des (tanpa kata kunci topik)', False, False),
 'bisnis':('Pencarian khusus situs per tanggal 14 Des (tanpa kata kunci topik); URL bertanggal 20261214', False, False),
 'tempo':('Pencarian khusus situs per tanggal 14 Des (tanpa kata kunci topik); tanggal artikel tidak tercantum di URL', False, False),
 'liputan6':('Indeks News dibaca langsung (salinan 14 Des 05.24 WIB, hanya 3 judul dalam jendela) + pencarian khusus situs per tanggal', False, False),
 'cnn':('Indeks dibaca langsung (salinan 14 Des 12.12 WIB, 10 judul) + pencarian khusus situs per tanggal', False, False),
 'kumparan':('Halaman Trending gagal dibaca (tanpa judul); diganti pencarian khusus situs per tanggal 14 Des', False, False),
 'katadata':('Halaman indeks hanya berupa salinan 14 Des 05.24 WIB berisi judul 12–13 Des (di luar jendela, termasuk daftar Terpopuler-nya); diganti pencarian khusus situs per tanggal 14 Des', False, False),
 'tirto':('Pencarian khusus situs per tanggal 14 Des (tanpa kata kunci topik)', False, False),
 'republika':('Beranda dibaca langsung (15 Des 05.21 WIB) termasuk daftar Terpopuler', True, False),
 'aljazeera':('Halaman News dibaca langsung (salinan 14 Des 20.47 WIB); hanya judul bertanggal 14 Des yang dipakai', False, False),
 'bloomberg':('Halaman Asia gagal dibaca langsung; diganti pencarian khusus situs per tanggal 14 Des (URL bertanggal 2026-12-14)', False, False),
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
popularLists = ['Antara','Detik','Republika']
nPop = len(popularLists)

for t in T_:
    os_ = sorted({a['o'] for a in t['articles']})
    t['nOutlets']=len(os_); t['nArticles']=len(t['articles'])
    t['nPopular']=len({a['o'] for a in t['articles'] if a['pop']})
    t['outletList']=sorted(name[o] for o in os_)
    assert t['nOutlets']>=2, t['id']
mo = max(t['nOutlets'] for t in T_); ma = max(t['nArticles'] for t in T_)
for t in T_:
    s=t['nOutlets']/mo; v=t['nArticles']/ma; p=t['nPopular']/nPop
    tot=0.60*s+0.25*v+0.15*p
    t['score']={"sebaran":round(s,3),"volume":round(v,3),"populer":round(p,3),"total":round(tot,3)}
    t['w']=round(1+9*tot,1)
T_.sort(key=lambda t:-t['score']['total'])
nodes=[]
for t in T_:
    nodes.append({k:t[k] for k in ['id','label','scope','cat','group','focus','entities','summary','nOutlets','nArticles','nPopular','outletList','articles','score','w']})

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
 {"label":"Rupiah spot","value":"Rp18.433","unit":"/US$","change":"−0,14%","dir":"down","note":"Penutupan Senin 14 Des, melemah menjelang RDG BI (Kontan); CNBC Indonesia mencatat penutupan sore di Rp18.405","src":"https://investasi.kontan.co.id/news/rupiah-spot-ditutup-melemah-014-ke-rp-18433-per-dolar-as-pada-senin-14122026"},
 {"label":"IHSG","value":"5.170,50","unit":"","change":"−0,46%","dir":"down","note":"Penutupan Senin 14 Des setelah sempat dibuka menguat; asing net sell (CNBC Indonesia, Kontan)","src":"https://www.cnbcindonesia.com/market/20261214153230-17-794061/ihsg-ditutup-melemah-046-ke-level-517050"},
 {"label":"Brent","value":"US$84,78","unit":"/barel","change":"+1 sen","dir":"up","note":"Penutupan Senin 14 Des (kontrak Februari 2027), nyaris datar dan dekat level terendah 4 bulan di tengah kekhawatiran surplus (Kontan, 15 Des 05.18 WIB)","src":"https://internasional.kontan.co.id/news/harga-minyak-stabil-dekati-level-terendah-dalam-4-bulan-di-tengah-surplus-minyak"},
 {"label":"BI-Rate","value":"6,00%","unit":"","change":"RDG 15–16 Des berlangsung","dir":"flat","note":"Masih level hasil RDG November (naik 25 bps); keputusan RDG Desember diumumkan 16 Des — analis terbelah antara menahan dan menaikkan (Kontan, Bisnis)","src":"https://nasional.kontan.co.id/news/bi-diprediksi-tahan-suku-bunga-di-6-pada-rdg-desember-2026"},
]
headlinesRead = 93+70+20+17+20+30+77+19+10+20+10+10+10+10+10+10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-15T05:45:00+07:00",
 "updatedLabel":"Selasa, 15 Desember 2026 · 05.45 WIB",
 "window":"Jendela berita: 14 Des 2026 00.00 – 15 Des 2026 05.25 WIB",
 "cutoff":{"start":"2026-12-14T00:00:00+07:00","end":"2026-12-15T05:25:00+07:00","researched":"15 Desember 2026, 05.23–05.45 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik, dibagi 3 daftar yang tersedia dan masih dalam jendela hari ini: Antara, Detik, Republika). Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 15 media yang dibaca dengan cara yang sama setiap hari, bukan dari topik yang dipilih lebih dulu. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
