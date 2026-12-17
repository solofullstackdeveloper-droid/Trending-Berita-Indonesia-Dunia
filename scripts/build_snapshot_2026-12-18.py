import json, sys, itertools
OLD = sys.argv[1]; OUT = sys.argv[2]
old = json.load(open(OLD))

A='antara';D='detik';K='kompas';C='cnbc';KT='kontan';B='bisnis';T='tempo';L='liputan6';CN='cnn';KU='kumparan';KD='katadata';TI='tirto';R='republika';AJ='aljazeera';BL='bloomberg';NK='nikkei'

def a(o,t,u,pop=False): return {"o":o,"t":t,"u":u,"pop":pop}

T_ = []
def topic(id,label,scope,cat,group,focus,entities,summary,arts):
    T_.append(dict(id=id,label=label,scope=scope,cat=cat,group=group,focus=focus,entities=entities,summary=summary,articles=arts))

ANT='https://www.antaranews.com/'
DN='https://news.detik.com/berita/'
DF='https://finance.detik.com/'
LN='https://www.liputan6.com/news/read/'
LB='https://www.liputan6.com/bisnis/read/'
RN='https://news.republika.co.id/berita/'
RE='https://ekonomi.republika.co.id/berita/'
AJN='https://www.aljazeera.com/news/'
KTI='https://investasi.kontan.co.id/news/'
KTN='https://internasional.kontan.co.id/news/'
CM='https://www.cnbcindonesia.com/market/'

LR='https://www.liputan6.com/news/read/'
DB='https://news.detik.com/berita/'
CNI='https://www.cnnindonesia.com/'
CNB='https://www.cnbcindonesia.com/'
KDA='https://katadata.co.id/'
TIR='https://tirto.id/'
KOM='https://nasional.kompas.com/read/2026/12/17/'
BIS='https://kabar24.bisnis.com/read/20261217/'
DPOP='https://sport.detik.com/sepakbola/'

# ---- artikel yang membahas dua topik ----
PM_ACEH = a(TI,'DPR Sahkan RUU Pemerintahan Aceh & Pidana Mati pada 17 Desember',TIR+'dpr-sahkan-ruu-pemerintahan-aceh-pidana-mati-pada-17-desember-ieQl')
PAPUA_NATARU = a(D,'Empati Kondisi Papua, Warga Sulsel Dilarang Nyalakan Petasan Saat Nataru',DB+'d-8803102/empati-kondisi-papua-warga-sulsel-dilarang-nyalakan-petasan-saat-nataru')
RP_OIL = a(A,'Rupiah melemah seiring kenaikan harga minyak global',ANT+'berita/5925206/rupiah-melemah-seiring-kenaikan-harga-minyak-global')
RP_BI_1 = a(TI,'Kurs Rupiah Hari Ini Dibuka Melemah Tipis & Hasil RGB BI Kemarin',TIR+'kurs-rupiah-hari-ini-17-desember-2026-usai-hasil-rgb-bi-dibuka-melemah-tipis-ieVD')
RP_BI_2 = a(KT,'Suku Bunga Sudah Naik, Rupiah Tetap Melemah Bahkan Menuju Rp 18.500 Ini Penyebabnya',KTI+'suku-bunga-sudah-naik-rupiah-tetap-melemah-bahkan-menuju-rp-18500-ini-penyebabnya')
PAPUA_AMRAN_1 = a(K,'Tanggapi Kunjungan Wapres Amran ke Papua, Anggota DPR: Dorong Penyelesaian Jangka Panjang',KOM+'15424601/tanggapi-kunjungan-wapres-amran-ke-papua-anggota-dpr-dorong-penyelesaian')

topic('banjir','Banjir dan longsor landa Jabodetabek: Kebon Pala, Jati Padang, Bekasi, dan Villa Nusa Indah terendam','id','sosial','umum',[],
 ['BPBD DKI','Polda Metro Jaya','Jabodetabek'],
 'Hujan deras dan luapan kali merendam puluhan RT di Jakarta, antara lain Kebon Pala hingga 1,5 meter dan Jati Padang, serta Villa Nusa Indah dan Kota Bekasi akibat luapan Cileungsi–Cikeas. Polisi mengevakuasi warga, sementara longsor memutus jalan alternatif di Cilangkap, Depok.',
 [a(L,'Update Banjir Jakarta: 43 RT Masih Terendam',LR+'8355886/update-banjir-jakarta-43-rt-masih-terendam'),
  a(L,'Banjir Jakarta Masih Merendam 52 RT, Ini Wilayah Terdampak',LR+'8355747/banjir-jakarta-masih-merendam-52-rt-ini-wilayah-terdampak'),
  a(A,'Polda Metro Jaya evakuasi warga terdampak banjir Kebon Pala',ANT+'berita/5925170/polda-metro-jaya-evakuasi-warga-terdampak-banjir-kebon-pala',True),
  a(A,'Sungai Cileungsi dan Cikeas meluap, Villa Nusa Indah terendam banjir',ANT+'foto/5924945/sungai-cileungsi-dan-cikeas-meluap-villa-nusa-indah-terendam-banjir'),
  a(A,'Longsor putus jalan alternatif dan rusak bangunan di Cilangkap Depok',ANT+'foto/5925707/longsor-putus-jalan-alternatif-dan-rusak-bangunan-di-cilangkap-depok'),
  a(C,'Penampakan Rumah Warga-Jalanan Jati Padang Terendam Banjir Luapan Kali',CNB+'news/20261217212606-7-795207/penampakan-rumah-warga-jalanan-jati-padang-terendam-banjir-luapan-kali'),
  a(C,'Banjir Lagi, Ini Sejarah Panjang Banjir Bekasi: Terparah Kapan?',CNB+'research/20261217105804-128-795019/banjir-lagi-ini-sejarah-panjang-banjir-bekasi-terparah-kapan'),
  a(K,'Banjir di Kota Bekasi Mulai Surut, Kampung Lebak Masih Terendam 50 Cm','https://megapolitan.kompas.com/read/2026/12/17/14292321/banjir-di-kota-bekasi-mulai-surut-kampung-lebak-masih-terendam-50-cm'),
  a(R,'Banjir 1,5 Meter Rendam Kebon Pala, Polisi Evakuasi Anak Sekolah hingga Lansia','https://news.republika.co.id/berita/tq6hyd451/banjir-15-meter-rendam-kebon-pala-polisi-evakuasi-anak-sekolah-hingga-lansia'),
  a(R,'Banjir Kiriman Rendam Villa Nusa Indah, Ketinggian Air Hampir 2 Meter','https://visual.republika.co.id/berita/tq6bcu375/banjir-kiriman-rendam-villa-nusa-indah-ketinggian-air-hampir-2-meter'),
  a(CN,'VIDEO: Banjir Rendam Jakarta dan Sekitarnya',CNI+'tv/20261217141436-407-1440036/video-banjir-rendam-jakarta-dan-sekitarnya'),
  a(CN,'Jabodetabek Diterjang Banjir dan Longsor',CNI+'nasional/20261217113159-20-1439950/jabodetabek-diterjang-banjir-dan-longsor'),
  a(KU,'Foto: Hujan Turun, Jati Padang Baru Kebanjiran Lagi','https://kumparan.com/syawal-darisman/foto-hujan-turun-jati-padang-baru-kebanjiran-lagi-28mT0OdLg4W')])

