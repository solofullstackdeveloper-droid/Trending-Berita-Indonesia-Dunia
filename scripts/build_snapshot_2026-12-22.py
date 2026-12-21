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
REP='https://news.republika.co.id/berita/'
DET='https://www.detik.com/'

# Artikel yang jelas membahas dua topik (dipakai di keduanya -> kaitan "co")
cnbc_bbm = a(C,'Prabowo Panggil Menteri-Menteri ke Hambalang, Bahas BBM Subsidi 2027',CNB+'news/20261221151937-4-796040/prabowo-panggil-menteri-menteri-ke-hambalang-bahas-bbm-subsidi-2027')
kd_bbm = a(KD,'Prabowo Kumpulkan Menteri Ekonomi di Hambalang, Bahas Subsidi BBM',KDA+'finansial/makro/6b28f2050bc9e/prabowo-kumpulkan-menteri-ekonomi-di-hambalang-bahas-subsidi-bbm')
kd_enji_kapolri = a(KD,'Kapolri Singgung Kasus Enji yang Jadi Tersangka Kepemilikan Senjata Ilegal',KDA+'berita/nasional/6b28d1379cfad/kapolri-singgung-kasus-enji-yang-jadi-tersangka-kepemilikan-senjata-ilegal')
tmp_enji_kapolri = a(T,'Kapolri Suyudi Tak Mau Kasus Kematian Steven Berbasis Opini',TMP+'hukum/kapolri-suyudi-steven-stefanus-enji-2311265')

topic('hambalang','Prabowo kumpulkan Wapres Amran dan tim ekonomi di Hambalang, minta update ekonomi dan persiapan 2027','id','ekonomi','ekonomi',['politik','ekonomi','energi'],
 ['Prabowo Subianto','Amran Sulaiman','Hambalang'],
 'Presiden Prabowo memanggil Wapres Amran Sulaiman, Menteri Keuangan, Gubernur BI, dan sejumlah menteri ekonomi ke Hambalang pada Senin sore untuk meminta laporan kondisi ekonomi menjelang akhir tahun. Rapat membahas persiapan kebijakan 2027, termasuk subsidi BBM.',
 [a(A,'Prabowo panggil tim ekonomi ke Hambalang bahas persiapan 2027',ANT+'5931404/prabowo-panggil-tim-ekonomi-ke-hambalang-bahas-persiapan-2027'),
  a(K,'Prabowo Minta "Update" Ekonomi RI ke Wapres Amran dan Para Menteri di Hambalang','https://nasional.kompas.com/read/2026/12/21/19123701/prabowo-minta-update-ekonomi-ri-ke-wapres-amran-dan-para-menteri-di'),
  cnbc_bbm,
  a(C,'Prabowo Gelar Rapat di Hambalang Hari Ini, Menkeu-Bos BI Dipanggil',CNB+'news/20261221135032-4-795993/prabowo-gelar-rapat-di-hambalang-hari-ini-menkeu-bos-bi-dipanggil'),
  a(KU,'Seskab Teddy: Prabowo Didampingi Amran Panggil Menteri ke Hambalang, Bahas Ekonomi di Akhir Tahun',KUM+'muhammad-lutfan-darmawan/seskab-teddy-prabowo-didampingi-amran-panggil-menteri-ke-hambalang-bahas-ekonomi-di-akhir-tahun-28oBu7k2U2g'),
  a(KU,'Prabowo Panggil Amran dan Sejumlah Menteri ke Hambalang',KUM+'mirsan-simamora/prabowo-panggil-amran-dan-sejumlah-menteri-ke-hambalang-28o4xdj8mcM'),
  kd_bbm,
  a(R,'Prabowo Panggil Tim Ekonomi ke Hambalang Bahas Persiapan 2027','https://ekonomi.republika.co.id/berita/tqebvf328/prabowo-panggil-tim-ekonomi-ke-hambalang-bahas-persiapan-2027'),
  a(CN,'Prabowo Panggil Amran dan Jajaran Kabinet ke Hambalang Sore Ini',CNI+'nasional/20261221152143-32-1441454/prabowo-panggil-amran-dan-jajaran-kabinet-ke-hambalang-sore-ini'),
  a(CN,'Kumpulkan Tim Ekonomi, Prabowo Minta Update Kondisi Jelang Akhir Tahun',CNI+'nasional/20261221190247-20-1441547/kumpulkan-tim-ekonomi-prabowo-minta-update-kondisi-jelang-akhir-tahun'),
  a(TI,'Prabowo Minta Tim Ekonomi Siapkan Kebijakan yang Matang di 2027',TIR+'prabowo-minta-tim-ekonomi-siapkan-kebijakan-yang-matang-di-2027-ie3L')])

topic('enji','Kasus tewasnya Steven di rumah Enji: prarekonstruksi, beda keterangan, dan Kapolri minta tak berbasis opini','id','hukum','umum',[],
 ['Enji','Polda Metro Jaya','Kapolri Suyudi','Senjata api ilegal'],
 'Kapolda Metro Jaya memimpin olah TKP dan prarekonstruksi kematian bos showroom Steven di rumah Enji; Kompolnas menyebut ada temuan baru dan aktornya mulai jelas, sementara Kapolda mengakui ada perbedaan keterangan. Ayah korban meragukan dugaan bunuh diri, pengacara Enji meminta publik tidak menuduh, dan Kapolri meminta penanganan kasus tidak didasarkan opini.',
 [a(A,'Kompolnas sebut ada temuan baru dalam prarekonstruksi kematian SS','https://sumbar.antaranews.com/berita/796658/kompolnas-sebut-ada-temuan-baru-dalam-prarekonstruksi-kematian-ss'),
  a(K,'Kesaksian Tetangga Enji pada Hari Bos Showroom Ditemukan Tewas: Mobil Hijau, Perempuan, dan Letusan','https://megapolitan.kompas.com/read/2026/12/21/08511741/kesaksian-tetangga-enji-pada-hari-bos-showroom-ditemukan-tewas-mobil'),
  a(K,'Kematian Bos Showroom di Rumah Enji, Ayah: Steven Bukan Kidal, Pakai Tangan Kanan','https://megapolitan.kompas.com/read/2026/12/21/17143181/kematian-bos-showroom-di-rumah-enji-ayah-steven-bukan-kidal-pakai-tangan'),
  a(CN,'Kapolda Metro Jaya Pimpin Olah TKP Kematian Bos Showroom di Rumah Enji',CNI+'nasional/20261221103357-12-1441262/kapolda-metro-jaya-pimpin-olah-tkp-kematian-bos-showroom-di-rumah-enji'),
  a(KU,'Pengacara Enji Minta Semua Pihak Tak Beropini Targetkan Seseorang Jadi Pelaku Penembakan Steven',KUM+'muhammad-lutfan-darmawan/pengacara-enji-minta-semua-pihak-tak-beropini-targetkan-seseorang-jadi-pelaku-penembakan-steven-28oFspfFyD2'),
  kd_enji_kapolri,
  a(TI,'Kapolda Metro Jaya Pantau Pra Rekonstruksi di Rumah Enji',TIR+'kapolda-metro-jaya-pantau-pra-rekonstruksi-di-rumah-enji-ie2K'),
  a(TI,'Kapolda Akui Ada Beda Keterangan Tewasnya Steven di Rumah Enji',TIR+'kapolda-akui-ada-beda-keterangan-tewasnya-steven-di-rumah-enji-ie2L'),
  a(R,'Sebut Kasus Kematian Bos Showroom Mobil Mulai Temui Titik Terang, Kompolnas: Aktornya Mulai Jelas',REP+'tqe275409/sebut-kasus-kematian-bos-showroom-mobil-mulai-temui-titik-terang-kompolnas-aktornya-mulai-jelas'),
  tmp_enji_kapolri,
  a(T,'Syarat Warga Sipil Memiliki Senjata Api di Indonesia','https://tempo.co/hukum/syarat-warga-sipil-memiliki-senjata-api-enji-2311164')])