topic('nataru','Persiapan Nataru: angkutan KAI dimulai, Operasi Lilin, pembatasan truk, stok BBM dan uang tunai','id','sosial','umum',[],
 ['Nataru','Korlantas Polri','Pertamina','Bank Indonesia','Kemendagri'],
 'Masa angkutan Natal dan Tahun Baru dimulai: KAI memprioritaskan keselamatan, Korlantas menyiapkan Operasi Lilin 2026 dan meninjau Tol Bocimi, dan pemerintah membatasi angkutan barang. Pertamina dan bank menambah pasokan BBM serta uang tunai, BI menyesuaikan jadwal operasional, dan Mendagri melarang kepala daerah bepergian ke luar negeri selama libur.',
 [a(L,'Libur Nataru, Tito Larang Kepala Daerah Bepergian ke Luar Negeri',LR+'8355900/libur-nataru-tito-larang-kepala-daerah-bepergian-ke-luar-negeri'),
  a(A,'Awali Angkutan Nataru 2026/2027, KAI Prioritaskan Keselamatan dan Kesiapan Pelayanan Kereta Api',ANT+'berita/5925488/awali-angkutan-nataru-2026-2027-kai-prioritaskan-keselamatan-dan-kesiapan-pelayanan-kereta-api'),
  a(A,'Pertamina Patra Niaga Hadirkan Layanan Energi Terbaik untuk Masa Natal - Tahun Baru 2026/2027',ANT+'berita/5925479/pertamina-patra-niaga-hadirkan-layanan-energi-terbaik-untuk-masa-natal-tahun-baru-2026-2027'),
  a(A,'Pertamina prediksi konsumsi BBM Papua naik empat persen saat Nataru',ANT+'video/5925446/pertamina-prediksi-konsumsi-bbm-papua-naik-empat-persen-saat-nataru'),
  a(A,'Bank Mandiri siapkan uang tunai Rp26,8 triliun selama Natal-Tahun Baru',ANT+'berita/5925425/bank-mandiri-siapkan-uang-tunai-rp268-triliun-selama-natal-tahun-baru'),
  a(A,'DPR minta Korlantas tekan kecelakaan lalu lintas saat Nataru',ANT+'berita/5926307/dpr-minta-korlantas-tekan-kecelakaan-lalu-lintas-saat-nataru'),
  a(A,'Jelang Nataru, Korlantas Polri tinjau kesiapan jalur Tol Bocimi',ANT+'berita/5926421/jelang-nataru-korlantas-polri-tinjau-kesiapan-jalur-tol-bocimi'),
  a(A,'BI sesuaikan jadwal operasional saat libur Natal dan akhir tahun 2026',ANT+'berita/5926415/bi-sesuaikan-jadwal-operasional-saat-libur-natal-dan-akhir-tahun-2026'),
  a(A,'Pembatasan angkutan barang periode Nataru 2026/2027',ANT+'infografik/5925848/pembatasan-angkutan-barang-periode-nataru-2026-2027'),
  a(A,'Stasiun Tugu Yogyakarta bersolek sambut Natal dan libur Tahun Baru',ANT+'foto/5926313/stasiun-tugu-yogyakarta-bersolek-sambut-natal-dan-libur-tahun-baru'),
  PAPUA_NATARU,
  a(C,'Dari BBM-Listrik, SPBU-SKLU: RI Pasang Benteng Energi Hadapi Nataru',CNB+'research/20261217211905-131-795205/dari-bbm-listrik-spbu-sklu-ri-pasang-benteng-energi-hadapi-nataru'),
  a(C,'Simak! Ini Jadwal Operasional Bank Indonesia Jelang Natal-Akhir 2026',CNB+'news/20261217204420-4-795204/simak-ini-jadwal-operasional-bank-indonesia-jelang-natal-akhir-2026'),
  a(R,'Lewat Kecukupan Stok Pangan hingga Diskon Transportasi, Presiden Prabowo Pastikan Nataru Aman','https://news.republika.co.id/berita/tq6bb4430/lewat-kecukupan-stok-pangan-hingga-diskon-transportasi-presiden-prabowo-pastikan-nataru-aman'),
  a(R,'Korlantas Siapkan Pengamanan Nataru Lewat Operasi Lilin 2026','https://news.republika.co.id/berita/tq62hg522/korlantas-siapkan-pengamanan-nataru-lewat-operasi-lilin-2026'),
  a(T,'Mengapa Pemerintah Membatasi Angkutan Barang di Akhir Tahun','https://www.tempo.co/ekonomi/pembatasan-angkutan-barang-libur-akhir-tahun--2310552'),
  a(T,'Amankah Stok Bahan Pangan pada Akhir Tahun','https://www.tempo.co/ekonomi/stok-bahan-pangan-akhir-tahun-2026-2310565')])

topic('pidanamati','DPR sahkan UU Tata Cara Pelaksanaan Pidana Mati','id','hukum','politik',['politik'],
 ['DPR','UU Pidana Mati'],
 'Rapat paripurna DPR pada 17 Desember mengesahkan RUU Tata Cara Pelaksanaan Pidana Mati menjadi undang-undang, dengan syarat pelaksanaan eksekusi yang diperketat. Pengesahan dihadiri 290 anggota dewan.',
 [a(L,'RUU Pidana Mati Sah Jadi Undang-Undang',LR+'8355710/ruu-pidana-mati-sah-jadi-undang-undang'),
  a(L,'DPR Perketat Syarat Pelaksanaan Hukuman Mati, Ini Alasannya',LR+'8355699/dpr-perketat-syarat-pelaksanaan-hukuman-mati-ini-alasannya'),
  a(A,'DPR setujui RUU Pelaksanaan Pidana Mati disahkan jadi undang-undang',ANT+'berita/5925080/dpr-setujui-ruu-pelaksanaan-pidana-mati-disahkan-jadi-undang-undang'),
  a(A,'DPR setujui pengesahan RUU Pelaksanaan Pidana Mati jadi undang-undang',ANT+'video/5925371/dpr-setujui-pengesahan-ruu-pelaksanaan-pidana-mati-jadi-undang-undang'),
  a(A,'DPR sepakati RUU tata cara pelaksanaan pidana mati untuk disahkan jadi UU',ANT+'foto/5925407/dpr-sepakati-ruu-tata-cara-pelaksanaan-pidana-mati-untuk-disahkan-jadi-uu'),
  a(A,'Yang perlu diketahui dari RUU Tata Cara Pelaksanaan Pidana Mati',ANT+'berita/5925668/yang-perlu-diketahui-dari-ruu-tata-cara-pelaksanaan-pidana-mati'),
  a(KU,'290 Anggota DPR Hadir Pengesahan RUU Pidana Mati','https://kumparan.com/sifa-maulida-1646705982734795822/290-anggota-dpr-hadir-pengesahan-ruu-pidana-mati-28mTEnbDnMQ'),
  a(KD,'DPR Resmi Sahkan RUU Tata Cara Pelaksanaan Pidana Mati',KDA+'berita/nasional/6b23631b8be55/dpr-resmi-sahkan-ruu-tata-cara-pelaksanaan-pidana-mati'),
  PM_ACEH])

topic('aceh','DPR sahkan revisi UU Pemerintahan Aceh, dana otsus diperpanjang 20 tahun','id','politik','politik',['politik'],
 ['DPR','Aceh','dana otsus'],
 'DPR mengesahkan perubahan UU Pemerintahan Aceh yang memperpanjang dana otonomi khusus hingga 20 tahun dan menaikkan besarannya, termasuk kewenangan pengelolaan tambang. DPR memberi sejumlah catatan pelaksanaan setelah pengesahan.',
 [a(L,'Dana Otsus Aceh Naik Dua Kali Lipat, Ini Besarannya',LR+'8355901/dana-otsus-aceh-naik-dua-kali-lipat-ini-besarannya'),
  a(L,'Catatan DPR Usai Sahkan UU Pemerintahan Aceh',LR+'8355735/catatan-dpr-usai-sahkan-uu-pemerintahan-aceh'),
  a(L,'Revisi UU Aceh Disahkan, Dana Otsus Lanjut Hingga 20 Tahun',LR+'8355727/revisi-uu-aceh-disahkan-dana-otsus-lanjut-hingga-20-tahun'),
  a(KD,'DPR Sahkan Perubahan UU Pemerintahan Aceh, Perpanjang Dana Otsus',KDA+'berita/nasional/6b237be6c25eb/dpr-sahkan-perubahan-uu-pemerintahan-aceh-perpanjang-dana-otsus'),
  a(KD,'Poin Revisi UU Aceh: Dana Otsus Diperpanjang hingga Wewenang Pengelolaan Tambang',KDA+'berita/nasional/6b23c94440051/poin-revisi-uu-aceh-dana-otsus-diperpanjang-hingga-wewenang-pengelolaan-tambang'),
  PM_ACEH])