topic('cuaca','BMKG peringatkan hujan lebat-ekstrem di puluhan provinsi hingga 24 Desember; banjir landa Purwakarta, Subang, Dayeuhkolot','id','sosial','umum',[],
 ['BMKG','Hujan lebat'],
 'BMKG memprediksi hujan lebat hingga ekstrem mengguyur 30 provinsi sampai 24 Desember dan menetapkan status siaga di 17 daerah, termasuk Jabodetabek, Kalsel, dan Sulsel. Banjir merendam 101 rumah di Purwakarta, banjir dan longsor terjadi di Cisalak Subang, dan banjir melumpuhkan perdagangan di Dayeuhkolot.',
 [a(D,'Kalsel dan Sulsel Potensi Hujan Ekstrem, Warga Daerah Ini Harap Waspada','https://news.detik.com/berita/d-8808126/kalsel-dan-sulsel-potensi-hujan-ekstrem-warga-daerah-ini-harap-waspada'),
  a(K,'BMKG Prediksi Hujan Lebat dan Ekstrem Guyur 30 Provinsi hingga 24 Desember','https://nasional.kompas.com/read/2026/12/21/12100061/bmkg-prediksi-hujan-lebat-dan-ekstrem-guyur-30-provinsi-hingga-24-desember'),
  a(K,'Banjir Rendam 101 Rumah di Purwakarta, Ketinggian Air Capai 1,5 Meter','https://bandung.kompas.com/read/2026/12/21/100945778/banjir-rendam-101-rumah-di-purwakarta-ketinggian-air-capai-15-meter'),
  a(C,'Wilayah RI Didominasi Hujan Lebat 21 Desember, Jabodetabek Basah',CNB+'tech/20261221081838-37-795842/wilayah-ri-didominasi-hujan-lebat-21-desember-jabodetabek-basah'),
  a(C,'BMKG Ingatkan Warga Wilayah Ini Siaga Berlipat Sampai 22 Desember 2026',CNB+'news/20261221104501-4-795912/bmkg-ingatkan-warga-wilayah-ini-siaga-berlipat-sampai-22-desember-2026'),
  a(CN,'Peringatan BMKG, 17 Daerah Berstatus Siaga Hujan Sangat Lebat Hari Ini',CNI+'teknologi/20261221061456-641-1441199/peringatan-bmkg-17-daerah-berstatus-siaga-hujan-sangat-lebat-hari-ini'),
  a(KD,'Prakiraan Cuaca Hari Ini: Waspadai Hujan Lebat, Angin Kencang hingga Petir',KDA+'berita/nasional/6b287c9a6d7e9/prakiraan-cuaca-hari-ini-waspadai-hujan-lebat-angin-kencang-hingga-petir'),
  a(TI,'10 Rumah di Cisalak Subang Terendam Banjir dan Tanah Longsor',TIR+'10-rumah-di-cisalak-subang-terendam-banjir-dan-tanah-longsor-ie2Q'),
  a(T,'Banjir Lumpuhkan Aktivitas Perdagangan di Dayeuhkolot',TMP+'foto/arsip/banjir-lumpuhkan-aktivitas-perdagangan-di-dayeuhkolot-2311239'),
  a(KT,'Jakarta Selatan dan Timur Berpotensi Hujan Sedang (21/12), Cek Wilayah Lainnya','https://regional.kontan.co.id/news/jakarta-selatan-dan-timur-berpotensi-hujan-sedang-2112-cek-wilayah-lainnya'),
  a(KT,'Jangan Lupa Bawa Payung! Kota Surabaya Diprediksi Hujan Hari Ini (21/12)','https://regional.kontan.co.id/news/jangan-lupa-bawa-payung-kota-surabaya-diprediksi-hujan-hari-ini-2112')])

topic('cpns','Pendaftaran CPNS 2026 diperpanjang hingga 27 Desember setelah 3 juta pelamar mendaftar','id','sosial','umum',[],
 ['BKN','CPNS 2026'],
 'Senin seharusnya menjadi hari terakhir pendaftaran CPNS 2026, tetapi BKN akhirnya memperpanjang pendaftaran hingga 27 Desember setelah sekitar 3 juta orang mendaftar. Media juga merangkum instansi yang sepi peminat dan syarat yang kerap membuat pelamar gugur.',
 [a(D,'Rincian Jumlah Pendaftar CPNS Update 21 Desember 2026, Ada Perpanjangan?',DET+'jogja/bisnis/d-8806921/rincian-jumlah-pendaftar-cpns-update-21-desember-2026-ada-perpanjangan'),
  a(D,'Hari Terakhir Pendaftaran CPNS 2026, Ini Link dan Cara Daftar di SSCASN BKN',DET+'jabar/jabar-gaskeun/d-8807259/hari-terakhir-pendaftaran-cpns-2026-ini-link-dan-cara-daftar-di-sscasn-bkn'),
  a(D,'Pendaftaran CPNS 2026 Tutup Jam Berapa? Simak Update Jumlah Pelamar!',DET+'jogja/bisnis/d-8806849/pendaftaran-cpns-2026-tutup-jam-berapa-simak-update-jumlah-pelamar'),
  a(D,'Pendaftaran CPNS 2026 Diperpanjang sampai 27 Desember, Cek Jadwal Terbaru!',DET+'edu/detikpedia/d-8807753/pendaftaran-cpns-2026-diperpanjang-sampai-27-desember-cek-jadwal-terbaru'),
  a(D,'3 Juta Orang Sudah Daftar, Pendaftaran CPNS 2026 Diperpanjang 27 Desember',DET+'bali/berita/d-8808231/3-juta-orang-sudah-daftar-pendaftaran-cpns-2026-diperpanjang-27-desember'),
  a(D,'Pendaftaran CPNS 2026 Diperpanjang hingga 27 Desember',DET+'sumut/berita/d-8807915/pendaftaran-cpns-2026-diperpanjang-hingga-27-desember'),
  a(L,'Pendaftaran CPNS 2026 Diperpanjang, Ini Jadwal Barunya','https://liputan6.com/bisnis/read/8357958/pendaftaran-cpns-2026-diperpanjang-ini-jadwal-barunya'),
  a(C,'Hari Terakhir Daftar CPNS 2026, BKN Belum Putuskan Perpanjangan',CNB+'news/20261221095301-4-795883/hari-terakhir-daftar-cpns-2026-bkn-belum-putuskan-perpanjangan'),
  a(B,'Pendaftaran CPNS 2026 Terakhir Hari Ini, Cek Update Jumlah Pelamar per Instansi','https://kabar24.bisnis.com/read/20261221/243/2031128/pendaftaran-cpns-2026-terakhir-hari-ini-cek-update-jumlah-pelamar-per-instansi'),
  a(T,'Apa Kriteria Pelamar CPNS Tidak Memenuhi Syarat',TMP+'politik/pelamar-cpns-tidak-memenuhi-syarat-2311100'),
  a(CN,'Pendaftaran CPNS 2026 Ditutup Hari Ini, Simak 10 Instansi Sepi Peminat',CNI+'ekonomi/20261221115531-532-1441298/pendaftaran-cpns-2026-ditutup-hari-ini-simak-10-instansi-sepi-peminat')])

topic('arusnataru','Jelang Natal: pemudik mulai berangkat, Ciwandan lengang, sopir truk blokade Gilimanuk, Bandung siapkan 1 juta wisatawan','id','sosial','umum',[],
 ['Nataru'],
 'Empat hari sebelum Natal, pemudik mulai berangkat dari Terminal Kampung Rambutan, sementara Pelabuhan Ciwandan masih lengang. Di Gilimanuk, sopir truk memblokade pelabuhan karena tidak bisa membeli tiket; ASDP menyiapkan layanan kendaraan listrik, dan Wali Kota Bandung memprediksi satu juta wisatawan serta mengancam memidanakan juru parkir liar.',
 [a(CN,'H-4 Natal 2026, Pelabuhan Ciwandan Terpantau Lengang',CNI+'nasional/20261221192851-20-1441560/h-4-natal-2026-pelabuhan-ciwandan-terpantau-lengang'),
  a(L,'Situasi Terkini Pelabuhan Ciwandan Jelang Natal dan Tahun Baru',L6+'regional/read/8358032/situasi-terkini-pelabuhan-ciwandan-jelang-natal-dan-tahun-baru'),
  a(KU,'Foto: Jelang Libur Nataru, Pemudik Mulai Berangkat dari Terminal Kampung Rambutan',KUM+'syawal-darisman/foto-jelang-libur-nataru-pemudik-mulai-berangkat-dari-terminal-kampung-rambutan-28o7ThLprGu'),
  a(TI,'Tak Bisa Beli Tiket, Sopir Truk Blokade Pelabuhan Gilimanuk',TIR+'tak-bisa-beli-tiket-sopir-truk-blokade-pelabuhan-gilimanuk-ie28'),
  a(T,'ASDP Layani Kendaraan Listrik saat Natal dan Tahun Baru',TMP+'ekonomi/asdp-layani-kendaraan-listrik-saat-natal-dan-tahun-baru-2311243'),
  a(R,'Walkot Prediksi Satu Juta Wisatawan akan Rayakan Libur Nataru di Bandung','https://rejabar.republika.co.id/berita/tqejxo282/walkot-prediksi-satu-juta-wisatawan-akan-rayakan-libur-nataru-di-bandung'),
  a(R,'Libur Nataru, Wali Kota Bandung Bakal Pidanakan Jukir Liar','https://rejabar.republika.co.id/berita/tqedv5282/libur-nataru-wali-kota-bandung-bakal-pidanakan-jukir-liar'),
  a(R,'PR Setiap Libur Nataru: Distribusi Pangan Sampai Parkir Liar','https://rejabar.republika.co.id/berita/tqembr282/pr-setiap-libur-nataru-distribusi-pangan-sampai-parkir-liar')])

topic('ribut','Eks Kapolda Jateng Irjen Ribut Hari Wibowo dipecat terkait penyimpanan senpi ilegal','id','hukum','umum',[],
 ['Polri','Senjata api ilegal'],
 'Polri menggelar sidang etik terhadap mantan Kapolda Jawa Tengah Irjen Ribut Hari Wibowo atas dugaan kepemilikan senjata api ilegal dan memutuskan memecatnya. Polri juga menyita delapan senjata api nonorganik.',
 [a(KD,'Polri Gelar Sidang Etik Irjen Ribut Hari Wibowo Terkait Senpi Ilegal',KDA+'berita/nasional/6b2898cdcb068/polri-gelar-sidang-etik-irjen-ribut-hari-wibowo-terkait-senpi-ilegal'),
  a(R,'Polri Pecat Eks Kapolda Jateng Terkait Penyimpanan Senpi Ilegal',REP+'tqe87s328/polri-pecat-eks-kapolda-jateng-terkait-penyimpanan-senpi-ilegal'),
  a(R,'Irjen Ribut Hari Dipecat, Polri Sita Delapan Senpi Nonorganik',REP+'tqebbb484/irjen-ribut-hari-dipecat-polri-sita-delapan-senpi-nonorganik'),
  a(CN,'Eks Kapolda Jateng Irjen Ribut Jalani Sidang Etik Terkait Senpi Ilegal',CNI+'nasional/20261221090554-12-1441234/eks-kapolda-jateng-irjen-ribut-jalani-sidang-etik-terkait-senpi-ilegal'),
  a(KU,'Eks Kapolda Jateng Irjen Ribut Wibowo Disidang Etik soal Dugaan Kepemilikan Senpi Ilegal Hari Ini',KUM+'paulina-herasmaranindar1510104220784/eks-kapolda-jateng-irjen-ribut-wibowo-disidang-etik-soal-dugaan-kepemilikan-senpi-ilegal-hari-ini-28o3ekmTSH5'),
  a(TI,'Eks Kapolda Jateng Irjen Ribut Hari Wibowo Jalani Sidang Etik',TIR+'eks-kapolda-jateng-irjen-ribut-hari-wibowo-jalani-sidang-etik-ie2z')])

topic('rupiah','Rupiah berbalik menguat ke Rp18.402 per dolar AS, defisit APBN 2027 jadi sorotan','id','ekonomi','ekonomi',['ekonomi'],
 ['Rupiah','APBN 2027'],
 'Rupiah dibuka di sekitar Rp18.400, sempat melemah ke Rp18.422 di tengah hari, lalu ditutup menguat tipis ke kisaran Rp18.402 per dolar AS. Pelaku pasar mencermati defisit APBN 2027, konflik geopolitik, dan arah kebijakan The Fed.',
 [a(C,'Rupiah Dibuka Rp18.400 per Dolar AS Pagi Ini',CNB+'market/20261221090328-17-795864/rupiah-dibuka-rp18400-per-dolar-as-pagi-ini'),
  a(C,'Rupiah Parkir di Posisi Rp18.385 per Dolar AS',CNB+'market/20261221150112-17-796020/rupiah-parkir-di-posisi-rp18385-per-dolar-as'),
  a(K,'Rupiah Menguat, Defisit APBN 2027 Jadi Perhatian Investor','https://money.kompas.com/read/2026/12/21/160313226/rupiah-menguat-defisit-apbn-2027-jadi-perhatian-investor'),
  a(L,'Rupiah Menguat, Pasar Dibayangi Defisit APBN 2027',L6+'bisnis/read/8357979/rupiah-menguat-pasar-dibayangi-defisit-apbn-2027'),
  a(KT,'Rupiah Menguat ke Rp 18.402 pada Senin (21/12), Cek Proyeksinya untuk Selasa (22/12)','https://investasi.kontan.co.id/news/rupiah-menguat-ke-rp-18402-pada-senin-2112-cek-proyeksinya-untuk-selasa-2212'),
  a(KT,'Rupiah Menguat Tipis, Konflik Geopolitik dan Kebijakan The Fed Masih Membayangi','https://investasi.kontan.co.id/news/rupiah-menguat-tipis-konflik-geopolitik-dan-kebijakan-the-fed-masih-membayangi'),
  a(TI,'Nilai Tukar Rupiah Menguat Tipis Rp18.401 Per Dolar Hari Ini',TIR+'nilai-tukar-rupiah-menguat-tipis-rp18401-per-dolar-hari-ini-ie2s')])