topic('amranchina','Wapres Amran terima Ketua NPC China Zhao Leji, bahas kerja sama pangan hingga kendaraan listrik','id','geopolitik','politik',['politik','ekonomi'],
 ['Amran Sulaiman','China','Zhao Leji'],
 'Wakil Presiden Amran Sulaiman menerima Ketua Komite Tetap Kongres Rakyat Nasional China Zhao Leji di Istana Wapres. Keduanya membahas penguatan investasi serta peluang kerja sama di sektor pangan hingga kendaraan listrik sesuai arahan Presiden Prabowo.',
 [a(L,'Temui Ketua Kongres China, Amran Ungkap Arahan Prabowo',LR+'8355859/temui-ketua-kongres-china-amran-ungkap-arahan-prabowo'),
  a(A,'Wapres Andi Amran Sulaiman terima kunjungan Ketua NPC China di Istana Wakil Presiden',ANT+'foto/5925686/wapres-andi-amran-sulaiman-terima-kunjungan-ketua-npc-china-di-istana-wakil-presiden'),
  a(R,'Wapres Amran Sulaiman Terima Kunjungan Ketua NPC China Zhao Leji','https://news.republika.co.id/berita/tq6go7393/wapres-amran-sulaiman-terima-kunjungan-ketua-npc-china-zhao-leji'),
  a(R,'Wapres Amran Dorong Penguatan Kerja Sama Investasi Indonesia-China','https://news.republika.co.id/berita/tq6iat487/wapres-amran-dorong-penguatan-kerja-sama-investasi-indonesiachina'),
  a(R,'Amran Ungkap Peluang Kerja Sama China di Sektor Pangan hingga Kendaraan Listrik','https://news.republika.co.id/berita/tq6isa487/amran-ungkap-peluang-kerja-sama-china-di-sektor-pangan-hingga-kendaraan-listrik'),
  a(B,'Amran Terima Pejabat Nomor 3 Cina di Istana Wapres, Diskusi Kerja Sama RI-Tiongkok',BIS+'15/2030425/amran-terima-pejabat-nomor-3-cina-di-istana-wapres-diskusi-kerja-sama-ri-tiongkok'),
  a(B,'Wapres Amran Sulaiman Terima Ketua NPC China Zhao Leji, Perkuat Kerja Sama Strategis Indonesia-China','https://foto.bisnis.com/view/20261217/2030447/wapres-amran-sulaiman-terima-ketua-npc-china-zhao-leji-perkuat-kerja-sama-strategis-indonesia-china'),
  a(KU,'Foto: Perkuat Hubungan Bilateral, Amran Menerima Ketua Komite NPC China Zhao Leji di Istana Wapres','https://kumparan.com/syawal-darisman/foto-perkuat-hubungan-bilateral-amran-menerima-ketua-komite-npc-china-zhao-leji-di-istana-wapres-28mXlKaKi8U')])

topic('papua','Pemulihan Papua pascakerusuhan: KSAD ke Jayapura, bantuan alsintan ke Wamena, DPR minta evaluasi total','id','sosial','politik',['politik'],
 ['Papua','TNI','Amran Sulaiman','DPR'],
 'Pemulihan Papua setelah kerusuhan berlanjut: KSAD meninjau Jayapura, Kementan mengirim 200 traktor dan pompa air ke Wamena, dan Kementerian PKP menyiapkan rehabilitasi rumah warga. DPR mendesak evaluasi total penanganan Papua, sementara pengamat mempertanyakan apakah program yang dipimpin Wapres Amran menyentuh akar konflik.',
 [a(D,'KSAD Kunjungi Jayapura, Pastikan Bantuan Warga Terdampak Kerusuhan',DB+'d-8802972/ksad-kunjungi-jayapura-pastikan-bantuan-warga-terdampak-kerusuhan'),
  a(D,'Viral Prajurit Protes Penempatan di Papua, TNI AD Buka Suara',DB+'d-8802970/viral-prajurit-protes-penempatan-di-papua-tni-ad-buka-suara'),
  PAPUA_NATARU,
  a(A,'PKP siapkan rehabilitasi bangunan rumah warga pascakerusuhan di Papua',ANT+'berita/5926379/pkp-siapkan-rehabilitasi-bangunan-rumah-warga-pascakerusuhan-di-papua'),
  a(R,'Kementan Kirim 200 Traktor dan 200 Pompa Air ke Wamena','https://ekonomi.republika.co.id/berita/tq6f5i416/kementan-kirim-200-traktor-dan-200-pompa-air-ke-wamena',True),
  a(R,'DPR Desak Evaluasi Total Penanganan Papua, Tegaskan Indonesia Rumah Bersama','https://news.republika.co.id/berita/tq6gb5451/dpr-desak-evaluasi-total-penanganan-papua-tegaskan-indonesia-rumah-bersama'),
  PAPUA_AMRAN_1,
  a(T,'Akar Konflik Papua yang Tak Tersentuh Program Amran Sulaiman','https://www.tempo.co/politik/akar-konflik-papua-program-amran-sulaiman-2310548'),
  a(T,'Efektifkah Program Perkebunan Amran Meredam Konflik Papua','https://www.tempo.co/politik/program-perkebunan-amran-sulaiman-konflik-papua-2310532')])

topic('iran','Perang Iran: serangan ke kapal tanker di Hormuz dorong Brent naik 4% ke US$89,66','world','geopolitik','energi',['energi','ekonomi'],
 ['Iran','Selat Hormuz','harga minyak'],
 'Iran dilaporkan menyerang sedikitnya delapan kapal tanker dalam 24 jam di sekitar Selat Hormuz, memicu kekhawatiran gangguan pasokan sehingga Brent ditutup naik 4% ke US$89,66 per barel. Houthi juga menyerang pembangkit listrik di Arab Saudi, AS mengeluarkan peringatan perjalanan untuk negara Teluk, dan kenaikan minyak ikut menekan rupiah.',
 [a(AJ,'Iran war live: Houthi strike on power plant in southern Saudi Arabia sparks limited outage','https://www.aljazeera.com/news/liveblog/2026/12/17/iran-war-live-houthi-attack-on-saudi-power-plant-causes-limited-outage'),
  a(AJ,'Dozens of Kataib Hezbollah fighters leave Iraq stronghold',AJN+'2026/12/17/dozens-of-kataib-hezbollah-fighters-leave-iraq-stronghold'),
  a(A,'AS keluarkan peringatan perjalanan untuk Bahrain, Kuwait, dan Saudi',ANT+'berita/5924996/as-keluarkan-peringatan-perjalanan-untuk-bahrain-kuwait-dan-saudi'),
  RP_OIL,
  a(KT,'Serangan di Selat Hormuz Dorong Harga Minyak Brent Kembali ke US$ 86 per Barel',KTN+'serangan-di-selat-hormuz-dorong-harga-minyak-brent-kembali-ke-us-86-per-barel'),
  a(KT,'Harga Minyak Ditutup Naik 4%, Serangan ke Kapal Tanker di TimTeng Picu Kekhawatiran',KTN+'harga-minyak-ditutup-naik-4-serangan-ke-kapal-tanker-di-timteng-picu-kekhawatiran'),
  a(TI,'Harga Minyak Dunia Lanjut Naik Imbas Serangan Tanker di Hormuz',TIR+'harga-minyak-dunia-lanjut-naik-imbas-serangan-tanker-di-hormuz-ieVM'),
  a(D,'Bos Intelijen Kanada Sebut Penembakan di Konsulat AS Punya Ciri Operasi Iran','https://news.detik.com/internasional/d-8801576/bos-intelijen-kanada-sebut-penembakan-di-konsulat-as-punya-ciri-operasi-iran',True)])