topic('papua','Pemerintah dorong pendekatan kesejahteraan di Papua: ribuan rumah, jalan Rp4,4 triliun, dan 3,9 juta hektare sagu','id','politik','politik',['politik','ekonomi'],
 ['Papua','Amran Sulaiman','Prabowo Subianto'],
 'Wapres Amran menggelar rapat ketiga soal Papua bersama Mendagri dan MenPKP, membahas potensi kopi, pembangunan jalan senilai Rp4,4 triliun, dan pengembangan 3,9 juta hektare sagu, lalu melapor ke Presiden. Pemerintah juga membangun ribuan rumah, sementara Kadin mengusulkan penguatan investasi swasta.',
 [a(C,'Pendekatan Kesejahteraan, Prabowo Bangun Ribuan Rumah di Papua',CNB+'news/20261221140723-4-796000/pendekatan-kesejahteraan-prabowo-bangun-ribuan-rumah-di-papua'),
  a(B,'Wapres Amran Siapkan Pengembangan 3,9 Juta Hektare Sagu di Papua','https://papua.bisnis.com/read/20261221/414/2031181/wapres-amran-siapkan-pengembangan-39-juta-hektare-sagu-di-papua'),
  a(L,'Amran Dorong Pendekatan Kesejahteraan dalam Penanganan Papua',L6+'news/read/8357670/amran-dorong-pendekatan-kesejahteraan-dalam-penanganan-papua'),
  a(KU,'Wapres Amran Rapat Bareng Mendagri-MenPKP, Ungkap Arahan Prabowo soal Papua',KUM+'paulina-herasmaranindar1510104220784/wapres-amran-rapat-bareng-mendagri-menpkp-ungkap-arahan-prabowo-soal-papua-28o1WaAimmL'),
  a(KU,'Rapat Ketiga soal Papua, Amran: Bahas Potensi Kopi-Bangun Jalan Rp 4,4 T, Sore Ini Lapor Presiden',KUM+'trivosa21ginting/rapat-ketiga-soal-papua-amran-bahas-potensi-kopi-bangun-jalan-rp-4-4-t-sore-ini-lapor-presiden-28o5UIUV7di'),
  a(KT,'Kadin Usulkan Penguatan Investasi Swasta untuk Bangkitkan Ekonomi Papua','https://nasional.kontan.co.id/news/kadin-usulkan-penguatan-investasi-swasta-untuk-bangkitkan-ekonomi-papua')])

topic('ihsg','IHSG naik tipis 0,01% ke 5.191 di awal pekan pendek Natal, pasar menanti window dressing','id','ekonomi','ekonomi',['ekonomi'],
 ['IHSG','BEI'],
 'IHSG dibuka menguat lalu bergerak terbatas dan ditutup naik tipis 0,01% ke 5.191,83 pada Senin, dengan saham teknologi justru anjlok. Analis menimbang peluang window dressing selama pekan pendek Natal.',
 [a(C,'Awal Pekan IHSG Dibuka Menguat 0,13% ke Level 5.198',CNB+'market/20261221084853-17-795859/awal-pekan-ihsg-dibuka-menguat-013-ke-level-5198'),
  a(C,'IHSG Ditutup Menguat Tipis 0,01% ke Level 5.191,83',CNB+'market/20261221155355-17-796053/ihsg-ditutup-menguat-tipis-001-ke-level-519183'),
  a(C,'Video: Menanti Window Dressing Akhir Tahun, IHSG & Rupiah Melemah',CNB+'market/20261221125650-19-795971/video-menanti-window-dressing-akhir-tahun-ihsg-rupiah-melemah'),
  a(B,'Indeks Bisnis-27 Dibuka Menguat, Saham BRMS–MEDC ke Zona Hijau','https://market.bisnis.com/read/20261221/7/2031118/indeks-bisnis-27-dibuka-menguat-saham-brms-medc-ke-zona-hijau'),
  a(B,'IHSG Dibuka Melemah Tertekan Laju BBCA hingga TLKM Cs','https://market.bisnis.com/read/20261221/7/2031117/ihsg-dibuka-melemah-tertekan-laju-bbca-hingga-tlkm-cs'),
  a(B,'IHSG Berpeluang Rebound, Pantau Saham TLKM, BMRI, hingga TPIA','https://market.bisnis.com/read/20261221/7/2031100/ihsg-berpeluang-rebound-pantau-saham-tlkm-bmri-hingga-tpia'),
  a(KD,'IHSG Ditutup di Zona Hijau, Saham Teknologi Justru Anjlok 2,29%, BBCA Stagnan',KDA+'finansial/bursa/6b2900c3a5722/ihsg-ditutup-di-zona-hijau-saham-teknologi-justru-anjlok-2-29-bbca-stagnan'),
  a(KT,'Menilik Prospek Pasar dan Window Dressing pada Pekan Pendek Natal 2026','https://investasi.kontan.co.id/news/menilik-prospek-pasar-dan-window-dressing-pada-pekan-pendek-natal-2026')])

topic('emas','Harga emas Antam stagnan di Rp2,458 juta per gram, emas global turun','id','ekonomi','ekonomi',['ekonomi'],
 ['Antam','Pegadaian'],
 'Harga emas Antam pada Senin tidak berubah di Rp2.458.000 per gram dan harga di Pegadaian stabil, sementara harga emas dunia turun karena prospek kenaikan suku bunga The Fed. Sebagian pembeli emas Antam masih merugi menjelang Natal.',
 [a(CN,'Harga Emas Antam Stabil di Level Rp2,458 Juta per Gram Hari Ini',CNI+'ekonomi/20261221095313-92-1441246/harga-emas-antam-stabil-di-level-rp2458-juta-per-gram-hari-ini'),
  a(L,'Harga Emas Pegadaian Hari Ini Stabil, Cek Daftar Galeri24, Antam, dan UBS',L6+'bisnis/read/8357655/harga-emas-pegadaian-hari-ini-stabil-cek-daftar-galeri24-antam-dan-ubs'),
  a(TI,'Harga Emas Antam 21 Desember 2026: Stagnan Rp2.458.000 Per Gram',TIR+'harga-emas-antam-21-desember-2026-stagnan-rp2458000-per-gram-ie2q'),
  a(B,'Para Pembeli Emas Antam yang Masih Gigit Jari Jelang Natal 2026','https://premium.bisnis.com/read/20261221/657/2031116/para-pembeli-emas-antam-yang-masih-gigit-jari-jelang-natal-2026'),
  a(KT,'Harga Emas Turun di Tengah Prospek Kenaikan Suku Bunga The Fed','https://internasional.kontan.co.id/news/harga-emas-turun-di-tengah-prospek-kenaikan-suku-bunga-the-fed')])

topic('dkpp','DKPP pecat Ketua KPU Afifuddin dan anggota Idham Holik terkait syarat ijazah Gibran','id','politik','politik',['politik'],
 ['DKPP','KPU','Gibran Rakabuming Raka'],
 'DKPP memutuskan memberhentikan Ketua KPU Afifuddin dan anggota Idham Holik serta menjatuhkan peringatan keras kepada empat anggota lain terkait aduan etik soal syarat pendidikan dalam pencalonan Gibran sebagai wakil presiden.',
 [a(K,'DKPP Pecat Anggota KPU Idham Holik Terkait Pasal Syarat Pendidikan Gibran','https://nasional.kompas.com/read/2026/12/21/15055311/dkpp-pecat-anggota-kpu-idham-holik-terkait-pasal-syarat-pendidikan-gibran'),
  a(T,'Putusan DKPP soal Syarat Ijazah Gibran: Ketua KPU Dipecat',TMP+'politik/putusan-dkpp-soal-syarat-ijazah-gibran-ketua-kpu-dipecat-2311242'),
  a(KU,'Perjalanan Aduan Etik KPU soal Pencalonan Gibran Wapres hingga Berujung Disanksi DKPP',KUM+'muhammad-lutfan-darmawan/perjalanan-aduan-etik-kpu-soal-pencalonan-gibran-wapres-hingga-berujung-disanksi-dkpp-28oD1W4yrAm'),
  a(CN,'Ketua KPU Afifuddin dan Anggota Idham Holik Dipecat soal Ijazah Gibran',CNI+'nasional/20261221141243-32-1441409/ketua-kpu-afifuddin-dan-anggota-idham-holik-dipecat-soal-ijazah-gibran'),
  a(CN,'Empat Anggota KPU Disanksi Peringatan Keras Imbas Ijazah Gibran',CNI+'nasional/20261221155117-32-1441477/empat-anggota-kpu-disanksi-peringatan-keras-imbas-ijazah-gibran')])

topic('banjirjkt','Pramono: Jakarta tak mungkin bebas banjir, modifikasi cuaca kembali digelar','id','sosial','umum',[],
 ['Jakarta','Pramono Anung','Hujan lebat'],
 'Gubernur Pramono Anung menyatakan Jakarta sulit bebas banjir karena sekitar 40 persen wilayahnya berada di bawah muka laut, dan kembali menggelar operasi modifikasi cuaca. Meski begitu, Kali Ciliwung tetap meluap dan sejumlah mal sempat kebanjiran.',
 [a(TI,'Pramono: Jakarta Sulit Bebas Banjir, Modifikasi Cuaca Digelar',TIR+'pramono-jakarta-sulit-bebas-banjir-modifikasi-cuaca-digelar-ie2H'),
  a(R,'40 Persen Wilayah Berada di Bawah Muka Laut, Pramono: Jakarta tidak Mungkin Bebas Banjir',REP+'tqdwj4487/40-persen-wilayah-berada-di-bawah-muka-laut-pramono-jakarta-tidak-mungkin-bebas-banjir'),
  a(R,'Operasi Modifikasi Cuaca Sudah Digelar Tapi Kali Ciliwung Masih Meluap Akibatkan Banjir',REP+'tqedhc409/operasi-modifikasi-cuaca-sudah-digelar-tapi-kali-ciliwung-masih-meluap-akibatkan-banjir'),
  a(KU,'Antisipasi Hujan, Pramono Kembali Gelar Modifikasi Cuaca di Jakarta',KUM+'paulina-herasmaranindar1510104220784/antisipasi-hujan-pramono-kembali-gelar-modifikasi-cuaca-di-jakarta-28o3IzPRNgo'),
  a(T,'Mengapa Mal-mal di Jakarta Kebanjiran',TMP+'politik/mengapa-mal-mal-di-jakarta-kebanjiran-2311199')])

topic('malaysia','Koalisi PM Anwar pecah: BN keluar, 8 menteri dan 5 wamen mundur, wakil PM baru ditunjuk','world','geopolitik','umum',[],
 ['Anwar Ibrahim','Malaysia'],
 'Barisan Nasional menarik diri dari koalisi pemerintahan Malaysia, diikuti pengunduran diri delapan menteri dan lima wakil menteri. PM Anwar Ibrahim sempat menyebut ada upaya penggulingan pemerintah dan menunjuk Mohamed Khaled Nordin sebagai wakil perdana menteri.',
 [a(C,'Kronologi Malaysia Gonjang-Ganjing, 8 Menteri & 5 Wamen Anwar Mundur',CNB+'news/20261221133432-4-795987/kronologi-malaysia-gonjang-ganjing-8-menteri-5-wamen-anwar-mundur'),
  a(C,'Anwar Ibrahim Sempat Sebut Upaya Penggulingan Pemerintah, Ini Faktanya',CNB+'news/20261221183641-4-796138/anwar-ibrahim-sempat-sebut-upaya-penggulingan-pemerintah-ini-faktanya'),
  a(L,'Mohamed Khaled Nordin Ditunjuk Jadi Wakil PM Malaysia',L6+'global/read/8358077/mohamed-khaled-nordin-ditunjuk-jadi-wakil-pm-malaysia'),
  a(CN,'Ini Penyebab Koalisi Anwar Pecah sampai Ramai Menteri Malaysia Mundur',CNI+'internasional/20261221203510-106-1441585/apa-penyebab-koalisi-pm-anwar-pecah-sampai-ramai-menteri-mundur'),
  a(NK,"Anwar's key ally BN pulls out of Malaysia's ruling coalition",'https://asia.nikkei.com/politics/anwar-s-key-ally-bn-pulls-out-of-malaysia-s-ruling-coalition')])

topic('gaza','Gaza: Israel tembaki gedung UNRWA, 57 warga Palestina tewas sejak Eisenkot menjabat; Mesir desak rencana damai','world','geopolitik','umum',[],
 ['Israel','Gaza','Gadi Eisenkot'],
 'Serangan Israel ke gedung UNRWA di Gaza menewaskan sedikitnya tiga orang, dan sedikitnya 57 warga Palestina terbunuh sejak Gadi Eisenkot menjabat PM. Presiden Mesir mendesak Israel menjalankan penuh rencana perdamaian, sementara Israel memerintahkan warga Palestina dekat Yerusalem membongkar rumah mereka sendiri.',
 [a(A,'Presiden Mesir desak Israel terapkan penuh rencana perdamaian Gaza',ANT+'5931683/presiden-mesir-desak-israel-terapkan-penuh-rencana-perdamaian-gaza'),
  a(A,'Dewan Perdamaian dan Israel rampungkan rencana bagi Gaza',ANT+'5931872/dewan-perdamaian-dan-israel-rampungkan-rencana-bagi-gaza'),
  a(R,'Sedikitnya 57 Warga Palestina Terbunuh Sejak Eisenkot Menjabat PM Israel, Termasuk Pemain Basket',REP+'tqebwi377/sedikitnya-57-warga-palestina-terbunuh-sejak-eisenkot-menjabat-pm-israel-termasuk-pemain-basket'),
  a(AJ,'At least three killed after Israel shells UNRWA building in Gaza','https://www.aljazeera.com/news/2026/12/21/at-least-three-killed-after-israel-shells-unrwa-building-in-gaza'),
  a(AJ,'Israel orders Palestinians near Jerusalem to demolish their own homes','https://www.aljazeera.com/news/2026/12/21/israel-orders-palestinians-near-jerusalem-to-demolish-their-own-homes')])

topic('satgaspkh','Prabowo panggil Jaksa Agung, perintahkan Satgas PKH lanjutkan penertiban kawasan hutan','id','hukum','politik',['politik'],
 ['Prabowo Subianto','Kejaksaan Agung','Satgas PKH'],
 'Presiden Prabowo memanggil Jaksa Agung ke Hambalang dan memerintahkan Satuan Tugas Penertiban Kawasan Hutan melanjutkan penertiban hutan.',
 [a(K,'Prabowo Panggil Jaksa Agung, Perintahkan Satgas PKH Lanjutkan Penertiban Hutan','https://nasional.kompas.com/read/2026/12/21/20532411/prabowo-panggil-jaksa-agung-perintahkan-satgas-pkh-lanjutkan-penertiban'),
  a(B,'Prabowo Minta Penertiban Kawasan Hutan Dilanjutkan','https://kabar24.bisnis.com/read/20261221/15/2031366/prabowo-minta-penertiban-kawasan-hutan-dilanjutkan'),
  a(L,'Prabowo Beri Arahan ke Jaksa Agung soal Kelanjutan Tugas Satgas PKH',L6+'news/read/8358136/prabowo-beri-arahan-ke-jaksa-agung-soal-kelanjutan-tugas-satgas-pkh'),
  a(CN,'Prabowo Panggil Jaksa Agung ke Hambalang, Minta Lanjut Tertibkan Hutan',CNI+'nasional/20261221193806-12-1441562/prabowo-panggil-jaksa-agung-ke-hambalang-minta-lanjut-tertibkan-hutan')])