topic('rupiah','Rupiah melemah 0,24% ke Rp18.448 per dolar AS meski BI-Rate naik','id','ekonomi','ekonomi',['ekonomi'],
 ['rupiah','Bank Indonesia'],
 'Sehari setelah BI menaikkan suku bunga, rupiah spot ditutup melemah 0,24% ke Rp18.448 per dolar AS pada 17 Desember, tertekan dolar AS yang kuat dan kenaikan harga minyak. Analis memperkirakan tekanan berlanjut pada perdagangan Jumat.',
 [a(KT,'Rupiah Ditutup Melemah 0,24% ke Rp 18.448 per dolar AS, Kamis (17/12)',KTI+'rupiah-ditutup-melemah-024-ke-rp-18448-per-dolar-as-kamis-1712'),
  a(KT,'Tertekan Sentimen Eksternal, Cek Proyeksi Rupiah pada Perdagangan Jumat (18/12)',KTI+'tertekan-sentimen-eksternal-cek-proyeksi-rupiah-pada-perdagangan-jumat-1812'),
  RP_BI_2, RP_BI_1, RP_OIL,
  a(C,'Nilai Tukar Rupiah Ditutup Parkir di Rp18.420/US$',CM+'20261217150701-17-795125/nilai-tukar-rupiah-ditutup-parkir-di-rp18420-us-'),
  a(C,'Rupiah Dibuka ke Posisi Rp18.410/US$ Pagi Ini',CM+'20261217084805-17-794959/rupiah-dibuka-ke-posisi-rp18410-us--pagi-ini'),
  a(B,'Nilai Tukar Rupiah Terhadap Dolar AS Hari Ini Kamis 17 Desember 2026','https://market.bisnis.com/read/20261217/93/2030227/nilai-tukar-rupiah-terhadap-dolar-as-hari-ini-kamis-17-desember-2026')])

topic('ihsg','IHSG turun lima hari beruntun ke 5.061, asing lanjutkan jual bersih','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI'],
 'IHSG sempat dibuka menguat tetapi ditutup melemah 0,29% ke 5.061,28 pada 17 Desember, penurunan lima hari berturut-turut, dengan saham bank besar seperti BBCA, BBRI, dan BMRI melemah serta investor asing mencatat jual bersih.',
 [a(C,'IHSG Ditutup Melemah 0,29% ke Level 5.061,28',CM+'20261217153904-17-795146/ihsg-ditutup-melemah-029-ke-level-506128'),
  a(C,'Saham Teknologi AS Bangkit, Bursa Asia Kompak Menghijau',CM+'20261217073039-17-794934/saham-teknologi-as-bangkit-bursa-asia-kompak-menghijau'),
  a(B,'IHSG Ditutup Melemah ke 5.061, Saham BBCA, BBRI & BMRI Kompak Lesu','https://market.bisnis.com/read/20261217/7/2030469/ihsg-ditutup-melemah-ke-5061-saham-bbca-bbri-bmri-kompak-lesu'),
  a(B,'IHSG Dibuka Menguat 0,34%, Saham GOTO, AMMN & ISAT Melaju','https://market.bisnis.com/read/20261217/7/2030322/ihsg-dibuka-menguat-034-saham-goto-ammn-isat-melaju'),
  a(B,'Rekomendasi Saham dan Pergerakan IHSG Hari Ini Kamis 17 Desember 2026','https://market.bisnis.com/read/20261217/7/2030261/rekomendasi-saham-dan-pergerakan-ihsg-hari-ini-kamis-17-desember-2026'),
  a(KT,'IHSG Terkoreksi 0,29% ke 5.061, Top Losers LQ45: BBNI, INKP, GGRM, Kamis (17/12)',KTI+'ihsg-terkoreksi-029-ke-5061-top-losers-lq45-bbni-inkp-ggrm-kamis-1712'),
  a(KT,'IHSG Turun 5 Hari Beruntun Disertai Net Sell Asing, Cek Saham yang Banyak Dilego',KTI+'ihsg-turun-5-hari-beruntun-disertai-net-sell-asing-cek-saham-yang-banyak-dilego'),
  a(A,'IHSG ditutup melemah imbas tren kenaikan tingkat suku bunga global',ANT+'berita/5925800/ihsg-ditutup-melemah-imbas-tren-kenaikan-tingkat-suku-bunga-global'),
  a(TI,'IHSG Dibuka Menguat ke 5.088 pada Kamis 17 Desember 2026',TIR+'ihsg-dibuka-menguat-ke-5088-pada-kamis-17-desember-2026-ieVE')])

topic('emas','Harga emas Antam anjlok Rp25.000 ke Rp2,458 juta per gram','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','emas'],
 'Harga emas batangan Antam pada 17 Desember turun Rp25.000 menjadi Rp2.458.000 per gram, melanjutkan penurunan hari sebelumnya.',
 [a(K,'Harga Emas Antam Hari Ini 17 Desember 2026 Anjlok Lagi, Turun Rp 25.000','https://money.kompas.com/read/2026/12/17/102936826/harga-emas-antam-hari-ini-17-desember-2026-anjlok-lagi-turun-rp-25000'),
  a(TI,'Harga Emas Antam Kamis 17 Desember 2026 Anjlok ke Rp2.458.000',TIR+'harga-emas-antam-kamis-17-desember-2026-anjlok-ke-rp2458000-ieVB'),
  a(KD,'Harga Emas Hari Ini 17 Desember 2026: Antam Turun Jadi Rp 2.458.000',KDA+'finansial/keuangan/6b236b3f0dbd2/harga-emas-hari-ini-17-desember-2026-antam-turun-jadi-rp-2458000'),
  a(CN,'Harga Emas Antam Amblas Rp25 Ribu ke Rp2,458 Juta Hari Ini',CNI+'ekonomi/20261217083923-92-1439860/harga-emas-antam-amblas-rp25-ribu-ke-rp2458-juta-hari-ini'),
  a(D,'Harga Emas Palembang Anjlok Hari Ini, Cek Rincian Terbaru 17 Desember 2026','https://www.detik.com/sumbagsel/berita/d-8801773/harga-emas-palembang-anjlok-hari-ini-cek-rincian-terbaru-17-desember-2026')])

topic('djka','KPK kembali tahan Harno Trimadi dalam kasus korupsi proyek jalur kereta DJKA','id','hukum','umum',[],
 ['KPK','DJKA'],
 'KPK kembali menahan Harno Trimadi sebagai tersangka kasus korupsi proyek jalur kereta api Direktorat Jenderal Perkeretaapian wilayah Jawa Timur.',
 [a(K,'KPK Tahan Lagi 1 Tersangka Kasus Korupsi Proyek Kereta Api DJKA Surabaya',KOM+'20382421/kpk-tahan-lagi-1-tersangka-kasus-korupsi-proyek-kereta-api-djka-surabaya'),
  a(TI,'KPK Kembali Tahan Harno Trimadi sebagai Tersangka Kasus DJKA',TIR+'kpk-kembali-tahan-harno-trimadi-sebagai-tersangka-kasus-djka-ieXA'),
  a(CN,'KPK Tahan Tersangka Korupsi Jalur Kereta Jawa Timur',CNI+'nasional/20261217210352-12-1440237/kpk-tahan-tersangka-korupsi-jalur-kereta-jawa-timur'),
  a(A,'KPK kembali menahan Harno Trimadi terkait kasus korupsi kereta api',ANT+'video/5926535/kpk-kembali-menahan-harno-trimadi-terkait-kasus-korupsi-kereta-api')])

topic('adly','Adly Fairuz diduga terima Rp800 juta dari bandar narkoba untuk hapus status DPO','id','hukum','umum',[],
 ['Adly Fairuz','Polri'],
 'Polisi mengungkap aktor Adly Fairuz menerima Rp800 juta dari bandar narkoba sebagai imbalan melobi penghapusan status DPO, menambah daftar artis yang berurusan dengan polisi sepanjang 2026.',
 [a(L,'Adly Fairuz Terima Rp 800 Juta untuk Hapus DPO',LR+'8355779/adly-fairuz-terima-rp-800-juta-untuk-hapus-dpo'),
  a(K,'Adly Fairuz Terima Rp 800 Juta dari Bad Boy, Imbalan Lobi Hapus DPO Narkoba',KOM+'11391301/adly-fairuz-terima-rp-800-juta-dari-bad-boy-imbalan-lobi-hapus-dpo-narkoba'),
  a(B,'Adly Fairuz Kantongi Rp800 Juta dari Bandar Narkoba Fatur Badboy',BIS+'16/2030335/adly-fairuz-kantongi-rp800-juta-dari-bandar-narkoba-fatur-badboy'),
  a(CN,'Daftar Artis Ditangkap Polisi Sepanjang 2026, Terbaru Adly Fairuz',CNI+'hiburan/20261217113357-234-1439952/daftar-artis-ditangkap-polisi-sepanjang-2026-terbaru-adly-fairuz')])

topic('persib','Persib ditahan imbang JDT 0-0 di ASEAN Club Championship, laga sempat terhenti karena lampu padam','id','olahraga','umum',[],
 ['Persib','JDT'],
 'Laga Persib Bandung kontra Johor Darul Takzim di Stadion GBLA berakhir 0-0 setelah kick-off ditunda karena cuaca buruk dan pertandingan sempat dihentikan karena lampu stadion mati.',
 [a(K,'Cuaca Buruk di Stadion GBLA, Kick Off Persib Vs JDT Ditunda 30 Menit','https://bola.kompas.com/read/2026/12/17/18574678/cuaca-buruk-di-stadion-gbla-kick-off-persib-vs-jdt-ditunda-30-menit'),
  a(K,'Live Persib Vs JDT: Lampu Stadion Mati, Laga Dihentikan Sementara Menit ke-23','https://bola.kompas.com/read/2026/12/17/20032688/live-persib-vs-jdt-lampu-stadion-mati-laga-dihentikan-sementara-menit-ke-23'),
  a(B,'Prediksi Persib vs JDT: Head to Head dan Susunan Pemain, Perebutkan Puncak Grup B','https://bola.bisnis.com/read/20261217/398/2030528/prediksi-persib-vs-jdt-head-to-head-dan-susunan-pemain-perebutkan-puncak-grup-b'),
  a(A,'Persib ditahan imbang JDT tanpa gol di Shopee Cup',ANT+'berita/5926394/persib-ditahan-imbang-jdt-tanpa-gol-di-shopee-cup'),
  a(D,'Persib Vs JDT: Tolic Tak Pandang Kompetisi',DPOP+'liga-indonesia/d-8801282/persib-vs-jdt-tolic-tak-pandang-kompetisi',True),
  a(D,'Jadwal Siaran Langsung Persib Bandung Vs JDT, Kick Off Malam Ini','https://www.detik.com/jabar/sepakbola/d-8801768/jadwal-siaran-langsung-persib-bandung-vs-jdt-kick-off-malam-ini'),
  a(D,'Persib Vs JDT Main Jam Berapa? Cek Jadwal Pertandingan Malam Ini','https://www.detik.com/jabar/sepakbola/d-8801690/persib-vs-jdt-main-jam-berapa-cek-jadwal-pertandingan-malam-ini')])

topic('superleague','Super League: Persija kembali ke puncak, Dewa United menyusul usai kalahkan Isenmulang','id','olahraga','umum',[],
 ['Persija','Dewa United'],
 'Gol telat Victor Dethan membawa Persija menang 1-0 atas Madura United dan kembali memimpin klasemen, sebelum Dewa United merebut puncak setelah mengalahkan Isenmulang Kalteng FC 2-1.',
 [a(B,'Persija Kembali ke Puncak! Gol Telat Victor Dethan Bungkam Madura United 1-0','https://bola.bisnis.com/read/20261217/398/2030298/persija-kembali-ke-puncak-gol-telat-victor-dethan-bungkam-madura-united-1-0'),
  a(D,'Klasemen-Jadwal Super League: Persija di Puncak, Dewa Beri Ancaman','https://www.detik.com/jabar/sepakbola/d-8801893/klasemen-jadwal-super-league-persija-di-puncak-dewa-beri-ancaman'),
  a(A,'Dewa United kembali ke puncak klasemen seusai bekuk Isenmulang FC 2-1',ANT+'berita/5926424/dewa-united-kembali-ke-puncak-klasemen-seusai-bekuk-isenmulang-fc-2-1'),
  a(A,'Dewa United taklukkan Isenmulang Kalteng FC dengan skor 2-1',ANT+'foto/5926457/dewa-united-taklukkan-isenmulang-kalteng-fc-dengan-skor-2-1')])

topic('palestina','Palestina: 163 negara dukung resolusi PBB, Gaza diserang dan pemukim coba bakar masjid di Tepi Barat','world','geopolitik','umum',[],
 ['Palestina','Israel','PBB'],
 'Majelis Umum PBB mengadopsi resolusi hak rakyat Palestina untuk merdeka dengan dukungan 163 negara, sementara rumah warga Gaza kembali terkena serangan Israel dan pengungsian diterjang badai. Di Tepi Barat, pemukim Israel mencoba membakar masjid dan Uni Eropa menyoroti kekerasan pemukim.',
 [a(A,'163 negara dukung resolusi hak Palestina merdeka di Majelis Umum PBB',ANT+'berita/5925074/163-negara-dukung-resolusi-hak-palestina-merdeka-di-majelis-umum-pbb'),
  a(C,'Potret Pilu Gaza: Rumah Dirudal Israel-Pengungsian Dihantam Badai',CNB+'news/20261217230052-7-795218/potret-pilu-gaza-rumah-dirudal-israel-pengungsian-dihantam-badai'),
  a(AJ,'Israeli settlers attempt to burn down mosque in occupied West Bank',AJN+'2026/12/17/israeli-settlers-attempt-to-burn-down-mosque-in-occupied-west-bank'),
  a(R,'Sikap Uni Eropa Terhadap Kekerasan Pemukim dan Masa Depan Palestina','https://khazanah.republika.co.id/berita/tq61al430/sikap-uni-eropa-terhadap-kekerasan-pemukim-dan-masa-depan-palestina')])

topic('birate','Dampak kenaikan BI-Rate ke 6,25%: bunga pembiayaan berpotensi naik pada 2027','id','ekonomi','ekonomi',['ekonomi'],
 ['Bank Indonesia','BI-Rate'],
 'Sehari setelah RDG, pemberitaan beralih ke dampak kenaikan BI-Rate: perusahaan pembiayaan melihat peluang kenaikan bunga kredit pada 2027, BI menjelaskan tekanan global sebagai alasan, dan pasar menyoroti rupiah yang tetap melemah.',
 [a(KT,'BI Rate Jadi 6,25%, MUF Sebut Ada Peluang Kenaikan Suku Bunga Pembiayaan pada 2027','https://keuangan.kontan.co.id/news/bi-rate-jadi-625-muf-sebut-ada-peluang-kenaikan-suku-bunga-pembiayaan-pada-2027'),
  a(D,'Global Masih Gonjang-ganjing Bikin BI Kerek Suku Bunga Lagi',DF+'moneter/d-8801478/global-masih-gonjang-ganjing-bikin-bi-kerek-suku-bunga-lagi'),
  RP_BI_1, RP_BI_2])

topic('pajak','Penerimaan pajak tembus Rp2.148 triliun atau 91% target','id','ekonomi','ekonomi',['ekonomi'],
 ['DJP','Kemenkeu'],
 'Realisasi penerimaan pajak hingga pertengahan Desember mencapai Rp2.148,48 triliun atau sekitar 91% target, terbesar dalam 11 tahun terakhir menurut DJP, dengan sektor ekonomi digital menyumbang Rp16,2 triliun.',
 [a(A,'Penerimaan pajak tembus 91 persen, DJP optimistis capai target',ANT+'berita/5925452/penerimaan-pajak-tembus-91-persen-djp-optimistis-capai-target',True),
  a(A,'Penerimaan pajak RI tembus Rp2.000 T, terbesar sejak 11 tahun terakhir',ANT+'video/5926160/penerimaan-pajak-ri-tembus-rp2000-t-terbesar-sejak-11-tahun-terakhir'),
  a(R,'Realisasi Pajak Capai Rp 2.148,48 Triliun, Sektor Ekonomi Digital Sumbang Rp 16,2 Triliun','https://ekonomi.republika.co.id/berita/tq6k4o370/realisasi-pajak-capai-rp-214848-triliun-sektor-ekonomi-digital-sumbang-rp-162-triliun')])