topic('demopapua','Mahasiswa Papua kembali berdemo di depan kantor PBB Jakarta','id','sosial','umum',[],
 ['Papua'],
 'Massa mahasiswa Papua menggelar aksi di depan kantor PBB di Jakarta Pusat pada Senin; media memantau titik demo dan kondisi lokasi setelah aksi.',
 [a(D,'Kondisi Terkini Depan Kantor PBB Jakarta Usai Demo Mahasiswa Papua','https://news.detik.com/berita/d-8808212/kondisi-terkini-depan-kantor-pbb-jakarta-usai-demo-mahasiswa-papua'),
  a(K,'Mahasiswa Papua Demo Depan Kantor PBB Jakpus Hari Ini, Massa Belum Tiba','https://megapolitan.kompas.com/read/2026/12/21/09252561/mahasiswa-papua-demo-depan-kantor-pbb-jakpus-hari-ini-massa-belum-tiba'),
  a(L,'Cek Titik Demo di Jakarta Hari Ini, Ada Aksi Mahasiswa Papua',L6+'news/read/8357931/cek-titik-demo-di-jakarta-hari-ini-ada-aksi-mahasiswa-papua'),
  a(CN,'Aksi Massa Papua Kembali Digelar di Depan Kantor PBB di Jakarta',CNI+'nasional/20261221141946-20-1441417/aksi-massa-papua-kembali-digelar-di-depan-kantor-pbb-di-jakarta')])

topic('chipai','AS perketat ekspor chip AI ke China di tengah skandal Nvidia','world','teknologi','umum',['ekonomi'],
 ['Amerika Serikat','Nvidia','Chip AI'],
 'Kongres AS meloloskan aturan yang memperketat ekspor chip AI ke China di tengah skandal Nvidia, sehingga raksasa seperti Alibaba dan Tencent terancam sulit mengakses chip Nvidia. Penyedia layanan AI NexAI bersiap menghentikan layanan pelanggan akibat aturan tersebut.',
 [a(KT,'AS Perketat Ekspor Chip AI, Alibaba hingga Tencent Terancam Sulit Akses Nvidia','https://internasional.kontan.co.id/news/as-perketat-ekspor-chip-ai-alibaba-hingga-tencent-terancam-sulit-akses-nvidia'),
  a(AJ,'US House votes to tighten AI chip exports to China amid Nvidia scandal','https://www.aljazeera.com/news/2026/12/21/us-house-votes-to-tighten-ai-chip-exports-to-china-amid-nvidia-scandal'),
  a(NK,'US Senate passes export-control legislation amid Nvidia concerns','https://asia.nikkei.com/economy/trade-war/us-senate-passes-export-control-legislation-amid-nvidia-concerns'),
  a(TI,'NexAI Siap Hentikan Layanan Pelanggan Imbas Aturan Ekspor AS',TIR+'nexai-siap-hentikan-layanan-pelanggan-imbas-aturan-ekspor-as-ie2V')])

topic('google','Layanan Google down Senin sore: Gmail, Search, Gemini, hingga YouTube tak bisa diakses','world','teknologi','umum',[],
 ['Google'],
 'Sejumlah layanan Google, termasuk Search, Gmail, Gemini, Drive, dan YouTube, tidak bisa diakses pada Senin sore WIB, memicu keluhan pengguna di media sosial.',
 [a(K,'Layanan Google Down Senin Sore, Gmail, Gemini, Search, dan Drive Tidak Bisa Diakses','https://tekno.kompas.com/read/2026/12/21/16543697/layanan-google-down-senin-sore-gmail-gemini-search-dan-drive-tidak-bisa-diakses'),
  a(C,'Google, Gmail, dan Gemini Down Senin Sore, Pengguna Komplain di Medsos',CNB+'tech/20261221173829-37-796127/google-gmail-dan-gemini-down-senin-sore-pengguna-komplain-di-medsos'),
  a(CN,'Google Search Hingga Gmail Down Senin Sore, Pengguna Mengeluh',CNI+'teknologi/20261221165146-185-1441499/google-search-hingga-gmail-down-senin-sore-pengguna-mengeluh'),
  a(CN,'Daftar Layanan Google Down dan Tak Bisa Diakses: Gmail Hingga YouTube',CNI+'teknologi/20261221171128-185-1441508/daftar-layanan-google-down-dan-tak-bisa-diakses-gmail-hingga-youtube')])

topic('superleague','Super League: PSM ditahan Isenmulang 2-2, jelang Persijap vs Persija dan Persebaya vs Persik','id','olahraga','umum',[],
 ['Super League'],
 'PSM Makassar bermain imbang 2-2 dengan Isenmulang FC, sementara jadwal Selasa menampilkan Persijap melawan Persija dan Persebaya yang berusaha keluar dari zona degradasi saat menjamu Persik.',
 [a(A,'Isenmulang FC berbagi poin dengan PSM Makassar usai bermain imbang 2-2',ANT+'5931443/isenmulang-fc-berbagi-poin-dengan-psm-makassar-usai-bermain-imbang-2-2'),
  a(CN,'Jadwal Super League Hari Ini, Selasa 22 Desember 2026',CNI+'olahraga/20261221152334-142-1441452/jadwal-super-league-hari-ini-selasa-22-desember-2026'),
  a(CN,'Jadwal Siaran Langsung Persijap vs Persija di Super League 2026/2027',CNI+'olahraga/20261222000536-142-1441622/jadwal-siaran-langsung-persijap-vs-persija-di-super-league-2026-2027'),
  a(D,'Hadapi Persik, Persebaya Bawa Misi Keluar Zona Degradasi',DET+'jatim/sepakbola/d-8808112/hadapi-persik-persebaya-bawa-misi-keluar-zona-degradasi')])

topic('subsidibbm','Subsidi dan potensi kenaikan harga BBM 2027 dibahas di Hambalang dan Dewan Energi Nasional','id','energi','energi',['energi','ekonomi','politik'],
 ['Subsidi BBM','Prabowo Subianto'],
 'Rapat tim ekonomi di Hambalang membahas skema subsidi BBM untuk 2027, sementara Dewan Energi Nasional angkat bicara soal potensi kenaikan harga BBM.',
 [cnbc_bbm, kd_bbm,
  a(T,'Dewan Energi Nasional Bicara soal Potensi Kenaikan Harga BBM',TMP+'ekonomi/dewan-energi-nasional-bicara-soal-potensi-kenaikan-harga-bbm-2311289')])