topic('fore','Fore Coffee klarifikasi isu larangan barista berhijab yang viral','id','sosial','umum',[],
 ['Fore Coffee'],
 'Fore Coffee menanggapi isu viral larangan bagi barista perempuan berhijab dan mengakui ada potensi beda tafsir atas aturan pakaian kerjanya.',
 [a(R,'Viral Larang Barista Perempuan Berhijab, Ini Tanggapan Fore Coffee','https://news.republika.co.id/berita/tq6h2z377/viral-larang-barista-perempuan-berhijab-ini-tanggapan-fore-coffee',True),
  a(R,'Fore Coffee Akui Potensi Beda Tafsir Aturan Pakaian Terkait Isu Larangan Hijab','https://news.republika.co.id/berita/tq6jw9393/fore-coffee-akui-potensi-beda-tafsir-aturan-pakaian-terkait-isu-larangan-hijab'),
  a(TI,'Klarifikasi Fore Coffee Terkait Isu Larangan Barista Berjilbab',TIR+'klarifikasi-fore-coffee-terkait-isu-larangan-barista-berjilbab-ieVy')])

topic('dprddki','DPRD dan Pemprov DKI sahkan delapan Raperda dalam satu paripurna','id','politik','politik',['politik'],
 ['DPRD DKI','Pemprov DKI'],
 'DPRD DKI Jakarta bersama Pemprov menyepakati delapan Raperda menjadi Perda dalam satu rapat paripurna, termasuk Raperda Sistem Penyediaan Air Minum untuk menekan pengambilan air tanah.',
 [a(A,'DPRD DKI Jakarta setujui delapan Raperda menjadi Perda',ANT+'berita/5925719/dprd-dki-jakarta-setujui-delapan-raperda-menjadi-perda',True),
  a(A,'Raperda SPAM tekan pengambilan air tanah di Jakarta',ANT+'berita/5926031/raperda-spam-tekan-pengambilan-air-tanah-di-jakarta',True),
  a(D,'Pecahkan Rekor Paripurna, Pemprov dan DPRD DKI Jakarta Sepakati 8 Ranperda',DB+'d-8803064/pecahkan-rekor-paripurna-pemprov-dan-dprd-dki-jakarta-sepakati-8-ranperda')])

topic('bhayangkara','Jakarta Bhayangkara gagal ke semifinal Kejuaraan Dunia Klub Voli usai kalah 0-3','world','olahraga','umum',[],
 ['Jakarta Bhayangkara'],
 'Tim voli Jakarta Bhayangkara Presisi gagal melaju ke semifinal Kejuaraan Dunia Antarklub setelah kalah 0-3, termasuk dari Perugia.',
 [a(A,'Takluk 0-3, langkah Bhayangkara menuju semifinal semakin berat',ANT+'berita/5924846/takluk-0-3-langkah-bhayangkara-menuju-semifinal-semakin-berat',True),
  a(A,'Jakarta Bhayangkara gagal ke semifinal setelah kalah 0-3 dari Perugia',ANT+'berita/5926565/jakarta-bhayangkara-gagal-ke-semifinal-setelah-kalah-0-3-dari-perugia'),
  a(CN,'Syarat Bhayangkara Lolos ke Semifinal Kejuaraan Dunia Klub Voli',CNI+'olahraga/20261217090540-178-1439876/syarat-bhayangkara-lolos-ke-semifinal-kejuaraan-dunia-klub-voli')])

topic('atletico','Atletico Madrid hajar Arosa 5-0 di Copa del Rey','world','olahraga','umum',[],
 ['Atletico Madrid'],
 'Atletico Madrid menang 5-0 atas Arosa di Copa del Rey dengan empat gol dari Arnau Ortiz.',
 [a(A,'Empat gol Arnau Ortiz bawa Atletico Madrid hajar Arosa 5-0',ANT+'berita/5924930/empat-gol-arnau-ortiz-bawa-atletico-madrid-hajar-arosa-5-0',True),
  a(D,'Arosa Vs Atletico Madrid: Los Colchoneros Pesta Gol 5-0',DPOP+'liga-spanyol/d-8801581/arosa-vs-atletico-madrid-los-colchoneros-pesta-gol-5-0',True)])

topic('ronaldo','Ronaldo cetak dua gol, Al Nassr menang 4-2 atas Al Fayha','world','olahraga','umum',[],
 ['Cristiano Ronaldo','Al Nassr'],
 'Cristiano Ronaldo mencetak dua gol saat Al Nassr mengalahkan Al Fayha 4-2 dan kini butuh sembilan gol lagi untuk mencapai 1.000 gol.',
 [a(D,'Al Fayha Vs Al Nassr: Brace Ronaldo Menangkan Timnya 4-2',DPOP+'bola-dunia/d-8801563/al-fayha-vs-al-nassr-brace-ronaldo-menangkan-timnya-4-2',True),
  a(R,'Ronaldo Cetak Brace, Hanya Butuh Sembilan Gol Menuju 1.000','https://news.republika.co.id/berita/tq6ipq348/ronaldo-cetak-brace-hanya-butuh-sembilan-gol-menuju-1000')])

topic('pausisrael','Paus Leo telepon Presiden Israel soal Gaza, Tepi Barat, dan serangan gereja','world','geopolitik','umum',[],
 ['Paus Leo XIV','Israel'],
 'Paus Leo menelepon Presiden Israel untuk menyampaikan kekhawatiran atas kondisi Gaza dan Tepi Barat; Presiden Israel mengecam warganya sendiri atas serangan terhadap gereja.',
 [a(D,'Paus Leo Telepon Presiden Israel, Khawatir Kondisi Gaza dan Tepi Barat','https://news.detik.com/internasional/d-8801582/paus-leo-telepon-presiden-israel-khawatir-kondisi-gaza-dan-tepi-barat',True),
  a(CN,'Telepon Paus, Presiden Israel Kecam Warga Sendiri soal Serangan Gereja',CNI+'internasional/20261217104506-120-1439928/telepon-paus-presiden-israel-kecam-warga-sendiri-soal-serangan-gereja')])

topic('duterte','Wapres Filipina Sara Duterte resmi dimakzulkan dan dilarang berpolitik seumur hidup','world','politik','politik',['politik'],
 ['Sara Duterte','Filipina'],
 'Wakil Presiden Filipina Sara Duterte resmi dimakzulkan dan dijatuhi larangan memegang jabatan politik seumur hidup.',
 [a(KT,'Wapres Filipina Sara Duterte Dimakzulkan dan Dilarang Berpolitik Seumur Hidup',KTN+'wapres-filipina-sara-duterte-dimakzulkan-dan-dilarang-berpolitik-seumur-hidup'),
  a(CN,'Wapres Filipina Sara Duterte Resmi Dimakzulkan',CNI+'internasional/20261217175728-106-1440149/wapres-filipina-sara-duterte-resmi-dimakzulkan')])

topic('kimjongun','Kim Jong Un perintahkan Korea Utara tingkatkan produksi senjata','world','geopolitik','umum',[],
 ['Kim Jong Un','Korea Utara'],
 'Pemimpin Korea Utara Kim Jong Un meninjau pabrik amunisi dan memerintahkan peningkatan produksi senjata.',
 [a(KU,'Kim Jong-un Perintahkan Korea Utara Tingkatkan Produksi Senjata','https://kumparan.com/aulia-brillianti/kim-jong-un-perintahkan-korea-utara-tingkatkan-produksi-senjata-28mY3NeHwp1'),
  a(C,'Momen Kim Jong Un Pamer Pabrik Amunisi, Langsung Beri Arahan Ini',CNB+'news/20261217113006-7-795033/momen-kim-jong-un-pamer-pabrik-amunisi-langsung-beri-arahan-ini')])