topic('tol','Diskon tarif tol 30% untuk libur Nataru mulai berlaku di Jawa dan Sumatra','id','ekonomi','umum',['ekonomi'],
 ['Nataru','Jalan tol'],
 'Mulai Senin, potongan tarif tol 30 persen berlaku di sejumlah ruas di Jawa dan Sumatra, termasuk Tol Cipali, untuk menyambut libur Natal dan Tahun Baru.',
 [a(K,'Sambut Nataru 2027, Tol Cipali Berlakukan Diskon Tarif 30 Persen Hari Ini','https://bandung.kompas.com/read/2026/12/21/082445278/sambut-nataru-2027-tol-cipali-berlakukan-diskon-tarif-30-persen-hari-ini'),
  a(C,'Catat! Mulai Hari Ini Diskon Tarif Tol 30% Berlaku di Jawa-Sumatera',CNB+'news/20261221094436-4-795881/catat-mulai-hari-ini-diskon-tarif-tol-30-berlaku-di-jawa-sumatera'),
  a(L,'Diskon Tarif Tol Nataru Mulai Berlaku Hari Ini, 30% di Jawa dan Sumatra',L6+'bisnis/read/8357692/diskon-tarif-tol-nataru-mulai-berlaku-hari-ini-30-di-jawa-dan-sumatra')])

topic('minyak','Harga minyak dunia stabil-naik, pasar dibayangi risiko pasokan dan konflik Timur Tengah','world','energi','energi',['energi','ekonomi'],
 ['Minyak dunia','Timur Tengah'],
 'Harga minyak dunia bergerak stabil cenderung naik karena investor mewaspadai gangguan pasokan dan situasi di Timur Tengah.',
 [a(KT,'Harga Minyak Stabil, Investor Berhati-hati Terkait Situasi di Timur Tengah','https://internasional.kontan.co.id/news/harga-minyak-stabil-investor-berhati-hati-terkait-situasi-di-timur-tengah'),
  a(KT,'Harga Minyak Dunia Stabil, Pasar Dibayangi Risiko Pasokan dan Konflik Timur Tengah','https://internasional.kontan.co.id/news/harga-minyak-dunia-stabil-pasar-dibayangi-risiko-pasokan-dan-konflik-timur-tengah'),
  a(TI,'Harga Minyak Dunia Naik karena Kekhawatiran Gangguan Pasokan',TIR+'harga-minyak-dunia-naik-karena-kekhawatiran-gangguan-pasokan-ie2D')])

topic('avtur','Pertamina turunkan harga avtur hingga 10% di 36 bandara jelang libur akhir tahun','id','energi','energi',['energi','ekonomi'],
 ['Pertamina'],
 'Pertamina memberikan diskon harga avtur hingga 10 persen di 36 bandara, yang berpotensi menurunkan harga tiket pesawat selama libur akhir tahun.',
 [a(KD,'Harga Avtur Turun hingga 10% di 36 Bandara, Tiket Pesawat Berpotensi Lebih Murah',KDA+'berita/industri/6b28a809e9ca3/harga-avtur-turun-hingga-10-di-36-bandara-tiket-pesawat-berpotensi-lebih-murah'),
  a(T,'Pertamina Diskon Harga Avtur hingga 10 Persen di 36 Bandara',TMP+'ekonomi/pertamina-diskon-harga-avtur-hingga-10-persen-di-36-bandara-2311228')])

topic('kapolri','Kapolri Suyudi instruksikan penegakan hukum "tajam ke atas"','id','hukum','umum',[],
 ['Kapolri Suyudi','Polri'],
 'Kapolri Suyudi meminta jajarannya mengubah paradigma dan berani menegakkan hukum terhadap pihak yang kuat, bukan hanya kepada yang lemah.',
 [a(KU,'Kapolri Suyudi Minta Anak Buahnya Berani Tajam ke Atas: Jangan yang Lemah-Lemah Aja',KUM+'kumparannews/kapolri-suyudi-minta-anak-buahnya-berani-tajam-ke-atas-jangan-yang-lemah-lemah-aja-28o6pwL7cRD'),
  a(B,'Ubah Paradigma, Kapolri Beri Instruksi Penegakan Hukum Tajam ke Atas','https://kabar24.bisnis.com/read/20261221/15/2031153/ubah-paradigma-kapolri-beri-instruksi-penegakan-hukum-tajam-ke-atas')])

topic('tapioka','Harga tepung tapioka melonjak, Kemendag pastikan impor tidak ditutup','id','ekonomi','ekonomi',['ekonomi'],
 ['Kemendag'],
 'Kementerian Perdagangan menegaskan tidak akan menutup impor di tengah lonjakan harga tepung tapioka.',
 [a(K,'Harga Tepung Tapioka Melonjak, Kemendag Pastikan Tak Tutup Impor','https://money.kompas.com/read/2026/12/21/180600926/harga-tepung-tapioka-melonjak-kemendag-pastikan-tak-tutup-impor'),
  a(B,'Harga Tepung Tapioka Melonjak, Kemendag Tegaskan Tak Tutup Impor','https://ekonomi.bisnis.com/read/20261221/12/2031287/harga-tepung-tapioka-melonjak-kemendag-tegaskan-tak-tutup-impor')])

topic('paspampres','Paspampres resmikan dua satuan baru: Grup E dan Batalyon Zeni','id','politik','umum',[],
 ['Paspampres'],
 'Komandan Paspampres meresmikan dua satuan baru, yakni Grup E dan Batalyon Zeni.',
 [a(K,'Paspampres Punya 2 Satuan Baru: Grup E dan Batalyon Zeni','https://nasional.kompas.com/read/2026/12/21/16451171/paspampres-punya-2-satuan-baru-grup-e-dan-batalyon-zeni'),
  a(KU,'Danpaspampres Resmikan Grup E dan Batalyon Zeni Paspampres',KUM+'muhammad-lutfan-darmawan/danpaspampres-resmikan-grup-e-dan-batalyon-zeni-paspampres-28o7zC74NzU')])

topic('silva','Kasus kematian Silva: empat anak berhadapan hukum dipindah jelang sidang','id','hukum','umum',[],
 ['Kasus Silva'],
 'Menjelang persidangan, empat anak berhadapan dengan hukum dalam kasus kematian Silva dipindahkan ke rutan perempuan Surabaya; Antara juga meluruskan kabar keliru soal vonis mati dalam kasus ini.',
 [a(K,'Jelang Sidang, 4 ABH Kasus Kematian Silva Dipindah ke Rutan Perempuan Surabaya','https://surabaya.kompas.com/read/2026/12/21/132821878/jelang-sidang-4-abh-kasus-kematian-silva-dipindah-ke-rutan-perempuan'),
  a(A,'Cek fakta, majelis hakim jatuhkan vonis mati kepada Chelsea dkk dalam kasus Silva',ANT+'5931641/cek-fakta-majelis-hakim-jatuhkan-vonis-mati-kepada-chelsea-dkk-dalam-kasus-silva')])

topic('laliga','La Liga: Barcelona juara paruh musim, Mbappe dua gol saat Real Madrid tekuk Deportivo','world','olahraga','umum',[],
 ['La Liga'],
 'Real Madrid menang 3-0 atas Deportivo lewat dua gol Kylian Mbappe, tetapi Barcelona menutup 2026 sebagai juara paruh musim dengan keunggulan delapan poin.',
 [a(B,'Klasemen La Liga: Barcelona Tutup 2026 Jadi Juara Paruh Musim, Real Madrid Tertinggal 8 Poin','https://bola.bisnis.com/read/20261221/394/2031151/klasemen-la-liga-barcelona-tutup-2026-jadi-juara-paruh-musim-real-madrid-tertinggal-8-poin'),
  a(AJ,'Real Madrid down Deportivo 3-0 as Mbappe scores twice, Atletico win','https://www.aljazeera.com/sports/2026/12/21/real-madrid-down-deportivo-3-0-as-mbappe-scores-twice-atletico-win')])

# Tambahan artikel lintas topik: Kapolri menyinggung kasus Enji (judul jelas membahas keduanya)
for t in T_:
    if t['id']=='kapolri': t['articles'] += [kd_enji_kapolri, tmp_enji_kapolri]

radar = [
 {"o":"Antara","t":"Menteri ESDM upayakan pemulihan DBH migas Papua Barat Rp2,6 triliun","u":"https://www.antaranews.com/berita/5931632/menteri-esdm-upayakan-pemulihan-dbh-migas-papua-barat-rp26-triliun"},
 {"o":"Bisnis Indonesia","t":"PGN Mulai Injeksi Biomethane di Sumsel, Buka Peluang Bisnis Gas Terbarukan","u":"https://sumatra.bisnis.com/read/20261221/533/2031154/pgn-mulai-injeksi-biomethane-di-sumsel-buka-peluang-bisnis-gas-terbarukan"},
 {"o":"Liputan6","t":"Modus Penyalahgunaan 2 Ton Solar Subsidi di Lampung","u":"https://www.liputan6.com/regional/read/8358102/modus-penyalahgunaan-2-ton-solar-subsidi-di-lampung"},
 {"o":"Kontan","t":"Overburden BUMA Naik 60%, Target Produksi Tambang Diproyeksi 187 Juta BCM di 2027","u":"https://investasi.kontan.co.id/news/overburden-buma-naik-60-target-produksi-tambang-diproyeksi-187-juta-bcm-di-2027"},
 {"o":"Bloomberg","t":"US Refineries Set for $26 Million Federal Funding to Boost Fuel Production","u":"https://www.bloomberg.com/news/articles/2026-12-21/us-moves-to-boost-refining-by-40-000-barrels-per-day-amid-crunch"},
]

outlets = old['outlets']
FETCH = 'Halaman indeks/terpopuler tidak dapat dibuka pada run otomatis ini (izin pengambilan halaman tidak dijawab); diganti dua pencarian khusus situs per tanggal 21 Des tanpa kata kunci topik ("berita 21 Desember 2026" dan "Senin (21/12/2026)")'
SRCH = 'Dua pencarian khusus situs per tanggal 21 Des tanpa kata kunci topik ("berita 21 Desember 2026" dan "Senin (21/12/2026)")'
vias = {k:(FETCH, False, False) for k in ['antara','cnbc','liputan6','katadata','republika']}
vias.update({
 'detik':(FETCH+'; ditambah satu pencarian gabungan "Selasa (22/12/2026)" untuk dini hari 22 Des (bersama Antara, Kompas, CNN Indonesia, Liputan6, Kumparan)',False,False),
 'cnn':(FETCH+'; ditambah pencarian gabungan "Selasa (22/12/2026)"',False,False),
 'kumparan':(FETCH+'; ditambah pencarian gabungan "Selasa (22/12/2026)"',False,False),
 'kompas':(SRCH+'; ditambah pencarian gabungan "Selasa (22/12/2026)"',False,False),
 'tempo':(SRCH,False,False),
 'tirto':(SRCH+'; satu hasil berupa halaman jadwal salat diabaikan',False,False),
 'kontan':(SRCH+'; pencarian data pasar terpisah hanya dipakai untuk metrik',False,False),
 'bisnis':(SRCH+'; URL bertanggal 20261221',False,False),
 'aljazeera':('Halaman News tidak dapat dibuka; diganti dua pencarian khusus situs per tanggal 21 dan 22 Des (hanya URL bertanggal 2026/12/21 yang dipakai)',False,False),
 'bloomberg':('Halaman Asia tidak dapat dibuka; diganti satu pencarian khusus situs per tanggal 21 Des (URL bertanggal 2026-12-21)',False,False),
 'nikkei':('Satu pencarian khusus situs per tanggal 21 Des; judul tanpa tanggal di URL',False,False),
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
 {"label":"Rupiah spot","value":"Rp18.402","unit":"/US$","change":"+0,06%","dir":"up","note":"Penutupan Senin 21 Des; rupiah berbalik menguat setelah sempat melemah ke Rp18.422 di tengah hari (Kontan, CNN Indonesia)","src":"https://investasi.kontan.co.id/news/rupiah-balik-arah-dan-ditutup-menguat-ke-rp-18402-per-dolar-as-hari-ini-2112"},
 {"label":"IHSG","value":"5.191,83","unit":"","change":"+0,01%","dir":"up","note":"Penutupan Senin 21 Des; dibuka menguat ke 5.198 lalu bergerak terbatas, saham teknologi turun 2,29% (CNBC Indonesia, Katadata)","src":"https://www.cnbcindonesia.com/market/20261221155355-17-796053/ihsg-ditutup-menguat-tipis-001-ke-level-519183"},
 {"label":"Brent","value":"±US$90","unit":"/barel","change":"naik","dir":"up","note":"Kontan melaporkan Brent menembus US$90 per barel pada perdagangan Senin 21 Des (naik dari ±US$89,5 pada Jumat) karena risiko pasokan dan konflik Timur Tengah; angka penutupan persis belum terbaca karena halaman berita tidak bisa dibuka pada run ini","src":"https://internasional.kontan.co.id/news/harga-minyak-brent-tembus-us-90-per-barel-senin-2112-ini-pemicunya"},
 {"label":"BI-Rate","value":"6,25%","unit":"","change":"+25 bps","dir":"up","note":"Hasil RDG BI 16 Des (naik dari 6,00%); tidak ada RDG dalam jendela ini. Bisnis Indonesia (21 Des) masih menulis BI-Rate 6,25%","src":"https://finansial.bisnis.com/read/20261221/90/2031147/bi-rate-naik-jadi-625-simak-jurus-bni-bbni-jaga-pertumbuhan-kredit"},
]
# judul dibaca: 16 pencarian per tanggal putaran 1 + 13 pencarian putaran 2 + 2 pencarian tambahan (gabungan "Selasa (22/12/2026)", Al Jazeera 22 Des); masing-masing 10 judul
headlinesRead = 16*10 + 13*10 + 2*10
stats={"headlinesRead":headlinesRead,"articles":len(allu),"outletsUsed":sum(1 for o in outlets.values() if not o.get('failed')),
 "outletsPlanned":len(outlets),"outletsFailed":[o['name'] for o in outlets.values() if o.get('failed')],"topics":len(nodes),"links":len(links),"dropped":[]}

new=dict(old)
new.update({
 "updated":"2026-12-22T06:15:00+07:00",
 "updatedLabel":"Selasa, 22 Desember 2026 · 06.15 WIB",
 "window":"Jendela berita: 21 Des 2026 00.00 – 22 Des 2026 05.30 WIB",
 "cutoff":{"start":"2026-12-21T00:00:00+07:00","end":"2026-12-22T05:30:00+07:00","researched":"22 Desember 2026, 05.23–06.15 WIB"},
 "metrics":metrics,"nodes":nodes,"links":links,"radar":radar,"stats":stats,"outlets":outlets,"popularLists":popularLists,
 "method":old['method'],
 "headline":sys.argv[3] if len(sys.argv)>3 else old['headline'],
 "dek":old['dek'],
})
json.dump(new,open(OUT,'w'),ensure_ascii=False,indent=1)
for n in nodes: print(n['id'],n['nOutlets'],n['nArticles'],n['nPopular'],n['score']['total'],n['w'])
print(stats); print(links)