topic('g20','Momen akrab Prabowo dengan Trump dan Xi Jinping di KTT G20 Miami','id','geopolitik','politik',['politik'],
 ['Prabowo Subianto','G20','Donald Trump'],
 'Media menyorot momen hangat Presiden Prabowo dengan Presiden AS Donald Trump, yang menyampaikan "We love you", serta dengan Xi Jinping di sela KTT G20 Miami.',
 [a(R,"Momen Akrab di KTT G20 Miami, Trump Sampaikan 'We Love You' ke Presiden Prabowo",'https://news.republika.co.id/berita/tq6aqu430/momen-akrab-di-ktt-g20-miami-trump-sampaikan-we-love-you-ke-presiden-prabowo'),
  a(B,'Momen Hangat Prabowo dengan Trump hingga Xi Jinping di KTT G20 Miami',BIS+'19/2030359/momen-hangat-prabowo-dengan-trump-hingga-xi-jinping-di-ktt-g20-miami')])

topic('wapres','Hari-hari pertama Wapres Amran: rapat pukul 05.00, Golkar tepis rombak total kabinet','id','politik','politik',['politik'],
 ['Amran Sulaiman','Golkar'],
 'Wapres Amran Sulaiman meminta maaf kepada pegawai setelah menggelar rapat pukul 05.00 pada hari pertama kerja, sementara Golkar menilai hadirnya wapres baru tidak menjadi alasan untuk merombak total kabinet.',
 [a(D,'Golkar Nilai Posisi Wapres Baru Tak Jadi Alasan Rombak Total Kabinet',DB+'d-8803055/golkar-nilai-posisi-wapres-baru-tak-jadi-alasan-rombak-total-kabinet'),
  a(R,'Gelar Rapat Jam 5 Pagi di Hari Pertama Kerja, Wapres Amran Minta Maaf ke Pegawai','https://republika.co.id/page/shorts/yt-tq6271816815936/gelar-rapat-jam-5-pagi-di-hari-pertama-kerja-wapres-amran-minta-maaf-ke-pegawai')])

topic('gibran','Hoaks yang menyasar Gibran beredar, termasuk video minta dukungan Pemilu 2029','id','politik','politik',['politik'],
 ['Gibran Rakabuming Raka'],
 'Sejumlah hoaks tentang Gibran Rakabuming Raka beredar, di antaranya video yang seolah meminta dukungan untuk Pemilu 2029; media cek fakta menyatakannya tidak benar.',
 [a(A,'Hoaks! Video Gibran minta dukungan untuk Pemilu 2029',ANT+'berita/5925077/hoaks-video-gibran-minta-dukungan-untuk-pemilu-2029',True),
  a(L,'Kumpulan Hoaks Sasar Gibran Rakabuming Raka, Simak Daftarnya','https://www.liputan6.com/cek-fakta/read/8355734/kumpulan-hoaks-sasar-gibran-rakabuming-raka-simak-daftarnya')])

topic('asabri','Sidang vonis 10 korporasi terdakwa kasus korupsi Asabri ditunda','id','hukum','umum',[],
 ['Asabri'],
 'Pembacaan putusan terhadap 10 korporasi terdakwa kasus korupsi Asabri senilai Rp7,87 triliun ditunda.',
 [a(L,'Sidang Vonis 10 Korporasi Terdakwa Kasus Asabri Ditunda',LR+'8355847/sidang-vonis-10-korporasi-terdakwa-kasus-asabri-ditunda'),
  a(TI,'Sidang Putusan Kasus Korupsi Asabri Rp7,87 Triliun Ditunda',TIR+'sidang-putusan-kasus-korupsi-asabri-rp787-triliun-ditunda-ieVZ')])

topic('silva','Berkas empat tersangka pembunuhan Silva dilimpahkan ke PN Surabaya','id','hukum','umum',[],
 ['Kasus Silva'],
 'Berkas empat tersangka kasus pembunuhan Silva dilimpahkan ke Pengadilan Negeri Surabaya, sementara Komisi Yudisial menjelaskan soal sidang terbuka atau tertutup.',
 [a(CN,'Berkas 4 Tersangka Kasus Pembunuhan Silva Dilimpahkan ke PN Surabaya',CNI+'nasional/20261217202641-12-1440212/berkas-4-tersangka-kasus-pembunuhan-silva-dilimpahkan-ke-pn-surabaya'),
  a(R,'Persidangan Kasus Pembunuhan Silva Terbuka atau Tertutup? Begini Menurut KY','https://news.republika.co.id/berita/tq6k3c487/persidangan-kasus-pembunuhan-silva-terbuka-atau-tertutup-begini-menurut-ky')])

topic('danadesa','Polemik anggaran Rp5 miliar per desa: Mendagri tegaskan bukan uang tunai','id','politik','politik',['politik','ekonomi'],
 ['Kemendagri','dana desa'],
 'Mendagri Tito Karnavian menjelaskan bahwa anggaran Rp5 miliar per desa tidak diberikan dalam bentuk uang tunai, di tengah pertanyaan berapa sebenarnya dana yang diterima pemerintahan desa.',
 [a(L,'Bukan Uang Tunai, Ini Penjelasan Tito soal Anggaran Rp 5 Miliar per Desa',LR+'8355903/bukan-uang-tunai-ini-penjelasan-tito-soal-anggaran-rp-5-miliar-per-desa'),
  a(T,'Berapa Sebenarnya Pemerintahan Desa Menerima Dana Desa','https://www.tempo.co/politik/prabowo-subianto-dana-desa-kepala-desa-2310541')])

topic('lemhannas','Lemhannas: indeks ketahanan nasional triwulan III 2026 cukup tangguh','id','politik','umum',[],
 ['Lemhannas'],
 'Lemhannas merilis indeks ketahanan nasional triwulan III 2026 dengan hasil kategori cukup tangguh.',
 [a(A,'Lemhannas: Ketahanan nasional Indonesia cukup tangguh',ANT+'berita/5926358/lemhannas-ketahanan-nasional-indonesia-cukup-tangguh'),
  a(R,'Lemhannas Rilis Indeks Ketahanan Nasional Triwulan III 2026: Hasilnya Cukup Tangguh','https://news.republika.co.id/berita/tq6em5484/lemhannas-rilis-indeks-ketahanan-nasional-triwulan-iii-2026-hasilnya-cukup-tangguh')])

topic('avengers','Avengers: Doomsday dongkrak promo nonton, Secret Wars curi start IMAX','world','hiburan','umum',[],
 ['Avengers'],
 'Penayangan Avengers: Doomsday diiringi promo nonton bareng dari bank, sementara Marvel mengamankan layar IMAX lebih awal untuk Avengers: Secret Wars.',
 [a(CN,'Nobar Avengers Pakai BRI Kartu Kredit, Promo Buy 2 Get 1 Cinema XXI',CNI+'ekonomi/20261217124901-625-1439982/nobar-avengers-pakai-bri-kartu-kredit-promo-buy-2-get-1-cinema-xxi'),
  a(R,'Avengers: Secret Wars Curi Start IMAX, Tebus Peluang yang Sempat Lepas di Doomsday?','https://ameera.republika.co.id/berita/tq6fhe425/avengers-secret-wars-curi-start-imax-tebus-peluang-yang-sempat-lepas-di-doomsday')])

radar = [
 {"o":"Katadata","t":"Pertamina Kirim 397.179 Barel Minyak dari Aljazair, Tiba di Indonesia Awal 2027","u":KDA+"berita/energi/6b2389de8310b/pertamina-kirim-397179-barel-minyak-dari-aljazair-tiba-di-indonesia-awal-2027"},
 {"o":"Republika","t":"Konsolidasi BUMN, 52 Kapal Pertamina Bakal Gabung Arnantara","u":"https://ekonomi.republika.co.id/berita/tq6hhm490/konsolidasi-bumn-52-kapal-pertamina-bakal-gabung-arnantara"},
 {"o":"Republika","t":"Zulhas Ingin Gas LPG Bersubsidi Dijual di Kopdes Agar Harganya Rp 16.500","u":"https://news.republika.co.id/berita/tq6k5e377/zulhas-ingin-gas-lpg-bersubsidi-dijual-di-kopde-agar-harganya-rp-16500"},
 {"o":"Antara","t":"Bappenas: Diversifikasi energi untuk kurangi ketergantungan impor BBM","u":ANT+"berita/5926184/bappenas-diversifikasi-energi-untuk-kurangi-ketergantungan-impor-bbm"},
 {"o":"Kontan","t":"ESDM Rilis Aturan Baru untuk Perkuat Perdagangan Emisi Subsektor Pembangkit Listrik","u":"https://industri.kontan.co.id/news/esdm-rilis-aturan-baru-untuk-perkuat-perdagangan-emisi-subsektor-pembangkit-listrik"},
 {"o":"Republika","t":"Emisi GRK Indonesia Tembus 1,55 Miliar Ton pada 2024, Sektor Energi Dominan","u":"https://esgnow.republika.co.id/berita/tq5zab423/emisi-grk-indonesia-tembus-155-miliar-ton-pada-2024-sektor-energi-dominan"},
 {"o":"Nikkei Asia","t":"Energy giants greenlight $14bn Papua New Guinea LNG project","u":"https://asia.nikkei.com/business/energy/energy-giants-greenlight-14bn-papua-new-guinea-lng-project"},
 {"o":"Bloomberg","t":"China Could Ease Grid Strain by Shifting AI Tasks, Report Says","u":"https://www.bloomberg.com/news/articles/2026-12-17/china-could-ease-grid-strain-by-shifting-ai-tasks-report-says"},
]
# ---- compute ----
outlets = old['outlets']
vias = {
 'antara':('Halaman Terkini (salinan 17 Des 14.52 WIB) termasuk blok Terpopuler, ditambah halaman Terpopuler (sekitar 18 Des 05.50 WIB, 15 judul utama) + pencarian khusus situs per tanggal 17 Des; hanya daftar Terpopuler utama yang dihitung sebagai populer, bukan bilah samping', True, False),
 'detik':('Indeks detikNews dibaca langsung (18 Des dini hari, 20 judul) + indeks detikFinance (salinan 17 Des 08.35 WIB, hanya judul ≥17 Des) + halaman Terpopuler (pembaruan 17 Des 05.49 WIB; hanya judul bertanggal 17 Des dihitung) + pencarian khusus situs per tanggal 17 Des', True, False),
 'kompas':('Pencarian khusus situs per tanggal 17 Des (tanpa kata kunci topik); hanya URL bertanggal 2026/12/17', False, False),
 'cnbc':('Indeks dibaca langsung (judul 17 Des) + pencarian khusus situs per tanggal 17 Des; daftar Most Popular kosong', False, False),
 'kontan':('Pencarian khusus situs per tanggal 17 Des (tanpa kata kunci topik) + pencarian data pasar untuk metrik', False, False),
 'bisnis':('Pencarian khusus situs per tanggal 17 Des (tanpa kata kunci topik); URL bertanggal 20261217', False, False),
 'tempo':('Pencarian khusus situs per tanggal 17 Des (tanpa kata kunci topik); tanggal artikel tidak tercantum di URL', False, False),
 'liputan6':('Halaman indeks dibaca (salinan 17 Des 16.10 WIB, 20 judul + 4 Cek Fakta, semua 17 Des)', False, False),
 'cnn':('Indeks dibaca langsung (salinan 17 Des 13.06 WIB; 2 judul bertanggal 15–16 Des dibuang) + pencarian khusus situs per tanggal 17 Des', False, False),
 'kumparan':('Halaman Trending gagal dibaca (hanya kerangka situs, tanpa judul); diganti pencarian khusus situs per tanggal 17 Des', False, False),
 'katadata':('Halaman indeks hanya tersedia salinan 15 Des (di luar jendela) sehingga daftar Terpopuler tidak dihitung; diganti pencarian khusus situs per tanggal 17 Des', False, False),
 'tirto':('Pencarian khusus situs per tanggal 17 Des (tanpa kata kunci topik)', False, False),
 'republika':('Beranda dibaca langsung (salinan 17 Des 15.13 WIB) termasuk daftar Terpopuler (7 judul)', True, False),
 'aljazeera':('Halaman News dibaca (salinan 17 Des 10.50 WIB; judul 16 Des dibuang) + pencarian khusus situs per tanggal 17 Des', False, False),
 'bloomberg':('Halaman Asia gagal dibaca langsung; diganti pencarian khusus situs per tanggal 17 Des (URL bertanggal 2026-12-17)', False, False),
 'nikkei':('Pencarian khusus situs per tanggal 17 Des; judul tanpa tanggal di URL, tidak ada yang membentuk topik lintas media', False, False),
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
 {"label":"Rupiah spot","value":"Rp18.448","unit":"/US$","change":"−0,24%","dir":"down","note":"Penutupan Kamis 17 Des, melemah 44 poin dari Rp18.404 meski BI-Rate baru naik (Kontan); CNBC Indonesia mencatat penutupan di Rp18.420","src":"https://investasi.kontan.co.id/news/rupiah-ditutup-melemah-024-ke-rp-18448-per-dolar-as-kamis-1712"},
 {"label":"IHSG","value":"5.061,28","unit":"","change":"−0,29%","dir":"down","note":"Penutupan Kamis 17 Des, turun lima hari beruntun disertai jual bersih asing (CNBC Indonesia, Kontan, Bisnis)","src":"https://www.cnbcindonesia.com/market/20261217153904-17-795146/ihsg-ditutup-melemah-029-ke-level-506128"},
 {"label":"Brent","value":"US$89,66","unit":"/barel","change":"+4,04%","dir":"up","note":"Penutupan Kamis 17 Des (kontrak Februari 2027), naik US$3,48 setelah serangan Iran ke kapal tanker di sekitar Selat Hormuz (Kontan, terbit 18 Des 04.58 WIB)","src":"https://internasional.kontan.co.id/news/harga-minyak-ditutup-naik-4-serangan-ke-kapal-tanker-di-timteng-picu-kekhawatiran"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%); belum ada RDG baru dalam jendela ini. Kontan 17 Des masih merujuk BI-Rate 6,25%","src":"https://keuangan.kontan.co.id/news/bi-rate-jadi-625-muf-sebut-ada-peluang-kenaikan-suku-bunga-pembiayaan-pada-2027"},
]
# judul dibaca: Antara 48+45+10(cari), Detik 20+20+20+10(cari), CNBC 10+10, Liputan6 24, CNN 10+10, Kumparan 0+10,
# Katadata 25(basi)+10, Republika ~75, Al Jazeera 19+10, Bloomberg 10, Nikkei 10, Kompas 10, Kontan 10, Bisnis 10, Tempo 10, Tirto 10
headlinesRead = 103+70+20+24+20+10+35+75+29+10+10+10+10+10+10+10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-18T06:00:00+07:00",
 "updatedLabel":"Jumat, 18 Desember 2026 · 06.00 WIB",
 "window":"Jendela berita: 17 Des 2026 00.00 – 18 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-17T00:00:00+07:00","end":"2026-12-18T05:30:00+07:00","researched":"18 Desember 2026, 05.23–06.00 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":"Skor trending = 60% sebaran (jumlah media berbeda yang memberitakan topik, dibagi nilai tertinggi hari ini) + 25% volume (jumlah artikel, dibagi nilai tertinggi) + 15% popularitas (jumlah daftar Terpopuler/Trending yang memuat topik, dibagi 3 daftar yang berhasil dibaca dan masih dalam jendela hari ini: Antara, Detik, Republika). Bobot = 1 + 9 × skor (skala 1–10). Topik hanya ditampilkan bila diberitakan minimal 2 media.",
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":"Topik trending dihitung dari judul berita 16 media yang dibaca dengan cara yang sama setiap hari, bukan dari topik yang dipilih lebih dulu. Ukuran simpul menunjukkan skor trending; garis menunjukkan topik yang dibahas bersama dalam satu artikel atau melibatkan aktor yang sama.",
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
