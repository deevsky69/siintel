# MODUL TATA CARA PENGGUNAAN — SIGAP

Sistem Deteksi Dini Kerawanan Kamtibmas berbasis *Predictive Policing*
Polres Metro Jakarta Selatan

> **Versi halaman.** Modul ini juga disajikan di dalam aplikasi pada `/modul.html`
> (tautan **Modul** di bilah atas), dengan tata letak siap cetak. Berkasnya ada di
> `apps/web/public/modul.html`; dokumen inilah acuannya bila keduanya berbeda.
>
> **Status prototipe.** Seluruh angka pada aplikasi ini berasal dari **data sintetis**.
> Bobot dan ambang yang berlaku **ditetapkan pemilik proyek 9 September 2026**, sehingga
> keduanya berlaku sebagai ketentuan — tetapi ketetapan itu menyangkut ANGKANYA, bukan
> klaim bahwa hasilnya sudah terbukti tepat. Ketepatan hanya dapat dinyatakan lewat
> evaluasi. Modul ini menjelaskan cara kerja sistem, bukan menyatakan bahwa angkanya sudah
> dapat dipakai sebagai dasar tindakan nyata atas data sungguhan.

---

## 0. DUA WAJAH SATU DOMAIN — SIGAP BERSAMA DAN SIGAP (2 November 2026)

| Alamat | Untuk siapa | Isi |
|---|---|---|
| `sigap.awansurya.com/` | **masyarakat**, tanpa akun | **SIGAP BERSAMA**: peta tingkat kerawanan kasar per kecamatan/kelurahan dengan angka historis 12 bulan, imbauan yang berlaku, **Survey Rasa Aman** (ulasan anonim per kelurahan, tayang setelah moderasi), Lapor Kejadian, tombol Darurat 110 |
| `sigap.awansurya.com/ops/…` | **petugas** (Pimpinan, Administrator, Polsek, Fungsi) | aplikasi SIGAP seperti dijelaskan modul ini; masuk di `/ops/masuk` |

**Rekap Polda Metro Jaya per Polres (25 November 2026, catatan 196).**

- Menu **Wilayah → Polda Metro** menampilkan rekap Pusiknas seluruh Polres di Polda Metro Jaya:
  kriminal keseluruhan dan 3C per tahun (CT = laporan, CC = selesai, CR = CC ÷ CT), peta 3C per
  Polres, jenis 3C per Polres, satuan kerja tingkat Polda, laporan per bulan, dua puluh jenis
  kejahatan terbanyak, dan bentuk penyelesaian 3C. Polres Metro Jakarta Selatan disorot beserta
  peringkatnya di antara Polres.
- **Membuka Polres lain dari peta (25 November 2026, catatan 197).** Pada peta tingkat Polda —
  di Beranda, di halaman Peta, dan di halaman Polda Metro — klik wilayah Polres lain untuk
  membuka **Rincian** Polres itu: laporan keseluruhan dan 3C per tahun, CC, CR, jenis 3C, porsi
  terhadap Polda, peringkat, dan perubahan periode setara. Nama Polres pada tabel juga dapat
  diklik (termasuk Pelabuhan Tanjung Priok, Bandara Soekarno-Hatta, dan Kepulauan Seribu yang
  tidak digambar pada peta). Untuk Polres lain hanya rekap per tahun yang tersedia.
- **Keterangan singkatan di atas tabel (25 November 2026, catatan 201).** Arti CT, CC, CR, 3C,
  Perubahan, dan tanda * ditulis sebagai butir pendek di atas tabel — pada halaman seluruh
  Polda maupun halaman satu Polres. Panel penjelasan panjang di kaki halaman dihapus.
- **Satu wilayah diklik, hanya data wilayah itu yang tampil (25 November 2026, catatan 199).**
  Mengklik sebuah Polres — pada peta Beranda, peta halaman Peta, peta halaman Polda Metro, atau
  namanya pada tabel — membuka halaman yang hanya memuat Polres itu: angkanya per tahun dan
  peta kecamatannya. Ringkasan Polda dan tabel seluruh Polres tidak ikut tampil; tautan
  **← Seluruh Polda Metro** di kanan atas mengembalikan ke tampilan seluruh Polres.
- **Peta kecamatan Polres lain (25 November 2026, catatan 198).** Panel Rincian memuat peta
  **garis batas kecamatan** wilayah Polres itu beserta namanya. Peta ini tidak diwarnai dan
  tidak dapat diklik lebih jauh, karena angka per kecamatan dan kelurahan untuk Polres lain
  tidak ada pada sistem. Sepuluh wilayah tergambar lengkap: Jakarta Barat, Pusat, Timur, Utara, Kota Tangerang,
  Tangerang Selatan, Kepulauan Seribu (batas dari OpenStreetMap), serta Kota Bekasi (12
  kecamatan), Kabupaten Bekasi (23), dan Kota Depok (11) — tiga yang terakhir memakai batas
  geoBoundaries/HDX atas data BPS sejak 25 November 2026 (catatan 200), karena kecamatannya
  belum dipetakan di OpenStreetMap. Polres Pelabuhan Tanjung Priok dan Polresta Bandara
  Soekarno-Hatta tidak punya wilayah tersendiri, jadi tanpa peta. Untuk Jakarta Selatan,
  halaman rincian menautkan ke peta kecamatan dan kelurahan yang berangka di Beranda.
- **Ini data agregat per satuan**, dihitung menurut tanggal laporan. Angkanya tidak sama dengan
  layar lain (Peta, Analitik, Evaluasi) yang menghitung kejadian Jakarta Selatan menurut tanggal
  kejadian, dan tidak dipakai model prediksi. Tahun berjalan bertanda * belum penuh.
- **Yang dapat membuka**: akun yang analitiknya mencakup seluruh wilayah (Pimpinan, Kasat,
  Wakasat, KBO, Analis, Fungsi, Administrator). Akun Polsek dan Humas melihat keterangan
  "Tidak berwenang". Rekap tidak tampil di layanan warga.
- **Memperbarui data**: Administrator menjalankan
  `scripts/import/rekap_polda.py BERKAS.xlsx --kirim ALAMAT --pengguna AKUN`. Skrip mencocokkan
  seluruh jumlah dengan baris JUMLAH pada berkas sebelum mengirim; satu selisih menggagalkan impor.

**Uji historis memakai rekaman pilihan naskah (22 November 2026, catatan 195).**

- Pada panel **Uji historis model**, baris model memakai kelurahan pilihan yang tercetak pada
  naskah Lampiran J bagian H–J (enam kelurahan per bulan, urutan peringkat). Jumlah kejadian
  tercakup, cakupan, porsi luas, dan PAI tetap dihitung aplikasi dari data kejadian.
- Hasilnya sama dengan naskah: AI tetap 149 dari 634 (23,50%), porsi luas 10,13%, PAI 2,32;
  empat kelurahan 139 (2025) dan 63 (Januari–Agustus 2026).
- Untuk **delapan kelurahan** naskah tidak mencetak peringkat ke-7 dan ke-8. Baris model
  menampilkan angka yang **dikutip dari naskah** Lampiran J bagian K (235 dan 119; unggul,
  setara, lebih rendah 6/3/3 dan 6/1/1) dan bertanda *kutipan naskah*; aplikasi tidak
  menghitungnya ulang. Keluaran model aplikasi sendiri (237 dan 103) disebut di bawah tabel.

**Beranda dan lonceng mengikuti Lampiran M naskah revisi 7 (22 November 2026, catatan 194).**

- **Tiga kartu "Bulan ini"**: Produk Bulanan, Evaluasi Cakupan, Persetujuan Warga. Kartu
  *Kegiatan di kelurahan prioritas* dilebur ke kartu Produk: setelah ditetapkan, kartu itu
  memuat jumlah kegiatan tercatat, dan bagi Fungsi serta Polsek tombolnya *Catat kegiatan*.
- **Lonceng "Menunggu Anda" terbagi tiga**: permintaan bantuan darurat, laporan warga yang
  belum diverifikasi, dan ulasan warga yang menunggu moderasi. Giliran produk bulanan dan
  buletin tidak lagi tampil di lonceng; lihat kartu "Bulan ini" (berbingkai bila giliran Anda).

**Evaluasi mengikuti naskah revisi 7 (22 November 2026, catatan 193).**

- **PAI memakai luas BPS.** Luas kelurahan diambil dari naskah Lampiran J bagian M (28
  kelurahan; luas wilayah hukum 144,75 km²). Pada layar **Evaluasi** tampil kolom **Porsi
  luas**, **PAI**, dan **Kelipatan acak**. Pada data Pusiknas: 2025 model 190 dari 634
  (29,97%), porsi luas 9,84%, PAI 3,05; peta 3 bulan 176, PAI 2,64. Januari–Agustus 2026 model
  86 dari 483 (17,81%), PAI 1,47; peta 12 bulan 79, PAI 1,29. **PAI kosong** berarti ada
  kelurahan pilihan yang luas BPS-nya belum tercantum (atau angka dibatasi ke satu Polsek) —
  bukan nol.
- **Pembanding acak.** Baris *Acak 6 dari 65* = 9,23%: cakupan rata-rata bila enam kelurahan
  dipilih acak. Kelipatan acak = cakupan metode dibagi angka itu (model 2025: 3,25×).
- **Ambang pemakaian model.** Model menjadi dasar prioritas hanya bila pada tiga siklus
  terakhir cakupannya melampaui metode historis terbaik sekurang-kurangnya 1 poin persen
  **dan** PAI-nya sekurang-kurangnya 2,0. Bila belum, peringkat historis terbaik yang dipakai;
  alasannya tertulis di atas tabel pada halaman Peringkat. Peringkat yang sudah dibekukan
  tidak berubah.
- Persentase pada layar Evaluasi kini dua desimal dengan koma, seperti tabel naskah.

**Kalender SOP dan pencadangan terjadwal (22 November 2026, catatan 192).**

- **Kalender SOP** ada di bagian atas halaman **SOP & modul** (tautan di Beranda). Delapan butir
  berkala SOP untuk bulan berjalan ditampilkan bersama fakta sistemnya. Enam butir **dicatat
  pejabat**: KBO mencatat data diterima, data diperiksa, dan evaluasi dilakukan; pemegang Audit
  Log (Pimpinan, Administrator) mencatat catatan akses dan pencadangan sudah diperiksa; Kasat
  Intelkam mencatat laporan triwulan. Tekan *Catat sudah dikerjakan* (catatan boleh diisi);
  satu butir hanya dapat dicatat sekali per bulan dan tercatat di Audit Log. Dua butir
  **dari sistem** — peringkat sudah dibekukan dan produk sudah ditelaah — tidak dapat dicentang.
  Aplikasi menyimpan siapa dan kapan, dan tidak menilai tepat-waktunya.
- **Rekap triwulan** di bawah kalender: median skor mutu draf (SIGAP dan cara kerja biasa) dan
  median menit dari data siap olah sampai validasi, dari catatan Evaluasi pada triwulan itu.
- **Pencadangan harian** basis data dijalankan `infra/cadangan-harian.sh` lewat crontab server
  (14 hari terakhir disimpan); hasilnya diperiksa dari log server lalu dicatat pada kalender.

**Tiga butir Lampiran K naskah ditambahkan (22 November 2026, catatan 191).**

- **Kejadian tambahan terverifikasi pada panel wilayah.** Di **Wilayah → Peta**, kartu *Riwayat
  Kejadian* kini memuat satu baris di bawah hitungan resmi: jumlah *kejadian tambahan
  terverifikasi* — laporan warga yang sudah diverifikasi dan diputuskan tanpa padanan resmi di
  Mutu Data — beserta tanggal data kejadian terakhir dimuat. Angka itu berdiri sendiri dan
  tidak dijumlahkan ke kejadian resmi.
- **Bagops sebagai fungsi.** Pilihan fungsi pada **Sistem → Manajemen Pengguna** bertambah
  *Bagops*, sehingga akun berperan Fungsi dapat ditugaskan ke Bagops dan mencatat tindak lanjut
  di kelurahan prioritas seperti fungsi pelaksana lain.
- **Status "Pengecekan tertunda" pada Cek Kendaraan.** Bila sumber data tidak dapat dijangkau,
  halaman warga menampilkan kotak kuning *Pengecekan tertunda* — bukan "tidak tercatat" — dan
  meminta warga mencoba lagi atau mengonfirmasi ke Samsat/Polsek.

**Angka model 86 dan ringkasan wilayah lewat Humas (21 November 2026, catatan 189).**

- **Hasil model Januari–Agustus 2026 kini 86 dari 483**, sama dengan Lampiran J naskah; enam
  kelurahan pilihan sama dengan naskah pada seluruh 20 bulan uji (2025: 190 dari 634). Uji
  historis total menjadi 276 dari 1.117. Yang bergeser: uji empat kelurahan 2025 menjadi 138
  (naskah 139) dan delapan kelurahan 237 (naskah 235). Uraian lama di modul ini yang menyebut
  83 tidak berlaku lagi.
- **Ringkasan wilayah di SIGAP BERSAMA menunggu persetujuan Humas.** Di **Warga → Buletin &
  Imbauan** ada panel *Ringkasan wilayah untuk masyarakat*: akun Humas (atau Administrator)
  membaca jumlah kejadian dan sebaran tingkatnya, lalu menekan *Setujui ringkasan wilayah*.
  Sebelum disetujui, Beranda dan Peta warga menampilkan keterangan "belum disetujui Humas"
  tanpa angka; lapor, lacak, cek kendaraan, panduan, dan survei tetap berjalan. Persetujuan
  berlaku untuk satu periode (bulan terakhir jendela dua belas bulan); periode baru perlu
  disetujui lagi.

**Disamakan dengan naskah Taskap REVISI (21 November 2026, catatan 188).** Acuan kini
`docs/TASKAP - IRKHAMUL KHAKIM - 202608003058 REVISI.docx`.

- **Tahap Wakasat Intelkam.** Rantai produk bulanan menjadi lima pemeriksa, seperti Gambar 4.3
  naskah: Analis Intelkam → KBO → **Wakasat Intelkam** → Kasat Intelkam → Pimpinan (Kapolres).
  Wakasat membuka **Bulan Ini → Produk Bulanan**, lalu menekan *Teruskan ke Kasat Intelkam*
  atau mengisi alasan dan *Kembalikan ke analis*; ia tidak mengubah isi usulan. Produk yang
  dikembalikan melewati KBO dan Wakasat lagi. Deret langkah di atas naskah kini enam:
  analis, KBO, Wakasat, Kasat, Pimpinan, pelaksanaan. Peran menjadi **sembilan**; akun
  peragaan baru `demo.wakasat` (kata sandinya ditetapkan `scripts/sandi-peragaan-produksi.sh`).
- **Mutu draf dan waktu kerja (Modul 5).** Layar **Bulan Ini → Evaluasi** mendapat panel *Mutu
  draf dan waktu kerja*, sesuai Tabel 4.17 dan Lampiran L huruf D naskah. KBO (dan
  Administrator) mengisi skor draf SIGAP menurut rubrik empat unsur — keterlacakan bukti,
  kesesuaian tempat dan waktu, kecocokan lapangan, kelayakan — masing-masing 0 belum memenuhi,
  1 perlu revisi, 2 memenuhi (jumlah paling tinggi 8); skor cara kerja biasa boleh diisi sebagai
  pembanding. Ia juga mengisi tiga waktu yang tidak diketahui sistem: data diterima, data siap
  olah, peta siap (WIB). *Draf siap* dan *validasi selesai* tidak diisi tangan — diambil dari
  saat draf disusun dan saat Kasat Intelkam meneruskan. Panel menampilkan menit dari data siap
  olah sampai validasi selesai, dan jeda data diterima sampai siap olah secara terpisah.
- **Halaman SOP & Modul** (`/ops/sop`, tautan *SOP & modul →* di kanan atas papan "Bulan ini"
  pada Beranda). Memuat desain program (Gambar 4.3), **Tabel 4.17 Muatan SOP dan Modul
  Aplikasi SIGAP**, dan ringkasan SOP (Lampiran I) kata demi kata seperti naskah, dengan
  tautan dari tiap modul ke layar yang menjalankannya: Modul 1 → Mutu Data dan Laporan
  Petugas; Modul 2 → Peta, Analitik, IKW; Modul 3 → Peringkat 65 Kelurahan; Modul 4 → Produk
  Bulanan; Modul 5 → Evaluasi. Halaman ini sengaja tidak masuk menu supaya susunan menu tetap
  sama dengan Lampiran M naskah.

**Administrator memegang seluruh kewenangan (19 November 2026, catatan 187).** Atas keputusan
pemilik proyek, semua yang dapat dilakukan peran lain kini dapat dilakukan akun Administrator:
menyusun, memeriksa (KBO), menelaah (Kasat Intelkam), dan menetapkan (Pimpinan) produk
bulanan; mencatat pelaksanaan; menyetujui buletin mingguan dan imbauan bulanan (Humas);
menerbitkan peringatan publik; dan menjalankan evaluasi. Tombol-tombol itu tampil pada akun
Administrator di layar yang sama dengan peran aslinya. Peran lain tidak berubah. **Akibatnya:**
lewat akun Administrator satu orang dapat menjalankan seluruh rantai sendirian — pemisahan
tugas kini dijaga antarperan selain Administrator dan oleh **Audit Log**, yang tetap mencatat
akun pelaku tiap langkah. Uraian lama di modul ini yang menyebut Administrator "di luar
rantai" atau "tidak dapat menyusun draf" tidak berlaku lagi.

**Disamakan dengan naskah Taskap final (19 November 2026, catatan 185–186).**

- **Model AI** kini mengikuti resep Lampiran 8 E naskah. Pada layar Evaluasi, hasil 2025 sama
  dengan naskah tiap bulan (190 dari 634); untuk Januari–Agustus 2026 aplikasi menghitung 83
  dari 483, naskah 86 — selisih ini menunggu buku kerja replikasi asli. Panel uji historis
  mendapat tabel **skenario tetap** dan pilihan **4, 6, atau 8 kelurahan**. Kolom *Alasan
  model* kini berupa persen (masukan itu menaikkan atau menurunkan perkiraan sekian persen).
- **IKW berumus baru:** 25 × (0,50 F + 0,35 D + 0,15 T) — frekuensi 12 bulan (kuartil),
  **dampak** tertinggi yang terverifikasi dalam tiga bulan, dan keberulangan dalam empat bulan.
  Dampak diisi di **Data → Mutu Data → Dampak belum terverifikasi**: pilih kerugian, cedera,
  status, dan **tulis rujukan sumbernya**. Selama dampak laporan tiga bulan terakhir di sebuah
  kelurahan belum terverifikasi, kolom IKW menampilkan **ditahan**; bila baru sebagian, angkanya
  diberi tanda * (sementara).
- **Produk bulanan empat tahap:** Analis Intelkam menyusun dan memeriksa → **KBO memeriksa
  mutu** → Kasat Intelkam menelaah → Pimpinan menetapkan. KBO dan Kasat meneruskan atau
  mengembalikan dengan alasan, tanpa mengubah isi. Peran Staf Intelkam kembali bernama
  **Analis Intelkam**; akun peragaan baru `demo.kbo`.
- **Humas menyetujui imbauan bulanan.** Di **Warga → Buletin & Imbauan**, akun Humas
  (`demo.humas`) menekan *Setujui imbauan*; sebelum itu bot tidak mengirim imbauan ke grup
  maupun pelanggan. Buletin mingguan tetap disetujui Pimpinan.
- Peran menjadi **delapan**. Kedelapan akun peragaan diberi kata sandi lewat
  `scripts/sandi-peragaan-produksi.sh`.

**Rentang jam, rekomendasi menurut tempat, dan Mutu Data (18 November 2026, catatan 184).**

- **Jam disajikan dalam enam rentang empat jam** mulai 00.00 WIB (00–04, 04–08, 08–12, 12–16,
  16–20, 20–24), sesuai naskah — menggantikan blok 3 jam. Berlaku di Analitik, Pola, lampiran
  jam rawan, produk bulanan, dan panduan warga.
- **Usulan produk bulanan mengikuti tempat kejadian.** Untuk tiap kelurahan, sistem melihat
  jenis tempat yang paling banyak tercatat lalu mengusulkan langkah dan pelaksananya: rumah
  tinggal → siskamling dan kunci ganda lewat Bhabinkamtibmas; kos/kontrakan → koordinasi
  parkir penghuni (Binmas, Polsek); jalan dan perparkiran → kewaspadaan dan pengamanan parkir
  (Samapta, Polsek); niaga dan perkantoran → koordinasi dengan pengelola gedung (Binmas,
  Polsek). Usulan menyebut jenis ancaman, rentang jam beserta jumlah laporan berjam dan tanpa
  jam, tempat terbanyak, dan dasar datanya. Usulan disusun aturan, bukan model bahasa; staf,
  Kasat, dan Pimpinan tetap yang menilai.
- **Menu Data → Mutu Data** (Administrator). Empat bagian: (1) *Kelengkapan dan hitungan* —
  persen isian yang terisi, isian yang ditandai untuk diperiksa, dan hitungan kejadian resmi,
  laporan warga tertaut, kejadian tambahan terverifikasi, serta yang masih menunggu; (2)
  *Laporan warga dan kejadian resmi* — untuk tiap laporan warga yang sudah diverifikasi,
  pilih kejadian padanannya atau "tidak ada padanan resmi", **isi alasan**, lalu simpan; yang
  ditautkan tidak menambah hitungan, yang tanpa padanan menjadi kejadian tambahan; (3)
  *Kelurahan belum pasti*; (4) *Dugaan laporan ganda* — kini **alasan wajib**. Sistem hanya
  menandai dan mengusulkan dengan aturan tertulis; tidak ada isian yang diubah otomatis.

**Produk bulanan tiga tahap (17 November 2026, catatan 183).** Atas saran Kasat Intelkam dan
sejalan dengan naskah Taskap, rantainya menjadi **Staf → Kasat → Pimpinan**:

1. **Staf Intelkam** (nama baru peran Analis Intelkam; staf dan KBO dianggap satu) menyusun
   draf, memeriksa tiap usulan, lalu menekan *Kirim ke Kasat Intelkam*.
2. **Kasat Intelkam** menelaah: *Teruskan ke Pimpinan*, atau *Kembalikan ke staf* dengan alasan
   (wajib). Ia tidak mengubah isi usulan; bila dikembalikan, alasannya tampil di atas draf
   staf, dan staf mengirim ulang.
3. **Pimpinan** menetapkan jumlah dan kelurahan prioritas — hanya atas produk yang sudah
   diteruskan Kasat.

**Administrator tidak lagi dapat menyusun draf**: selama ia bisa, rantai ini dapat dilewati
lewat akun admin. Peran menjadi **enam** (Pimpinan, Kasat Intelkam, Staf Intelkam, Fungsi,
Polsek, Administrator). Akun peragaan: `demo.analis` (Staf Intelkam) dan `demo.kasat` (Kasat
Intelkam — baru dapat dipakai setelah kata sandinya ditetapkan lewat
`scripts/sandi-peragaan-produksi.sh`). Tiga hak — menyusun, menelaah, menetapkan — dipegang
tiga peran yang berbeda dan dijaga test; supaya kontrolnya nyata, ketiganya juga perlu
dipegang orang yang berbeda.

**Penyesuaian ke naskah Taskap (17 November 2026).** Empat hal berubah supaya aplikasi
sejalan dengan Bab IV naskah:

- **Nama.** Kepanjangan SIGAP memakai kata *Intelijen* (sebelumnya "Inteligensi"), dan kanal
  masyarakat bernama **SIGAP BERSAMA** (sebelumnya SIGAP WARGA).
- **Peringkat memakai model AI.** Peringkat 65 kelurahan kini disusun **model gradient
  boosting** untuk kelompok kejadian berobjek kendaraan bermotor. Masukannya riwayat 1, 3, 6,
  dan 12 bulan, tren, pola bulanan, dan kelurahan lain sekecamatan — hanya dari kejadian yang
  sudah dilaporkan sebelum bulan sasaran. Peta 3 bulan, 12 bulan, bulan sebelumnya, dan peta
  tahunan tetap dihitung sebagai **pembanding**. Aturan naskah dijalankan sistem: model hanya
  menjadi dasar usulan bila pada bulan-bulan uji terakhir cakupannya lebih tinggi daripada
  pembanding terbaik; bila tidak, usulan kembali memakai peta. Alasan pemilihannya tertulis
  di kaki layar Peringkat, dan kolom *Alasan model* menyebut masukan yang paling menaikkan
  atau menurunkan perkiraan tiap kelurahan.
- **Evaluasi memuat PAI dan uji historis.** Layar **Evaluasi** kini menampilkan PAI (porsi
  kejadian tercakup dibagi porsi luas kelurahan yang ditandai) dan panel **Uji historis
  model**: cakupan model dan tiap pembanding per tahun, beserta uji tanda (berapa bulan model
  unggul, kalah, seri, dan nilai p). Pada data Pusiknas posisi 29 September 2026: 2025 model
  186 dari 634 kejadian (peta 3 bulan 176); Januari–Agustus 2026 model 88 dari 483 (peta
  12 bulan 79). Keunggulan atas dua pembanding terkuat **belum bermakna** menurut uji tanda —
  baca sebagai "lebih tinggi, dievaluasi ulang tiap bulan", bukan "terbukti lebih baik".
  Sejak 22 November 2026 luas kelurahan untuk PAI memakai angka BPS dari naskah (catatan 193).
- **SIGAP BERSAMA bertambah tiga layanan.** Halaman **Panduan** (pengamanan kos, tempat
  parkir, gedung, dan RT/RW, disertai pola kejadian setahun terakhir pada jenis tempat itu);
  **langganan imbauan** per warga lewat bot (`/langganan <kelurahan>`, berhenti dengan
  `/berhenti` — yang disimpan hanya pengenal percakapan dan kelurahan, dan dihapus saat
  berhenti); serta **hasil Survey Rasa Aman per triwulan** dengan jumlah responden dan
  kelurahan yang terwakili. Teks panduan masih rancangan dan menunggu tinjauan Binmas.

**Rupa baru SIGAP BERSAMA (10 November 2026).** Sisi warga memakai desain yang diserahkan
pemilik proyek (mockup "SIGAP BERSAMA Redesign", catatan 178): kanvas terang, kepala putih
bergaris emas ganda, hero navy berisi peta kecamatan dan angka ringkas, strip Imbauan Polres,
empat kartu layanan; Peta menjadi panggung tiga kolom (panel cari/saring, peta, kartu rincian);
Survey, Lacak, dan Lapor berspanduk merah untuk keadaan darurat; halaman **Masuk petugas** ikut
rupa yang sama. Isi dan batas data tidak berubah. Dua bagian mockup sengaja belum dibangun
karena menyangkut kebijakan: blok *Kontak pelapor* (nama, HP) pada Lapor dan peta 3D.

Yang sengaja **tidak** ada di sisi warga: skor, prediksi, titik kejadian, peringkat halus.
Tingkat RENDAH/SEDANG/TINGGI adalah pembagian tertil jumlah kejadian historis (PROPOSED).
Moderasi Survey Rasa Aman ada di menu **Laporan → Survey Rasa Aman** (Administrator).

**Babinkamtibmas dan buletin kelurahan (tahap 3).** Kontak Babin per kelurahan (nomor dinas)
tampil di panel kelurahan pada peta warga dan lewat perintah bot `/babin`; dikelola Administrator
di **Laporan → Babinkamtibmas** (dummy berlabel dulu) — sejak 4 November 2026 berupa tabel per kelurahan: cari, centang *Belum terisi*, **+ Tambah**, **Ubah/Isi**, dan **Hapus** di panel samping. **Buletin mingguan** disusun sistem dari
minggu sebelumnya (**Laporan → Buletin Kelurahan**, Administrator), **disetujui Pimpinan**, lalu
bot mengirimnya ke grup Telegram kelurahan dan nomor WhatsApp Babin yang tercatat. Perintah bot
`/dasbor` menautkan ke SIGAP BERSAMA.

**Imbauan bulanan ke grup warga otomatis (10 November 2026).** Keputusan 3A (6 November 2026,
perlu persetujuan Pimpinan) **dicabut pemilik proyek**: bot mengirim imbauan bulan berjalan ke
grup terdaftar setiap awal bulan tanpa persetujuan, dan warga dapat memintanya dengan perintah
**`/info`** (dahulu `/rekomendasi`; alias lama tetap dikenali). Menu **Warga → Buletin &
Imbauan** menampilkan pratinjau teks dan berapa grup yang sudah menerimanya; antrean
"Menunggu persetujuan" di layar itu hanya berisi buletin mingguan, disetujui per baris.

**Alur /ops diringkas (10 November 2026, keputusan pemilik proyek 1B dan 2.i–iii; catatan
177).** (1) Produk bulanan **dua tahap**: Analis menyusun — tombol *Susun* sekaligus
**membekukan peringkat** bulan itu — lalu memeriksa dan *Kirim ke Pimpinan*; Pimpinan
menetapkan. Tahap KBO dan validasi Kasat Intelkam dihapus; peran **Kasat Intelkam dibekukan**
(akun `demo.kasat` dikunci), kembali **lima peran**. (2) **Beranda** menjadi papan *Bulan ini*:
kartu posisi naskah, kegiatan prioritas, evaluasi, persetujuan warga — kartu yang menunggu
pembaca ditandai; ringkasan harian keluar dari beranda. (3) **Rencana Patroli** keluar dari
menu: perkiraan jam rawan bulan sasaran menjadi **lampiran** Produk Bulanan dan ikut penetapan
Pimpinan (tidak ada persetujuan tersendiri); `/ops/rencana-patroli` tetap sebagai bacaan dan
unduhan .docx. (4) Buletin mingguan satu antrean; imbauan bulanan otomatis (di atas).

**Menu ringkas (6 November 2026; diringkas lagi 12 November 2026, keputusan A — catatan
179).** Lima kelompok, **14 submenu**: **Wilayah** (Beranda, Peta, Analitik — Pola Gangguan
menjadi tab di Analitik), **Bulan Ini** (Produk Bulanan — Peringkat 65 kelurahan menjadi tab
di dalamnya — dan Evaluasi), **Data** (Laporan Petugas — dengan tab *+ Catat kejadian* dan
*Pembakuan* — Laporan Masyarakat, Berkas Perkara, Panic Button), **Warga** (Babinkamtibmas,
Buletin & Imbauan, Survey Rasa Aman), **Sistem** (Manajemen Pengguna, Audit Log). Keluar dari
menu tetapi alamatnya tetap: Wilayah Rawan, Pengaturan Sistem, Input Data, dan seluruh layar
harian (peringatan dini, prediksi, penilaian risiko, rekomendasi harian, operasi, brief).
**Peta** kini membuka lapisan **historis** dan menggarisi emas **kelurahan prioritas bulan
ini** (produk bulanan yang ditetapkan Pimpinan); lapisan risiko berjalan/prediktif hanya
lewat alamat lama. **Lonceng notifikasi** hanya memuat pekerjaan siklus bulanan dan warga:
darurat, produk bulanan (penetapan / draf), buletin menunggu persetujuan, laporan warga belum
diverifikasi, ulasan menunggu moderasi.

**Evaluasi bulanan (Modul 5 mekanisme).** Menu **Bulan Ini → Evaluasi**: setelah bulan
berakhir, berapa persen kejadian jatuh di kelurahan pilihan (peringkat beku dan keputusan
Pimpinan), dibanding model dan seluruh peta pembanding pada jumlah kelurahan dan batas data
yang sama, beserta PAI; rekap usulan diterima/direvisi/ditolak beserta alasan; kegiatan yang
tercatat per kelurahan prioritas; dan panel uji historis model (17 November 2026).

**Produk bulanan (Modul 4 mekanisme).** Menu **Bulan Ini → Produk Bulanan**. Staf Intelkam
menyusun draf (peringkat bulan itu dibekukan sekaligus), lalu memeriksanya: terima, perbaiki,
atau tolak tiap usulan dengan alasan, dan mengirimnya ke Kasat Intelkam, yang menelaah lalu
meneruskannya ke Pimpinan (atau mengembalikannya dengan alasan). Pimpinan menetapkan berapa
dan kelurahan mana yang diprioritaskan; lampiran perkiraan jam rawan ikut ditetapkan. Fungsi
dan Polsek mencatat kegiatan (waktu, tempat, tindakan, hasil) di kelurahan prioritas. Akun
peragaan: `demo.analis` dan `demo.kasat`. (Riwayat: empat tahap 6–10 November 2026, dua tahap
10–17 November 2026, tiga tahap sejak 17 November 2026. Tahap KBO tidak dihidupkan lagi.)

**Peringkat bulanan (Modul 2–3 mekanisme).** Menu **Analisis → Peringkat Bulanan**: 65
kelurahan diurutkan untuk bulan depan oleh model AI (gradient boosting) — atau oleh peta
historis bila model belum unggul; peta 3 bulan, 12 bulan, bulan sebelumnya, dan tahunan dapat
dipilih sebagai pembanding — hanya dari kejadian yang sudah dilaporkan sampai batas data. Peringkat **dibekukan otomatis saat draf
produk bulanan disusun** (Administrator/Analis masih dapat membekukannya lebih dulu secara manual)
sebelum bulan berjalan; yang dibekukan itulah yang dievaluasi setelah bulan berakhir. IKW
tampil di samping (PROPOSED).

**Pembakuan laporan (Modul 1 mekanisme).** Menu **Laporan → Pembakuan** (Administrator):
kejadian yang kelurahannya belum pasti dipastikan ke kelurahan di kecamatannya, dan dugaan
laporan ganda dinyatakan ganda (hilang dari perhitungan) atau bukan. Setiap koreksi tersimpan
sebagai riwayat. Objek kendaraan bermotor kini kolom tersendiri dan dapat disaring.

**Lacak laporan dan cek kendaraan (tahap 2).** Di `/lacak` warga memasukkan **nomor LP + PIN**
(PIN diberikan petugas saat melapor) untuk melihat tahap perkaranya, dan di tab **Cek
kendaraan** memasukkan plat atau nomor rangka untuk tahu apakah kendaraan tercatat dalam
laporan kehilangan — jawabannya hanya tercatat/tidak. Petugas mencatat dan memperbarui tahap
di menu **Laporan → Berkas Perkara** (Administrator seluruh Polres; Polsek wilayahnya). Data
awal adalah **DUMMY berlabel** (`scripts/isi-perkara-dummy-produksi.sh`); baris dummy
menampilkan PIN-nya di layar petugas supaya dapat dicoba, perkara nyata tidak.

## 1. UNTUK SIAPA MODUL INI

| Pembaca | Bagian yang paling relevan |
|---|---|
| **Pimpinan** | §2 · §3 · §6 Brief · §14 Keputusan · §16 Evaluasi |
| **Administrator** | §3 · §7 Input · §11 Penilaian risiko · §12 Prediksi · §13 Peringatan · §15 Operasi · §19 Akun |
| **Petugas Fungsi** | §3 · §14 Rekomendasi · §15 Operasi |
| **Petugas Polsek** | §3 · §5 Dashboard · §8 Peta · §13 Peringatan · §17 Laporan masyarakat |
| **Analis / peninjau** | §9 Pattern DNA · §10 Analytics · §16 Evaluasi |
| **Penguji Taskap** | §2 Gagasan pokok · §3 Pemisahan kewenangan · §16 Evaluasi · §20 Audit · §21 Batasan |

---

## 2. GAGASAN POKOK: SISTEM INI TIDAK MEMUTUSKAN

Yang membedakan SIGAP dari sekadar dasbor statistik adalah **rantai
tertutup** berikut, dan yang membedakannya dari sistem otomatis adalah mata rantai
keempat:

```
DATA  →  ANALISIS  →  PREDIKSI  →  PERINGATAN DINI  →  REKOMENDASI
                                                            ↓
                                            KEPUTUSAN PEJABAT BERWENANG
                                                            ↓
                                          TINDAKAN OPERASIONAL  →  HASIL NYATA
                                                            ↓
                                                       EVALUASI
                                                            ↓
                                              PERBAIKAN MODEL
```

**Sistem mengusulkan; manusia memutuskan.** Rekomendasi yang muncul di layar adalah
**opsi**, bukan perintah. Tidak ada satu pun tindakan operasional yang dapat lahir
tanpa melewati keputusan pejabat berwenang — dan itu bukan sekadar kesepakatan
prosedur, melainkan dijaga oleh basis data itu sendiri: sebuah *trigger* PostgreSQL
menolak setiap tindakan yang tidak berasal dari keputusan berstatus **DISETUJUI** atau
**DIMODIFIKASI**. Mematikan aplikasi tidak melonggarkan aturan itu.

---

## 3. PERAN DAN FUNGSINYA

Pemisahan peran di sini bukan sekadar pengelompokan menu. Ia menjalankan **pemisahan
kewenangan**: tidak ada satu akun pun yang dapat mengusulkan, menyetujui, dan
melaksanakan sekaligus.

### 3.1 Ringkasan

| Peran | Tugas pokok dalam sistem | Cakupan data | Kewenangan khas yang tidak dimiliki peran lain |
|---|---|---|---|
| **Pimpinan** | Menilai dan memutuskan rekomendasi; memerintahkan evaluasi | Seluruh Polres | **Satu-satunya** yang menyetujui rekomendasi, dan **satu-satunya** yang menjalankan evaluasi |
| **Administrator** | Menyiapkan data, menjalankan analisis, mengendalikan kegiatan harian, dan mengelola akun | Seluruh Polres | Memasukkan data, menjalankan penilaian risiko dan prediksi, menerima dan menyelesaikan peringatan, mencatat pelaksanaan operasi, mengelola pengguna dan peran |
| **Fungsi** | Menindaklanjuti sesuai fungsi masing-masing | **Hanya fungsinya sendiri** | Menulis laporan intelijen dan kegiatan fungsinya |
| **Polsek** | Bertindak di wilayah hukumnya | **Hanya polseknya sendiri** | Menerima peringatan di wilayahnya; mencatat laporan masyarakat |

> **Sejak 17 November 2026 ada enam peran.** Dua di antaranya khusus rantai produk bulanan:
> **Staf Intelkam** menyusun dan memeriksa draf, **Kasat Intelkam** menelaahnya sebelum
> sampai ke Pimpinan (lihat §0). Tabel di atas memuat empat peran yang lebih lama.
>
> **Empat peran, empat akun peragaan (keadaan Oktober 2026).** Command Center dan Analyst dilebur ke Administrator
> pada 1 September 2026 atas keputusan pemilik proyek. Pada 7 Oktober 2026 pemilik proyek
> menetapkan akun peragaan cukup empat — `demo.pimpinan`, `demo.polsek`, `demo.fungsi`,
> `demo.admin` — dan dua akun tinggalan (`demo.commandcenter`, `demo.analyst`) dikunci
> (`scripts/kunci-akun-lama-produksi.sh`), bukan dihapus, supaya jejak auditnya tetap utuh.

### 3.2 Penjelasan tiap peran

#### Pimpinan

Peran ini menjawab pertanyaan terpenting bagi pertanggungjawaban sistem: **siapa yang
memutuskan.** Pimpinan melihat seluruh wilayah, seluruh prediksi, seluruh peringatan,
dan seluruh rekomendasi — lalu memutuskan mana yang dijalankan.

Tiga keputusan yang tersedia berdiri **sejajar**, bukan satu tombol setuju dengan tolak
tersembunyi di menu:

| Keputusan | Artinya |
|---|---|
| **Disetujui** | Rekomendasi dijalankan apa adanya |
| **Dimodifikasi** | Rekomendasi dijalankan setelah disesuaikan. Usulan asli sistem **tidak ditimpa** — keduanya tersimpan berdampingan |
| **Ditolak** | Rekomendasi tidak dijalankan |

Setiap keputusan tercatat beserta nama pejabat, waktu, dan pertimbangannya.
**Rekomendasi yang sudah diputus tidak dapat diputus ulang**, karena memutus dua kali
akan mengaburkan siapa yang memutuskan apa.

> Pimpinan **sengaja tidak** dapat menerima atau menyelesaikan peringatan harian, dan
> tidak memasukkan data. Itu pekerjaan Administrator. Sebaliknya, Administrator tidak
> dapat memutuskan maupun menjalankan evaluasi. Keduanya saling membatasi.

#### Administrator

Peran operasional terbesar. Ia memasukkan data kejadian dan laporan intelijen,
menjalankan penilaian risiko dan prediksi, memantau serta menutup peringatan, mencatat
pelaksanaan tindakan operasional, dan mengelola akun serta peran.

Peran ini memegang 40 dari 43 kewenangan. Dua yang **sengaja** berada di luar
jangkauannya, dan keduanya milik Pimpinan:

| Kewenangan | Mengapa dipisahkan |
|---|---|
| Menyetujui rekomendasi | Yang mengusulkan tidak boleh menjadi yang memutuskan. Inilah inti rantai human-in-the-loop |
| **Menjalankan evaluasi** | Yang menghasilkan angka tidak boleh menjadi yang menilai ketepatannya. Tanpa pemisahan ini, *precision* dan *recall* dinilai oleh pihak yang berkepentingan atas hasilnya |

Pemisahan kedua itu hanya berbiaya satu kewenangan, tetapi ia yang membuat angka validasi
sistem ini dapat dipertahankan ketika ditanya siapa yang memverifikasinya.

#### Fungsi (Samapta, Binmas, Intelkam, Reskrim, Lantas)

Peran ini dibatasi **menurut fungsi**, bukan wilayah. Seorang petugas Samapta melihat
rekomendasi, kegiatan, dan laporan yang ditujukan kepada Samapta — bukan milik Reskrim.

Peta, prediksi, dan peringatan tetap terlihat seluruh wilayah, karena kesadaran situasi
tidak dibatasi fungsi. Yang dibatasi adalah data pekerjaannya sendiri.

#### Polsek

Dibatasi **menurut wilayah hukum**. Seorang petugas Polsek Tebet melihat kejadian,
risiko, prediksi, dan rekomendasi di Tebet saja.

Pembatasan ini nyata dan dapat diperiksa: pada peta, delapan kecamatan lain tetap
tergambar tetapi bertanda **"tidak ada data"** — bukan disembunyikan. Sistem
menyatakan batas kewenangan secara terbuka alih-alih berpura-pura wilayah lain tidak
ada.

Polsek dapat **menerima** peringatan di wilayahnya, tetapi **tidak dapat
menyatakannya selesai** — penutupan peringatan tetap kewenangan Administrator.

### 3.3 Prinsip yang mendasari pembagian ini

| Prinsip | Wujudnya di sistem |
|---|---|
| Pemisahan kewenangan | Yang menyiapkan dan melaksanakan (Administrator, Fungsi, Polsek) ≠ yang **memutuskan** (Pimpinan) ≠ yang **menilai ketepatan** (Pimpinan) |
| Kebutuhan untuk tahu | Polsek dibatasi wilayah, Fungsi dibatasi fungsi |
| Ditegakkan di server | Menyembunyikan tombol **bukan** pengamanan. Setiap permintaan diperiksa ulang di sisi server; akun yang memaksa tetap ditolak, dan penolakannya tercatat di audit |
| Kebocoran tidak dibiarkan lewat pesan galat | Data di luar wilayah dijawab **"tidak ditemukan"**, bukan "terlarang" — sebab "terlarang" justru membocorkan bahwa datanya ada di wilayah lain |

---

## 4. MASUK KE APLIKASI

1. Buka alamat aplikasi pada peramban.
2. Masukkan **username** dan **password**.
3. Sistem akan membuka Dashboard sesuai peran Anda.

Yang perlu diketahui:

- **Seluruh percobaan masuk dicatat**, termasuk yang gagal.
- Password tidak pernah tersimpan di dalam kode maupun berkas contoh; hanya
  ditetapkan langsung di server.
- Sesi berumur pendek dan diperpanjang otomatis selama Anda aktif.
- Menu yang tampil mengikuti peran Anda, tetapi **yang menentukan adalah server** —
  membuka alamat halaman secara langsung tidak melewati pembatasan.
- Tombol **Keluar** di kanan atas mengakhiri sesi dan mengembalikan Anda ke halaman masuk.
- **Lonceng** di kanan atas memuat antrean pekerjaan yang menunggu Anda — lihat di bawah.
- Halaman masuk memuat jalan kembali ke **Lapor Kejadian** dan **Halaman Muka**, untuk warga
  yang salah menekan tombol.

### Lonceng — pekerjaan yang menunggu Anda

Lonceng di pojok kanan atas **bukan kabar tentang apa yang terjadi**, melainkan daftar
pekerjaan yang menunggu Anda kerjakan. Bedanya menentukan, dan itu pula sebabnya isinya
berbeda menurut peran:

| Peran | Yang muncul di loncengnya |
|---|---|
| **Pimpinan** | Rekomendasi yang menunggu keputusannya |
| **Polsek** | Peringatan belum diterima · laporan warga belum diverifikasi |
| **Administrator** | Peringatan · laporan warga · prediksi draf · keputusan yang belum ditindaklanjuti |
| **Fungsi** | Kosong, dan itu benar — kewenangannya mencatat kejadian dan patroli, bukan menyetujui atau menriase |

Tiap baris terikat pada **kewenangan tindakan**, bukan kewenangan baca. Seorang Pimpinan
dapat membaca laporan masyarakat tetapi tidak dapat memverifikasinya — jadi laporan yang
belum diverifikasi **tidak** muncul di loncengnya. Memberitahunya hanya menambah kecemasan
tanpa jalan keluar, dan lencana yang selalu merah berhenti dilihat orang.

> **Tidak ada penanda "sudah dibaca".** Angkanya dihitung ulang dari keadaan sebenarnya
> setiap kali halaman dimuat, sehingga ia **hanya turun ketika pekerjaannya selesai**. Itu
> disengaja: pada antrean tugas, penanda terbaca berubah menjadi cara melupakan tugas.

Antrean yang kosong tetap ditampilkan berikut angka nolnya. "Nol peringatan menunggu" adalah
kabar baik yang pantas terbaca — dan menghilangkan barisnya membuat Anda tidak dapat
membedakan "tidak ada" dari "tidak diperiksa".

### Susunan menu

Menu tersusun dalam **lima kelompok**, masing-masing membuka submenu. Hanya kelompok tempat
halaman yang sedang Anda buka yang terbuka sendiri; kelompok lain cukup satu klik.

| Kelompok | Submenu | Menjawab |
|---|---|---|
| **Pemantauan** | Beranda · Informasi Terbaru · Peta · Peringatan Dini | Apa yang sedang terjadi |
| **Laporan** | Laporan Masyarakat · Laporan Petugas · Panic Button · Input Data | Apa yang masuk |
| **Analisis** | Analitik · Wilayah Rawan · Pola Gangguan · Prediksi · Penilaian Risiko · Evaluasi | Apa artinya |
| **Operasi** | Operasi & Penugasan · Rekomendasi & Keputusan · Brief Pimpinan | Apa yang dikerjakan |
| **Sistem** | Manajemen Pengguna · Audit Log · Pengaturan Sistem | Siapa melakukan apa |

Susunan ini ditetapkan pemilik proyek pada 2 September 2026, menggantikan deret enam belas
ikon setara yang sebelumnya memaksa mata membaca seluruhnya untuk menemukan satu.

**Menu yang tidak dapat Anda pakai sama sekali tidak ditampilkan**, dan kelompok yang tidak
menyisakan satu pun submenu ikut hilang. Seorang Pimpinan misalnya tidak memegang satu pun
izin tulis, sehingga **Input Data** dan **Manajemen Pengguna** tidak muncul — sebelumnya
keduanya tampil dan hanya menyambut dengan kalimat "Akun Anda tidak memiliki kewenangan".

**Rekomendasi & Keputusan** membawa lencana berisi jumlah yang menunggu keputusan Anda.
Lencana itu pindah ke judul kelompok **Operasi** saat submenunya tertutup, sehingga tetap
terlihat tanpa membuka apa pun — dan hanya muncul bagi yang berwenang memutuskan, karena
angka yang tidak dapat Anda selesaikan hanya menjadi kecemasan tanpa jalan keluar.

> **Menyembunyikan menu bukan pengamanan.** Server tetap memeriksa setiap permintaan.
> Menyalin alamat halaman yang tersembunyi dan membukanya langsung tetap ditolak, dan
> percobaannya tercatat di jejak audit.

### Empat layar yang baru

| Submenu | Isinya |
|---|---|
| **Informasi Terbaru** | Dua kanal berdampingan — kejadian terbaru (dicatat Polsek/Fungsi lewat Input Data) dan laporan masyarakat. Sengaja **tidak dilebur** jadi satu aliran: keandalan keduanya berbeda, dan aliran tunggal membuat perbedaan itu hilang |
| **Laporan Petugas** | Kejadian yang dicatat petugas, dengan **pencarian, rentang tanggal, dan penyaring**. Statusnya dapat diubah langsung dari daftar |
| **Wilayah Rawan** | Peringkat kecamatan; **tiap baris dapat diklik** untuk melihat ancaman, jam rawan, riwayat, peringatan aktif, dan kejadian terbarunya |
| **Pengaturan Sistem** | Bobot, ambang, dan kelas risiko yang sedang berlaku — **hanya membaca** |

**Pengaturan Sistem sengaja tidak dapat menyunting.** Setiap baris skor risiko menyimpan
versi bobot yang menghasilkannya, dan versi yang masih dirujuk baris mana pun tidak boleh
berubah isinya: menurunkannya akan membuat skor lama tampak terbit di bawah aturan yang
tidak pernah berlaku saat itu. Cara yang benar mengubah bobot adalah **menambah versi
baru**, lewat berkas konfigurasi lalu pembangunan ulang.

Pada layar **Wilayah Rawan**, dua kolom terakhir bukan pengukuran yang sama dengan kolom
skor: jumlah laporan tidak ditimbang sama sekali. Wilayah dengan banyak laporan tetapi skor
rendah biasanya bukan wilayah yang memburuk, melainkan wilayah yang **warganya rajin
melapor** — dan sebaliknya, wilayah sepi laporan bisa saja justru wilayah yang warganya
enggan melapor.

### Panic Button — baca ini sebelum mengandalkannya

> **Kanal darurat sekali-tekan belum tersambung.** Ia menuntut dua hal: aplikasi di tangan
> warga yang dapat mengirim lokasi seketika, dan — yang lebih menentukan — **komitmen
> respons**: siapa yang menerima, dalam berapa lama, dan apa yang terjadi bila tidak ada
> yang menjawab.
>
> Yang kedua bukan pekerjaan teknis. Tombol darurat yang menjanjikan bantuan tanpa ada yang
> berkewajiban datang **lebih berbahaya daripada tidak ada tombol sama sekali** — ia membuat
> orang berhenti mencari pertolongan lain.
>
> Layar **Panic Button** karena itu tidak berpura-pura menjadi kanal itu. Ia menampilkan hal
> terdekat yang benar-benar ada: laporan masyarakat berurgensi tinggi yang belum tertangani,
> dan menyatakan perbedaannya di bagian paling atas layar. Untuk keadaan darurat, jalur yang
> berlaku tetap **110**.

---

## 5. DASHBOARD — LAYAR PERTAMA

> **10 November 2026.** Beranda kini dibuka dengan papan **Bulan ini**: produk bulanan (posisi
> naskah dan siapa yang dinanti), kegiatan di kelurahan prioritas, evaluasi cakupan, dan
> persetujuan warga. Kartu yang menunggu pembaca berbingkai aksen dan menyebut jumlahnya
> ("2 menunggu Anda"). Peta tetap isi utama di bawahnya. Sorotan harian yang diuraikan di
> bawah ini tidak lagi tampil di beranda; layarnya tetap ada di alamat lama.

Beranda menjawab **apa yang menonjol hari ini**, bukan menyajikan seluruh yang diketahui
sistem. Susunannya:

```text
Sorotan     4 kartu — satu angka, satu baris
Peta        isi utama, rincian terbuka saat wilayah diklik
Menonjol    3 kartu — apa yang BERGERAK, bukan apa yang ada
Selebihnya  terlipat
```

Seluruh isinya dibatasi kewenangan Anda. Petugas Polsek melihat susunan yang sama berisi
wilayahnya sendiri.

### Empat kartu sorotan

| Kartu | Angkanya | Bacanya |
|---|---|---|
| **Laporan Masuk** | Total 24 jam terakhir | Rinciannya tiga jenis: kejadian, intelijen, warga |
| **Status Wilayah** | Berapa dari berapa kecamatan pada status terbanyak | Pemetaan statusnya **ditetapkan 9 September 2026**; Siaga menggabungkan kelas Tinggi dan Kritis |
| **Perlu Perhatian** | Butir yang masih menunggu manusia | Terpisah: peringatan belum diterima, dan keputusan yang menunggu Anda |
| **Wilayah Prioritas** | Skor sel tertinggi wilayah teratas | Rata-rata wilayahnya disebut di bawahnya |

Tiap kartu hanya memuat **satu angka besar dan satu baris keterangan**. Rinciannya tidak
dihapus — ia pindah ke layar yang memang tugasnya menjelaskan, dan setiap kartu menautkan
ke sana.

### Peta — arahkan kursor, lalu klik

Peta adalah isi utama beranda. Keduanya memikul beban yang berbeda:

| | Isinya | Untuk |
|---|---|---|
| **Arahkan kursor** | Skor risiko, kelas, ancaman utama, jam rawan | Memutuskan **apakah perlu diklik** |
| **Klik** | Ancaman berperingkat, jam rawan, peringatan aktif, riwayat, jumlah sel | Rincian wilayah itu |

Pembagian ini mengikuti cara aplikasi pemantauan lain menyusunnya — Grafana, ArcGIS
Dashboards, Datadog: ringkasan hover **tidak pernah lebih dari lima baris**, dan tidak
pernah memuat sesuatu yang harus diklik. Tooltip mengikuti kursor dan hilang begitu kursor
bergeser ke arahnya; tautan di dalamnya mustahil diraih.

Klik **tidak meninggalkan beranda**. Rinciannya muncul di panel sebelah kanan, dan alamat
halaman ikut berubah menjadi `?wilayah=…` — sehingga tampilan itu dapat dibagikan sebagai
tautan saat paparan, dan tombol mundur peramban bekerja seperti yang diharapkan.

Dari panel itu tersedia dua jalan lanjut: **Rincian lengkap** (seluruh data wilayah) dan
**Buka di peta** (peta lengkap dengan ketiga layer).

> Sebelum ada wilayah yang diklik, panel kanan **sengaja dibiarkan kosong** beserta ajakan
> mengklik — bukan diisi wilayah pilihan sistem. Rincian yang muncul sendiri tanpa diminta
> membuat pembaca mengira ia sedang melihat wilayah yang paling penting, padahal ia hanya
> melihat wilayah yang kebetulan terpilih lebih dulu.

### Tiga kartu "menonjol"

Blok ini menyorot apa yang **berubah**, bukan apa yang terbesar:

| Kartu | Isinya |
|---|---|
| **Naik Paling Tajam** | Jenis gangguan dengan kenaikan terbesar dibanding pekan lalu |
| **Wilayah Terbanyak Lapor** | Volume laporan 30 hari — **bukan** peringkat kerawanan |
| **Tindakan Disarankan** | Satu usulan teratas, diturunkan aturan, bukan keluaran model |

Bedanya menentukan. Daftar "sepuluh teratas" selalu terisi dan karenanya tidak pernah
memberi tahu sesuatu yang baru; yang berguna dibaca setiap pagi adalah apa yang bergerak
sejak kemarin. Bila memang tidak ada yang bergerak, kartunya **mengaku kosong** alih-alih
mengisi dirinya dengan angka terbesar yang kebetulan ada.

### Rincian dan panel analitik — terlipat

Di bawah terdapat bagian **terlipat**; klik untuk membukanya. Isinya tabel sepuluh wilayah,
isu sepekan lengkap, seluruh rekomendasi kebijakan, indeks keamanan, outlook prediktif,
tren bulanan, status patroli, dan peringatan teratas.

Semuanya tetap ada dan masing-masing punya layarnya sendiri di menu. Yang berubah hanya:
ia tidak lagi ikut dibaca pada pandangan pertama.

Sejak 8 September 2026 tiap butir **Rekomendasi Kebijakan** dapat diklik dan membuka layar
yang memuat angka asalnya: butir jam patroli membuka rincian kecamatan yang skornya
dikutip, butir operasi khusus membuka Crime Analytics yang sudah tersaring ke jenis
gangguan itu, dan butir verifikasi membuka daftar laporan masyarakat berstatus `RECEIVED`.
Saran yang dasarnya tidak dapat diperiksa sama saja dengan saran tanpa dasar.

> **Kebiasaan yang benar:** setiap angka turunan pada aplikasi ini membawa keterangan asal.
> Bacalah keterangan itu sebelum mengutip angkanya. Angka tanpa konteks adalah cara
> tercepat sebuah prototipe disalahpahami sebagai data resmi.

---

## 6. EXECUTIVE BRIEF — RINGKASAN UNTUK PIMPINAN

Menu **Brief**. Satu halaman yang dapat dibaca lima menit sebelum apel, dan **siap cetak**
(Ctrl+P).

Isinya enam bagian: situasi 24 jam terakhir, ancaman menonjol beserta jam rawannya,
rekomendasi yang menunggu keputusan, keputusan yang belum ditindaklanjuti, dan ketepatan
model sejauh ini.

> **Kalimatnya disusun template, bukan model bahasa.** Halaman ini menyatakannya sendiri.
> Setiap angka di dalam kalimat diulang sebagai angka pada daftar di bawahnya, sehingga
> bila ada yang keliru, kekeliruannya terlihat — bukan tersembunyi di dalam prosa.

Tiap bagian mengikuti kewenangan Anda sendiri. Bagian yang tidak berhak Anda baca tampil
kosong beserta alasannya, bukan diisi angka. Ringkasan tidak boleh menjadi pintu belakang
bagi data yang pintu depannya terkunci.

---

### Bagian baru sejak 5 Oktober 2026

Brief memuat bagian **Rencana Patroli Tahun Ini**: sudah atau belum diputus Pimpinan,
berapa slot yang berlaku dari usulan, dan tiga slot teratas yang berlaku (kelurahan, blok
jam, jenis, kejadian tahun dasar). Bagian ketepatan model bergeser menjadi bagian keenam.

### Catatan 7 Oktober 2026 — beranda dan rekomendasi

- Peta beranda kini turun sampai **kelurahan**: klik Jakarta Selatan → kecamatan, klik
  kecamatan → peta kelurahannya, klik kelurahan → rincian kelurahan di panel kanan. Remah
  roti di atas peta menunjukkan tingkatnya dan dapat diklik untuk naik kembali.
- Layar Rekomendasi disusun untuk dibaca Pimpinan cepat: tiap kartu satu baris
  *apa · di mana · kapan* dengan skor; rincian dibuka dengan empat kunci (Apa, Di mana,
  Kapan, Risiko) lalu kalimat usulan dan tiga tombol keputusan. Yang menunggu diurutkan
  prioritas tinggi dahulu, lalu skor.

### Catatan 8 Oktober 2026 — informasi dilipat

Atas permintaan pemilik proyek, kalimat **dasar perhitungan** (asal angka, cara agregasi,
versi ambang) dan **faktor penjelas** (WHY) tidak lagi tampil di muka. Keduanya ada di
balik tombol kecil "+ Dasar perhitungan" atau "+ Mengapa?" pada panel yang bersangkutan;
klik untuk membuka. Tidak ada yang dihapus — ketertelusuran tetap satu klik jauhnya.

### Tombol darurat (8 Oktober 2026)

Aplikasi warga memuat **TOMBOL DARURAT** merah di layar muka: tekan, konfirmasi, dan
lokasi ponsel (bila ada) terkirim tanpa identitas. Di sisi petugas, permintaan itu muncul
**paling atas** pada lonceng antrean dan sebagai **spanduk merah** di setiap halaman web
bagi Administrator, Polsek wilayahnya, dan Pimpinan; menu **Panic Button** memuat
antreannya dengan tombol **Terima** dan **Tutup** (Polsek dan Administrator). Aplikasi
petugas di ponsel memeriksa antrean tiap 30 detik selama terbuka dan membunyikan
notifikasi sistem untuk permintaan baru. Yang belum ada: dering ke ponsel yang
aplikasinya tertutup, serta waktu tanggap resmi — 110 tetap jalur resmi.

## 7. MEMASUKKAN DATA

Menu **Data Entry**. Tiga formulir: **kejadian**, **laporan intelijen**, dan **triase
laporan masyarakat**.

### Kejadian

Isi jenis, tanggal, jam, lokasi, kategori TKP, modus, dan objek sasaran. Yang perlu
diketahui:

- **Jenis kejadian hanya boleh dari daftar resmi.** Nilai di luar itu ditolak beserta
  daftar yang sah — bukan disimpan apa adanya. Dua ejaan untuk satu hal akan memecah
  seluruh analisis pola.
- **Tanggal di masa depan ditolak**, diukur terhadap waktu acuan sistem.
- **Identitas korban, pelaku, dan saksi tidak diterima.** Bila dikirim, sistem
  mengabaikannya dan tidak pernah menyimpannya — termasuk tidak ke catatan audit.
- Petugas yang dibatasi wilayah hanya dapat menulis di wilayahnya. Lokasi di luar itu
  dijawab "tidak ditemukan", bukan "terlarang".

### Mengubah status — dua alur, satu aturan

Ada **dua alur status** pada sistem ini, dan keduanya dapat diubah dari dua tempat: langsung
di daftarnya, atau lewat formulir di menu **Input Data**.

| Alur | Tahapannya | Diubah dari |
|---|---|---|
| **Laporan Petugas** (kejadian) | Dilaporkan → Penyelidikan → Penyidikan → Selesai | Kolom **Ubah status** pada menu Laporan Petugas |
| **Laporan Masyarakat** | Diterima → Diverifikasi → Diteruskan → Ditangani → Selesai | Kolom **Aksi** pada menu Laporan Masyarakat (**Rincian** membuka panel samping; pilihan tahapan di sebelahnya), atau tab **Triase** di Input Data |

Caranya sama untuk keduanya: pilih tahapan baru dari daftar di baris yang bersangkutan, lalu
tekan **Simpan**. Status yang sedang berlaku tidak muncul di pilihan — memilihnya akan
ditolak, dan menawarkan pilihan yang pasti ditolak hanya memancing kekeliruan.

**Status boleh mundur dan boleh melompat.** Itu disengaja, dan berlaku untuk kedua alur:
belum ada SOP yang menetapkan urutannya wajib. Melarang mundur punya akibat nyata — laporan
yang keliru diverifikasi tidak dapat dikembalikan, dan perkara yang keliru ditutup tidak
akan pernah dapat dibuka kembali.

Yang **ditolak** hanya memindahkan ke status yang sedang berlaku. Itu bukan aturan alur
kerja melainkan penjagaan catatan: mencatat "perubahan" yang tidak mengubah apa pun membuat
jejak audit memuat peristiwa yang tidak terjadi.

> **Setiap perpindahan tercatat di jejak audit** lengkap dengan status sebelum dan
> sesudahnya. Karena perpindahannya sengaja dibiarkan longgar, jejak itulah yang menjadi
> penjaga: perpindahan yang tidak wajar tetap terlihat oleh yang memeriksa.

Perlu kewenangan menulis — `crime:write` untuk kejadian, `citizen_report:write` untuk
laporan masyarakat. Tanpa itu, kolomnya berbunyi "Perlu kewenangan menulis".

### Triase laporan masyarakat lewat Input Data

Formulir tersendiri untuk mengubah status laporan masyarakat. Berguna ketika beberapa
laporan ditriase berurutan tanpa mencarinya satu per satu di daftar.

> **Verifikasi adalah tindakan yang bermakna.** Laporan berstatus terverifikasi kelak
> ikut memengaruhi skor risiko. Untuk sekarang bobotnya masih nol — lihat §11.

---

## 8. PETA — DI MANA DAN MENGAPA

Menu **Live Map**.

### Cara memakai

1. Pilih layer: **Historis**, **Risiko Berjalan**, atau **Prediktif**.
2. Pada layer Historis, pilih jendela waktunya: **1 bulan**, **3 bulan**, **12 bulan**,
   atau **Seluruh data**. Pemilih ini hanya muncul di layer Historis, karena hanya di situ
   ia berpengaruh.
3. Arahkan kursor ke sebuah kecamatan untuk menyorotnya.
4. **Klik** kecamatan itu untuk membuka rinciannya di panel kanan.
5. Alamat halaman ikut berubah, sehingga tampilan itu **dapat dibagikan sebagai
   tautan** — berguna saat paparan.
6. **Klik kelurahan** pada peta yang diperbesar membuka panel rincian kelurahan itu (potensi ancaman, jendela rawan, prediksi beserta alasannya, riwayat, peringatan aktif) — sejak 5 Oktober 2026.
7. Tautan **Kelurahan** pada panel memperbesar peta ke satu kecamatan. Sejak data asli
   (1 Oktober 2026) kelurahan **diwarnai** dari sel penilaian setingkat kelurahan — satuan
   lokasi pada Laporan Polisi. Kejadian yang tidak mencantumkan kelurahan hanya terhitung
   pada angka kecamatan, dan layar menyebut jumlahnya.

### Tiga layer, tiga pertanyaan berbeda

| Layer | Menjawab | Satuannya | Warnanya |
|---|---|---|---|
| **Historis** | Di mana kejadian selama ini menumpuk | **Cacah kejadian** | Kuning-jingga |
| **Risiko Berjalan** | Di mana risikonya tinggi sekarang | Skor 0–100 berkelas | Tangga hijau→merah |
| **Prediktif** | Di mana risikonya diperkirakan tinggi | Skor 0–100 **tanpa kelas** | Sian |

Ketiganya digambar di bidang yang sama, jadi warnanya sengaja dibuat berjauhan — dari
kursi belakang ruang paparan, ketiganya tetap dapat dibedakan.

**Satu hal yang paling mudah keliru:** angka besar di tengah kecamatan berganti satuan
mengikuti layer. Pada layer Historis angka itu **jumlah kejadian** (bisa 180), pada dua
layer lain **skor 0–100**. Legenda di bawah peta selalu menyebutkan satuan yang sedang
berlaku.

### Membaca layer Historis

- **Bidang warna** = jumlah kejadian per kecamatan pada jendela terpilih.
- **Titik** = satu lokasi; luas lingkarannya sebanding dengan jumlah kejadian di situ.
- Kepekatan warnanya **relatif terhadap kecamatan terbanyak pada jendela yang sedang
  tampil** — bukan terhadap ambang apa pun. Berganti jendela berarti berganti pembanding,
  jadi warna yang sama di dua jendela berbeda **tidak** berarti jumlah yang sama. Angka
  puncak yang sedang berlaku selalu tertulis di legenda.
- Layer ini **tidak punya kelas risiko**, dan itu disengaja. Kecamatan dengan kejadian
  terbanyak belum tentu kecamatan paling rawan: cacah mentah tidak ditimbang dan tidak
  dinormalkan terhadap luas maupun jumlah penduduk.
- **Titik berada di koordinat lokasi, bukan di TKP sebenarnya.** Basis data mencatat
  kejadian pada `location_id` dan tidak menyimpan koordinat kejadiannya sendiri, sehingga
  seluruh kejadian pada satu lokasi menumpuk di satu titik.
- Karena bentuk wilayah hanyalah perkiraan, sebagian kecil titik dapat tampak sedikit
  melewati garis kecamatannya. Nama kecamatan yang benar selalu diambil dari data, bukan
  dari poligon tempat titik itu tergambar.

### Isi panel rincian

| Bagian | Isinya |
|---|---|
| Ancaman | Jenis ancaman di wilayah itu, berperingkat menurut skor |
| Jendela waktu | Jam-jam paling rawan |
| Riwayat | Jumlah kejadian historis dan rentang tanggalnya |
| Peringatan aktif | Peringatan yang masih menunggu tindakan |
| Prediksi | Prediksi teratas **beserta faktor dominannya** |

### Membaca faktor dominan — bagian terpenting

Setiap faktor membawa label sumbernya:

| Label | Artinya |
|---|---|
| **RULE** | Berasal dari aturan berbobot yang benar-benar dijalankan — **bukan** temuan model terlatih |
| **MODEL** | Kontribusi fitur dari model terlatih |

Pada prototipe ini **seluruh faktor berlabel RULE**. Label itu ditampilkan justru agar
tidak ada yang mengira sistem sudah memakai model pembelajaran mesin.

### Dua hal yang sengaja dibuat demikian

- **Layer prediktif tidak memiliki kelas risiko** (Rendah/Sedang/Tinggi/Kritis), hanya
  skor mentah. Sejak 9 September 2026 ini **keputusan pemilik proyek**, bukan kekurangan
  yang menunggu diperbaiki: tangga kelas ditetapkan pada hari yang sama, tetapi bagi
  penilaian keadaan **berjalan**. Skor prediksi 80 tidak menyatakan hal yang sama dengan
  skor penilaian 80, dan memakai satu tangga untuk keduanya membuat perkiraan terbaca
  sebagai keadaan.
- **Bentuk wilayah adalah perkiraan** dari titik koordinat lokasi, **bukan batas
  administratif resmi**. Ini dinyatakan di layar.

---

## 9. CRIME PATTERN DNA — POLA TIAP JENIS GANGGUAN

Menu **Pattern DNA**. Untuk satu jenis gangguan, lima dimensi ditampilkan berdampingan:

| Dimensi | Menjawab |
|---|---|
| **Where** | Kecamatan dan kategori TKP |
| **When** | Jam dan hari |
| **How** | Modus |
| **Target** | Objek sasaran |
| **Repeat** | Grid yang mengalami kejadian berulang |

**Ini analisis kejadian yang sudah terjadi — bukan prediksi.** Tidak ada skor risiko dan
tidak ada tingkat keyakinan di sini.

> **Tidak ada pola yang ditandai "signifikan".** Ambang untuk itu belum ditetapkan siapa
> pun. Sebagai gantinya tiap profil menyebut aritmetikanya: *"dihitung dari 76 kejadian;
> satu kejadian setara 1,3 persen poin"*. Untuk jenis dengan sedikit kejadian, kalimat
> itu sendiri sudah menyatakan kerapuhannya — dan itu lebih jujur daripada batas karangan.

Setiap persentase menyebut penyebutnya. "62%" tanpa "dari 464 kejadian" menyesatkan.

---

## 10. ANALYTICS — PERBANDINGAN LINTAS JENIS DAN WAKTU

Menu **Analytics**. Tiga sudut: **tren** per bulan, **matriks hari × blok jam** untuk
melihat jam rawan, dan **perbandingan antarwilayah**.

> **Jam dibaca dalam blok 3 jam** (keputusan pemilik proyek 30 September 2026) — delapan
> blok sehari, bukan 24 kolom. Kejadian yang jamnya tidak tercatat pada Laporan Polisi
> (sekitar seperlima data asli) **disebut jumlahnya** dan tidak masuk blok mana pun; pada
> Curat, jam yang tercatat kerap waktu kejadian *diketahui*, bukan berlangsung.

Bedanya dengan Pattern DNA: yang ini membandingkan **lintas jenis dan lintas waktu**,
sedangkan DNA memprofilkan **satu jenis** pada lima dimensinya. Perbandingan antarwilayah
karena itu sengaja **tidak menerima penyaring jenis** — menyaringnya ke satu jenis akan
mengubahnya menjadi dimensi Where milik DNA.

> **Perbandingan antarwilayah memakai jumlah mentah**, bukan angka per penduduk atau per
> luas — data wilayah tidak menyimpan keduanya. Ini dinyatakan di layar, karena tanpa itu
> kecamatan besar akan selalu tampak paling rawan.

---

## 11. PENILAIAN RISIKO — DARI MANA SKORNYA

Menu **Risk Scoring**. Menampilkan **dasar** perhitungan, bukan hanya hasilnya: versi
bobot yang berlaku, tiap faktor beserta bobotnya, dan jenis ancaman yang dicakup.

### Dua profil, karena dua jenis ancaman yang berbeda sifatnya

| | Kelompok A — kejahatan | Kelompok B — gangguan terencana |
|---|---|---|
| Contoh | Curanmor, Curat, Curas, Begal | Unjuk rasa, keramaian, tawuran |
| Diketahui | **setelah** terjadi | **sebelum** terjadi |
| Petunjuk utama | riwayat kejadian | informasi intelijen |
| Yang dinilai | kemungkinan terjadi | **dampak bila terjadi** |
| Peringatan terbit | skor ≥ 70 | skor ≥ **60** |

Ambang Kelompok B lebih rendah bukan karena lebih berbahaya, melainkan karena ia punya
**waktu persiapan**. Peringatan yang terbit sejam sebelum massa berkumpul sudah terlambat
untuk menyiapkan pengamanan.

### Menjalankan penilaian

Tersedia bagi Administrator. **Uji coba dijalankan lebih dulu** — hasilnya ditampilkan
sebelum satu baris pun ditulis. Menimpa penilaian pada tanggal yang sudah ada **ditolak**:
skor yang sudah dipakai menerbitkan peringatan tidak boleh berubah di belakang peringatan
itu.

Kombinasi yang salah satu faktornya tidak dapat dihitung **tidak diberi skor sama sekali**,
beserta alasannya — bukan diberi skor dengan bobot dibagi ulang, sebab itu berarti
mengarang bobot.

> Bobot dan ambang versi `dummy-v1` berstatus `FINAL` sejak 9 September 2026. Setiap baris
> skor menyimpan versi bobot yang menghasilkannya, sehingga angka lama tetap dapat
> ditelusuri meskipun bobotnya kelak diganti — dan penggantian itu menuntut versi baru,
> bukan penyuntingan versi yang sudah ditetapkan.

---

## 12. PREDICTION CENTER — MENJALANKAN DAN MEMPUBLIKASIKAN PREDIKSI

Menu **Prediction**. Menjalankan prediksi, meninjau hasilnya, lalu mempublikasikannya.

### Membaca horizon

**Horizon adalah jarak, bukan panjang rentang.** `24H` berarti hari berikutnya, `7D`
berarti tujuh hari ke depan — dan setiap prediksi tetap menunjuk satu **jendela enam jam**.
Karena itu jumlah baris satu penjalanan sama untuk semua horizon.

> `6H` dan `12H` menghasilkan hari sasaran yang sama. Itu bukan kekeliruan melainkan batas
> model data: tanggal prediksi disimpan tanpa jam, sehingga jarak enam dan dua belas jam
> sama-sama jatuh pada hari yang sama. Dinyatakan terbuka di layar.

### Dua langkah, sengaja terpisah

1. **Menjalankan** menghasilkan prediksi berstatus **Draf**.
2. **Mempublikasikan** mengubahnya menjadi **Terbit**.

Hanya prediksi terbit yang boleh melahirkan peringatan. Itulah sebabnya publikasi adalah
tindakan tersendiri — bukan efek samping menjalankan.

### Yang terjadi saat terbit (sejak 1 Oktober 2026)

Setiap prediksi terbit yang skornya mencapai ambang terbit (70 pada ambang yang berlaku)
**melahirkan satu peringatan dini** berstatus ACTIVE dan **satu rekomendasi** berstatus
menunggu keputusan. Severity mengikuti tangga ambang yang sama (70–84 WARNING, 85–100
CRITICAL) dan versinya tersimpan pada peringatan. Fungsi yang diusulkan mengikuti aturan
`config/recommendation/function-rules.yaml` — masih **usulan** (Samapta untuk ketiga
jenis), dan layar menyatakannya.

Pada data asli satu penjalanan menghasilkan ±830 prediksi, jadi tersedia **publikasi
massal per penjalanan** (`POST /predictions/publish-run`, Administrator): tinjau ringkasan
penjalanannya, lalu terbitkan seluruhnya sebagai satu pernyataan. Bawaannya uji-coba
(`dry_run`) yang hanya menghitung berapa peringatan akan lahir. Yang ditinjau manusia
tetap ada — pada peringatan (diterima/ditutup) dan rekomendasi (keputusan Pimpinan).

> **Ini bukan model terlatih.** Skor prediksi diproyeksikan dari penilaian risiko terakhir
> pada sel, jenis, dan jendela yang sama. Layar menyatakannya sendiri, dan setiap faktor
> berlabel `RULE`.
>
> *Confidence* berasal dari banyaknya kejadian historis yang menopang kombinasi itu, dan
> **tidak menurun** mengikuti panjang horizon — koefisien peluruhannya belum ditetapkan,
> dan mengarangnya akan membuat angka keyakinan tampak lebih berdasar daripada kenyataannya.

---

## 13. WARNING CENTER — MENANGANI PERINGATAN

Menu **Early Warning**.

### Status peringatan

| Status | Artinya |
|---|---|
| **ACTIVE** | Menunggu penanganan |
| **ACKNOWLEDGED** | Sudah diterima petugas |
| **RESOLVED** | Sudah tertangani |

### Langkah

1. Pilih peringatan dari daftar.
2. Panel kanan menampilkan prediksi sumbernya beserta faktor dominannya — **dasar**
   peringatan itu, bukan sekadar pemberitahuan.
3. Tekan **Terima Peringatan** (Administrator, atau Polsek di wilayahnya).
4. Tekan **Nyatakan Selesai** bila sudah tertangani (Administrator).

Tombol hanya muncul bila status **dan** kewenangan mengizinkan. Bila Anda tidak
berwenang, layar menyatakannya terus terang.

---

## 13a. IMBAUAN PUBLIK — KETIKA PERINGATAN KELUAR DARI ORGANISASI

Menu ini **dihapus dari navigasi pada 8 Oktober 2026** atas keputusan pemilik proyek,
bersama layarnya. Imbauan yang sudah terbit tetap dibaca aplikasi warga (LAPOR PRESISI)
dan halaman publik, dan API penerbitannya (`public_alert:publish`, hanya Pimpinan) tetap ada —
tetapi **belum ada layar lain untuk menerbitkan imbauan baru**. Bila penerbitan masih
diperlukan, tempat yang wajar adalah panel tindak lanjut pada Peringatan Dini; itu menunggu
keputusan pemilik proyek.

## 14. REKOMENDASI & KEPUTUSAN — INTI SISTEM

Menu **Recommendation**. **Bagian ini yang membuat sistem dapat dipertanggungjawabkan.**

### Membaca daftar

Terbagi dua: **Menunggu Keputusan** dan **Sudah Diputus**. Yang menunggu diletakkan
lebih dulu, karena itulah yang menuntut tindakan.

Kalimat usulan **dibangkitkan dari prediksi yang dirujuknya**, bukan diambil dari daftar
kalimat siap pakai. Satu butir menyebut tindakan menurut fungsi yang diminta bertindak,
kelurahan dan kecamatannya, jendela waktunya, jenis ancamannya, skor dan keyakinan
prediksinya, serta faktor yang paling berkontribusi:

> Tingkatkan patroli dan penjagaan di Karet Kuningan, Setiabudi pada 18:00-23:59 WIB
> terhadap CURANMOR. Dasar: prediksi PRD-00061 berskor 70/100 dengan keyakinan 88%, faktor
> terkuat kepadatan kejadian historis. Usulan, bukan perintah — keputusan tetap pada
> pejabat berwenang.

Kalimat penutupnya sama pada semua butir dengan sengaja: rekomendasi bukan perintah, dan
pernyataan itu tidak boleh berubah-ubah.

### Memutuskan (Pimpinan)

1. Pilih rekomendasi berstatus *Menunggu Keputusan*.
2. Baca usulan sistem, fungsi sasarannya, dan prediksi asalnya.
3. Pilih salah satu: **Setujui**, **Modifikasi**, atau **Tolak**.
4. Bila memilih **Modifikasi**, tuliskan rekomendasi yang telah disesuaikan. Isian ini
   **wajib** — modifikasi tanpa isi baru tidak bermakna.
5. Tuliskan pertimbangan Anda.
6. Tekan **Catat Keputusan**.

### Setelah diputus

Layar menampilkan **usulan asli sistem** dan **rekomendasi hasil penyesuaian pejabat**
secara berdampingan, beserta pertimbangan dan waktunya.

Inilah bukti visual yang paling penting bagi sistem ini: yang dijalankan di lapangan
adalah **penilaian manusia**, bukan keluaran mesin yang diteruskan begitu saja.

> Keputusan bersifat **final** dan tidak dapat diubah. Aturan tentang pembatalan
> keputusan menunggu penetapan SOP.

---

## 15. OPERASI — TINDAKAN DAN HASIL NYATA

Menu **Operations**. Di sinilah keputusan menjadi kegiatan, dan kegiatan menjadi bahan
evaluasi.

Daftar terbagi tiga menurut **ada-tidaknya hasil**, bukan menurut tanggal:

| Kelompok | Artinya |
|---|---|
| Sudah diputus, belum ditindaklanjuti | Keputusan sudah diambil tetapi belum dijalankan |
| Berjalan, hasil belum tercatat | Penugasan sudah dibuat, hasilnya belum dilaporkan |
| Hasil sudah tercatat | Selesai |

Pembagian itu yang membuat **lengan yang menganga terlihat**. Keputusan yang diambil lalu
tidak pernah dijalankan sebelumnya tidak dapat dilihat dari mana pun.

### Mencatat penugasan

Pilih keputusan dari antrean, tentukan satuannya. Lokasinya **tidak diisi bebas** —
diambil dari prediksi yang mendasarinya, agar tindakan tetap dapat ditelusuri ke wilayah
yang diprediksi.

### Mencatat hasil

Pilih **Selesai** atau **Dibatalkan**, tuliskan hasilnya, dan **sebutkan waktu selesainya**.
Waktu selesai diminta, bukan diisi otomatis: penugasan yang dibuat dan diselesaikan pada
sesi yang sama akan berdurasi nol, dan mengarang durasinya berarti memasukkan angka palsu
ke data yang justru dipakai evaluasi.

Hasil yang sudah tercatat **tidak dapat diubah** dari layar.

---

## 16. EVALUASI — MENILAI KETEPATAN

Menu **Evaluation**.

| Metrik | Artinya |
|---|---|
| **Precision** | Dari seluruh prediksi, berapa bagian yang benar-benar terjadi |
| **Recall** | Dari seluruh kejadian nyata, berapa bagian yang berhasil diprediksi |
| **False Positive** | Diprediksi, tetapi tidak terjadi |
| **False Negative** | Terjadi, tetapi **tidak** diprediksi |

**Mengapa *false negative* penting.** Sistem evaluasi yang hanya membandingkan
"prediksi → kenyataan" membuat kejadian yang terlewat menjadi tidak terlihat, sehingga
angka ketepatan tampak jauh lebih baik daripada kenyataannya. Sistem ini sengaja
mencatat kejadian yang tidak diprediksi, agar *recall* benar-benar dapat dihitung.

Seluruh angka bertanda **`PROPOSED`** karena aturan pencocokan prediksi dengan kejadian
nyata belum ditetapkan resmi.

### Dari mana angkanya (sejak 1 Oktober 2026)

Angka dihitung oleh **evaluasi mundur** atas data asli (`cli backtest`): untuk setiap hari
pada periode uji (Januari–September 2026), sistem menilai risiko *seolah pada hari
sebelumnya* — hanya dengan kejadian yang **sudah dilaporkan** sampai hari itu — lalu
membandingkan prediksi yang mencapai ambang terbit dengan kejadian nyata hari itu pada
sel, jenis, dan jendela 6 jam yang sama.

- Kejadian yang jamnya tidak tercatat **tidak dapat dicocokkan** dan disebut terpisah
  sebagai *tidak dapat dievaluasi* — bukan dihitung luput, bukan dibuang.
- Layar menyebut periode evaluasi, ambang terbit, jenis yang dievaluasi, dan jumlah yang
  tak terevaluasi.
- Hasil pertama (ambang 70, horizon 24H): precision **0,010**, recall **0,259**. Angka ini
  temuan, bukan kegagalan: pada ambang itu sistem menerbitkan ±77 peringatan sehari untuk
  ±4 kejadian sehari. Menetapkan ambang dan aturan pencocokan adalah keputusan pemilik
  proyek (U-03).

---

## 16a. RENCANA PATROLI — USULAN TAHUN INI, DICOCOKKAN DENGAN KENYATAAN

> **10 November 2026.** Layar ini **keluar dari menu** dan tidak lagi memuat persetujuan
> tersendiri. Perkiraan jam rawan bulan sasaran kini **lampiran Produk Bulanan** dan ikut
> penetapan Pimpinan di sana. Alamat `/ops/rencana-patroli` tetap dapat dibuka sebagai bacaan
> (usulan tahunan, pencocokan, unduhan .docx). Uraian di bawah dipertahankan sebagai rujukan.

Alamat `/ops/rencana-patroli` (dahulu menu **Operasi → Rencana Patroli**). Sejak 4 Oktober 2026 aplikasi diperagakan seolah
berdiri di **awal 2026**: seluruh layar hanya memuat kejadian sampai 31 Desember 2025, dan
halaman ini menjawab pertanyaan Pimpinan untuk tahun berjalan — **di kelurahan mana dan
pada blok jam berapa patroli dilakukan**, untuk tiap jenis (Curanmor, Curat, Curas).

### Bagian pertama: usulan

Dari pola 2025, untuk tiap jenis diusulkan paling banyak 15 slot *kelurahan × blok 3 jam*
yang sekurang-kurangnya memuat 3 kejadian. Setiap baris membawa angkanya: berapa kejadian
pada slot itu sepanjang 2025 dan berapa porsinya. Arahkan kursor ke baris untuk membaca
kalimat alasannya. Jenis yang kejadiannya terlalu tersebar (Curas) dinyatakan tidak punya
slot — bukan dipaksakan.

### Bagian kedua: pencocokan dengan kejadian nyata 2026

Usulan dibandingkan dengan kejadian yang benar-benar terjadi pada 2026 (sejauh datanya
ada). Empat angka, masing-masing dengan definisi yang tertulis di layar:

| Angka | Artinya |
|---|---|
| **Kemiripan pola jam** | Seberapa mirip sebaran blok jam 2026 dengan 2025 (100% = identik) |
| **Kemiripan pola wilayah** | Seberapa mirip sebaran kelurahan 2026 dengan 2025 |
| **Ketepatan slot** | Berapa bagian slot usulan yang benar-benar mengalami kejadian jenis itu |
| **Cakupan kejadian** | Berapa bagian kejadian 2026 (berjam, berkelurahan) yang jatuh di slot usulan |

Hasil pertama: pola jam 84%, pola wilayah 75%, ketepatan slot 57%, cakupan 4%. Cakupan
rendah bukan kesalahan: 30 slot dari 65 kelurahan × 8 blok memang hanya menjangkau
sebagian kecil kejadian — berapa slot yang sanggup dipatroli adalah keputusan Pimpinan.

> Seluruhnya **usulan** (`PROPOSED`): aturan penyusunan dan ukuran kemiripan resmi
> belum ditetapkan pemilik proyek. Kejadian tanpa jam atau tanpa kelurahan disebut
> jumlahnya dan tidak masuk slot mana pun.

### Bagian ketiga: keputusan Pimpinan

Usulan baru menjadi **rencana yang berlaku** setelah diputus. Pemegang kewenangan
keputusan komando (Pimpinan) melihat tiga tombol sejajar:

| Tombol | Artinya |
|---|---|
| **Setujui seluruhnya** | Seluruh slot usulan berlaku |
| **Setujui sebagian** | Tiap slot menjadi kotak centang; yang tidak dicentang dilepas. Slot di luar usulan tidak dapat ditambahkan di sini |
| **Tolak** | Tidak ada slot yang berlaku; alasan wajib |

Keputusan tercatat beserta nama pejabat, waktu, pertimbangan, dan **salinan usulan yang
dibaca saat memutus** — sehingga bila data berubah dan usulan ikut berubah, apa yang
pernah diputus tetap dapat ditelusuri. Keputusan baru menggantikan yang berlaku tanpa
menghapus riwayat, dan **pencocokan dengan kejadian nyata dihitung atas rencana yang
berlaku**, bukan atas usulan mentah. Peran lain melihat keputusan yang berlaku beserta
pejabatnya, tanpa tombol.

### Rekomendasi vs Kenyataan — apakah rekomendasi sejalan dengan data nyata 2026

Panel di halaman **Evaluasi** (permintaan pemilik proyek 8 Oktober 2026). Setiap
rekomendasi lahir dari satu prediksi: **jenis**, **kelurahan**, **blok jam enam jam**, disusun
dari pola sampai 2025. Panel ini mencocokkannya dengan kejadian nyata 2026 yang sudah
tercatat — data yang sengaja tidak dilihat layar lain.

Dua pembacaan, berdampingan:

| Pembacaan | Artinya | Hasil pada data asli (per 28 Sep 2026) |
|---|---|---|
| **Jendela harfiah** | Ada kejadian pada enam jam yang *persis* diprediksi (1–2 Januari 2026) | 0 dari 32 — satu kelurahan hanya mengalami beberapa kejadian setahun, sehingga satu jendela enam jam hampir pasti kosong |
| **Pola tahun berjalan** | Kelurahan itu memang mengalami jenis itu sepanjang 2026, dan blok jam yang direkomendasikan memuat bagian yang lebih besar daripada porsi jamnya (25%) | 17 **Sejalan**, 15 **Sebagian**, 0 **Tidak sejalan** |

Putusan per baris:

- **Sejalan** — tempat dan jam sama-sama terbukti. Contoh: Curanmor Cipete Utara 00.00–06.00:
  21 kejadian di kelurahan itu pada 2026 (peringkat 1 dari 58 kelurahan), 6 dari 14 yang
  jamnya tercatat jatuh pada blok itu (42,9% vs porsi 25%).
- **Sebagian** — kelurahannya memang mengalami jenis itu, tetapi tidak menonjol pada blok jam
  yang direkomendasikan.
- **Tidak sejalan** — kelurahan itu tidak mengalami jenis itu sama sekali.

Setiap baris membawa angkanya: jumlah kejadian di kelurahan (yang tanpa jam disebut
terpisah), jumlah pada blok jam beserta persentasenya, dan peringkat kelurahan di antara
kelurahan yang mengalami jenis itu. Jumlah kecil (tiga–empat kejadian) membuat persentase
mudah berubah; bacalah bersama angkanya. Aturan putusannya **PROPOSED** (U-03): batas
"lebih besar daripada porsi jamnya" adalah pilihan teknis yang masuk akal, bukan ketentuan
yang ditetapkan pemilik proyek.

---

## 17. LAPORAN MASYARAKAT

> **9 Oktober 2026.** Mengubah status laporan masyarakat dan kejadian kini **hanya oleh
> Administrator**; Polsek dan Fungsi tetap mencatat. Laporan berkategori **tawuran** dan
> **begal (Kejahatan Jalanan)** disorot berkedip pada lonceng dan spanduk atas, seperti
> darurat. Administrator kini juga dapat **memutuskan rekomendasi** seperti Pimpinan. Pada
> **Rencana Patroli** tersedia **Unduh perkiraan (.docx)**: perkiraan singkat bulan depan —
> kelurahan, blok jam, dan rekomendasi per jenis — dari pola bulan yang sama tahun sebelumnya.

### Bagaimana masyarakat mengirim laporan

Warga **tidak masuk ke aplikasi ini**. Mereka membuka halaman muka dan menekan **Lapor
Kejadian**:

```text
sigap.awansurya.com  →  Lapor  →  formulir  →  nomor tiket
```

Bisa juga lewat **aplikasi Android** — tombol *Lapor Kejadian* pada layar mukanya.

Sejak 8 Oktober 2026 juga lewat **bot Telegram** (dan WhatsApp setelah akun bisnis Meta
tersedia; untuk peragaan dipakai nomor cadangan lewat WAHA, 3 November 2026): warga mengetik `/mulai`, bot bertanya jenis kejadian, kecamatan, lokasi (tombol
bagikan lokasi atau pilih kelurahan), uraian, dan foto, lalu memberi nomor tiket. Bedanya
dari web/Android, atas keputusan pemilik proyek: **pengenal percakapan disimpan** supaya bot
dapat mengabari pelapor ketika statusnya berubah (`/status` menampilkan laporan miliknya).
Yang tetap tidak disimpan: nama dan nomor yang ditampilkan. Bagi petugas, laporan dari bot
tampil sama dengan laporan lain; pengenal percakapan tidak pernah tampil di layar mana pun.
Sejak 4 November 2026 **jam masuk laporan warga adalah waktu sebenarnya**, bukan jam acuan
aplikasi; kejadian, skor, dan prediksi tetap mengikuti jam acuan.

**Imbauan bulanan di grup WhatsApp warga (4 November 2026, peragaan lewat WAHA).** Nomor bot
dimasukkan ke grup kelurahan (RT/RW dan Babin); di dalam grup ketik `/daftar <kelurahan>` sekali.
Setiap awal bulan bot mengirim **imbauan kehati-hatian** (jenis ancaman, jam rawan menurut pola
bulan yang sama tahun-tahun sebelumnya, tips) secara otomatis; `/info` membalas imbauan
bulan depan. Tanpa skor atau rekomendasi kepolisian — itu tetap di `/ops`. Di grup bot menjawab
`/daftar`, `/info`, `/babin`, dan `/mulai`/`/bantuan` (pengenalan: fitur, tautan SIGAP
BERSAMA, kontak Babin); melapor tetap lewat pesan pribadi.

**Status wilayah lewat bot (6 Desember 2026).** `/wilayah <kelurahan>` — di percakapan pribadi
(WhatsApp atau Telegram) maupun di grup warga (di grup terdaftar cukup `/wilayah`) — membalas
**status wilayah** kelurahan itu: tingkat kerawanan RENDAH/SEDANG/TINGGI, jumlah kejadian
Curanmor, Curat, dan Curas dua belas bulan terakhir beserta rinciannya, dan nilai rasa aman
bila ada; disusul **imbauan** bulan depan (isi yang sama dengan `/info`) dan tautan peta.
Angkanya sama dengan kartu kelurahan pada peta SIGAP BERSAMA dan tunduk pada persetujuan yang
sama: sebelum Humas menyetujui ringkasan wilayah periode itu, bot hanya menjawab bahwa
ringkasan belum ditayangkan. Tanpa prediksi, skor, maupun titik kejadian. Nama kelurahan tidak perlu
dihafal: `/wilayah` tanpa nama menampilkan daftar kecamatan lalu kelurahan untuk dipilih (nomor
atau nama); `/wilayah Tebet` langsung menampilkan kelurahan di kecamatan itu. Di grup yang belum
terdaftar, `/wilayah` membalas daftar seluruh kelurahan per kecamatan.

**Sapaan pertama bot (6 Desember 2026).** Di percakapan pribadi, pesan apa pun yang dikirim saat
tidak ada laporan yang sedang diisi — "halo", salam, atau `/start` bawaan Telegram — dijawab
**daftar perintah** (`/mulai`, `/status`, `/wilayah`, `/info`, `/langganan`, `/panduan`, dan
seterusnya), bukan langsung pertanyaan laporan. Laporan dimulai dengan `/mulai` atau `lapor`.

**Langganan imbauan per warga dan panduan (17 November 2026).** Di percakapan PRIBADI dengan
bot (WhatsApp atau Telegram), `/langganan <kelurahan>` mendaftarkan percakapan itu untuk
menerima imbauan bulanan kelurahan tersebut; `/langganan` tanpa nama kelurahan menyebut
langganan yang sedang berlaku; `/berhenti` menghentikannya dan **menghapus** datanya. Yang
disimpan hanya kanal, pengenal percakapan, dan kelurahan — tanpa nama, tanpa alamat — dan
tidak ada layar yang menampilkannya; layar **Buletin & Imbauan** hanya memperlihatkan
jumlah pelanggan. `/panduan` menampilkan daftar panduan pengamanan, dan `/panduan kos`
(atau `parkir`, `gedung`, `rtrw`) mengirim isinya.

Tanpa akun, tanpa pendaftaran, tanpa identitas. Yang diterima pelapor sebagai bukti
pengiriman adalah **nomor tiket** seperti `RPT-0151` — satu-satunya penanda yang
dipegangnya, dan ia tidak terikat ke nama siapa pun.

Yang **tidak** ada di formulir itu, dan ketiadaannya disengaja:

| Tidak ada | Alasannya |
|---|---|
| Kolom nama, telepon, alamat pelapor | Basis data memang tidak punya tempat untuk itu. Menyediakan kolomnya hanya akan menampung data yang lalu dibuang, sementara pelapor mengira datanya tersimpan |
| Penanda "mendesak" | Urgensi ditetapkan petugas saat triase. Bila pelapor dapat mengisinya, siapa pun dapat menaikkan prioritas laporannya sendiri |

Yang **sudah ada** sejak 8 September 2026, dan syaratnya:

| Ada | Syarat yang menyertainya |
|---|---|
| **Lampiran foto, suara, video** | Metadata dilucuti saat unggah — termasuk koordinat GPS yang ditanam kamera ponsel. Hanya petugas berwenang memverifikasi yang dapat membukanya, dan berkasnya dihapus 90 hari setelah laporan selesai |
| **Berbagi lokasi tepat** | Hanya bila pelapor menekan tombolnya sendiri. Sistem mencatat asal koordinat, sehingga titik pusat kecamatan tidak pernah tertukar dengan titik yang benar-benar dibagikan |

Yang dijaga di sisi sistem:

- **Kategori dari daftar tertutup**, bukan isian bebas. Dua ejaan untuk satu hal akan
  memecah seluruh analisis pola, dan pada kanal publik ejaannya pasti bermacam-macam.
- **Lokasi sebatas kecamatan bila pelapor tidak membagikan titiknya.** Titik pada peta
  adalah pusat kecamatan, **bukan TKP sebenarnya**, dan itu dinyatakan di layar.

### Wilayah laporan: kecamatan, kelurahan, dan lokasi (sejak 5 Oktober 2026)

Formulir meminta **kecamatan** (wajib) dan **kelurahan** (bila tahu). Tombol **Bagikan
lokasi saya** bekerja juga di laptop/komputer: peramban memberi lokasi kasar dari Wi-Fi
atau alamat internet, dan dari titik itu **kelurahan terdekat terisi otomatis** — layar
menyebut jaraknya dan pelapor dapat mengubahnya. Bila pelapor membagikan lokasi tanpa
memilih kelurahan, sistem sendiri yang menentukan kelurahan terdekat pada kecamatan yang
disebut. Petugas melihat dari mana kelurahan itu berasal: dipilih pelapor, diturunkan dari
lokasi, atau hanya setingkat kecamatan.

### Bagaimana pelapor memeriksa status laporannya

Pada aplikasi Android, tombol **Cek Status Laporan Saya** muncul setelah ponsel itu pernah
mengirim laporan.

Cara mengamankannya perlu dipahami, karena masalahnya nyata: nomor tiket **berurut**
sehingga dapat ditebak, sedangkan sistem sengaja tidak menyimpan identitas pelapor — tidak
ada apa pun untuk mengikat hak baca. Karena itu setiap laporan menerima **kode klaim**
acak, diterbitkan sekali dan tersimpan terenkripsi di ponsel pelapor. Server hanya
menyimpan sidik jarinya, bukan kodenya.

> **Kode yang hilang tidak dapat diterbitkan ulang.** Tidak ada identitas yang dapat
> dipakai mengenali pemiliknya kembali — dan itu memang harga dari kanal tanpa identitas.
> Nomor tiket tetap dapat disebutkan kepada petugas seperti biasa.

Menyebutkan nomor tiket saja **tidak pernah cukup** untuk membuka status. Tiket tanpa kode
klaim, kode yang salah, dan tiket yang tidak ada dijawab sama persis — supaya tidak ada
yang dapat memakai halaman ini untuk memastikan sebuah nomor tiket benar-benar ada.
- **Paling banyak 10 laporan per jam dari satu jaringan.** Longgar dengan sengaja: satu
  kantor atau satu keluarga dapat berbagi satu alamat IP.
- **Kejadian paling lama 30 hari ke belakang.** Yang lebih lama diarahkan ke Polsek
  setempat.
- **Setiap pengiriman tercatat di jejak audit tanpa nama pengguna** — memang tidak ada
  pengguna di baliknya, dan mengarangnya akan merusak arti kolom itu.

> **Halaman itu menyatakan sendiri bahwa ia bukan pengganti laporan polisi resmi**, dan
> mengarahkan keadaan darurat ke **110**. Peringatan itu diletakkan **di atas** formulir,
> bukan di bawah tombol kirim: orang yang sedang panik tidak membaca catatan kaki.

Laporan yang masuk berstatus **Diterima** dan menunggu verifikasi petugas. Selama belum
diverifikasi, ia tidak menjadi dasar tindakan.

### Mencari dan menyaring

Menu **Laporan Masyarakat** dan **Laporan Petugas** sama-sama memiliki panel **Cari dan
Saring** di atas daftarnya:

| Isian | Mencari pada |
|---|---|
| **Cari** | Kode, kategori atau jenis, isi laporan, wilayah, modus |
| **Tanggal dari / sampai** | Tanggal lapor (masyarakat) atau tanggal kejadian (petugas) |
| **Penyaring** | Tahapan/status, kategori atau jenis, dan kecamatan |

Hasil saringan **tersimpan di alamat halaman**, sehingga tautannya dapat dibagikan — berguna
saat meminta rekan melihat hal yang sama, dan saat paparan. Tombol mundur peramban bekerja
seperti yang diharapkan, dan **Hapus saringan** mengembalikan daftar utuh.

Penyaringan wilayah tetap ditegakkan server: saringan di layar hanya **mempersempit** apa
yang sudah menjadi hak Anda, tidak pernah memperluasnya.

### Yang dilihat petugas

Menu **Masyarakat**. Ringkasan sinyal dari masyarakat: jumlah per status dan kategori,
wilayah dengan laporan terbanyak, dan daftar laporan yang dapat disaring. Triasenya
dikerjakan dari tab **Triase** pada menu **Input Data** (§7).

> **Laporan masyarakat belum memengaruhi skor risiko sama sekali.** Spesifikasi menuntut
> klasifikasi, deteksi duplikasi, deteksi spam, dan validasi analis lebih dulu — keempatnya
> belum ada. Kalimat itu dibawa setiap tampilan, bukan disembunyikan.
>
> Skor urgensi dan skor verifikasi pada tiap laporan adalah nilai sintetis berstatus
> `DEMO`, **bukan** hasil penilaian model.

Laporan **tidak menyimpan identitas pelapor** — tidak ada nama, telepon, maupun NIK. Itu
rancangan yang disengaja, dan itu pula sebabnya masyarakat bukan salah satu peran pada §3:
kanal pelaporan berdiri terpisah dari sistem ini.

Sebagian laporan tidak tertaut ke sel grid mana pun. Laporan seperti itu **tidak
diberikan** kepada petugas yang dibatasi wilayah — menebak wilayahnya berarti mengarang
lokasi, dan menyertakannya berarti membocorkan laporan luar wilayah.

---

## 18. LAPORAN INTELIJEN

Menu ini **dihapus dari navigasi pada 8 Oktober 2026** atas keputusan pemilik proyek,
bersama layarnya. Dokumen intelijen tetap **dimasukkan** lewat **Input Data** (Fungsi)
dan tetap dihitung dalam penilaian risiko; hanya layar daftarnya yang tidak ada lagi. Ia juga
tidak lagi tampil di Informasi Terbaru.

## 19. ADMINISTRASI — PENGGUNA DAN PERAN

Menu **Admin**. Daftar pengguna beserta peran dan **status kredensialnya**, daftar peran
beserta jumlah pemegang dan kewenangannya, serta formulir memindahkan penugasan.

### Yang dapat diubah

Hanya empat hal: **peran**, **polsek**, **fungsi**, dan **status akun**. Empat penolakan
ditegakkan sistem, dan masing-masing punya alasan:

| Ditolak | Mengapa |
|---|---|
| Mengubah password lewat layar | Password hanya ditetapkan lewat perintah di server. Kredensial tidak boleh melewati jalur yang sama dengan pengelolaan data |
| Mengubah peran **sendiri** | Bila bisa, seorang Administrator dapat mengangkat dirinya menjadi Pimpinan, dan seluruh pemisahan kewenangan runtuh |
| Menghabiskan pemegang persetujuan terakhir | Tanpa Pimpinan, tidak ada yang dapat menyetujui rekomendasi — rantai human-in-the-loop mati. Berlaku juga untuk **menonaktifkan** akunnya, sebab akibatnya sama persis |
| Memberi peran ber-cakupan tanpa atributnya | Akun Polsek tanpa polsek akan ditolak setiap layar dan tampak seperti sistem rusak |

Setiap perubahan tercatat audit beserta nilai **sebelum dan sesudah**. Bidang yang
menyerupai kredensial tidak pernah masuk ke catatan itu — bahkan nilainya tidak, hanya
nama bidangnya.

### Menetapkan password

Di server, lewat perintah:

```bash
pnpm prod:password -- <username>
```

Password diketik pada prompt tersembunyi — **ketikan tidak terlihat di layar**, dan itu
normal. Panjang minimal 12 karakter. Melihat daftar akun beserta status kredensialnya:

```bash
pnpm prod:users
```

### Yang belum dapat dilakukan dari layar

- **Membuat dan menghapus pengguna.** Menghapus akan gagal karena akun dirujuk keputusan
  dan tindakan yang tercatat; membuat memerlukan penetapan password yang jalurnya sengaja
  terpisah.
- **Menyunting kewenangan sebuah peran.** Daftar permission berasal dari berkas
  konfigurasi dan diselaraskan saat seed. Menyuntingnya lewat layar akan membuat berkas
  itu berhenti menjadi sumber kebenaran. Layar menampilkannya, dan menyebut asalnya.
- **Menelusuri audit trail.** Catatannya ada dan bertambah terus, tetapi layar pembacanya
  belum dibangun.

---

## 20. JEJAK AUDIT — MENELUSURI SIAPA MELAKUKAN APA

Menu **Audit**. Kewenangan `audit:read` — dimiliki Pimpinan dan Administrator.

### Yang dibuka lebih dulu: penolakan

Layar ini membuka **percobaan yang ditolak**, bukan daftar keberhasilan. Itu disengaja:
yang pertama dicari saat memeriksa audit adalah percobaan yang gagal, dan audit yang hanya
menonjolkan keberhasilan hanya membuktikan bahwa yang berhasil memang berhasil.

| Hasil | Artinya |
|---|---|
| **Berhasil** | Permintaan berwenang dan aturannya terpenuhi |
| **Ditolak — kewenangan** | Peran pengguna tidak memiliki kewenangan itu |
| **Gagal — aturan** | Pengguna berwenang, tetapi permintaannya melanggar aturan bisnis — misalnya menyelesaikan peringatan yang sudah berstatus akhir |

Membedakan keduanya penting: yang pertama menunjukkan **pembatasan kewenangan bekerja**,
yang kedua menunjukkan **aturan bisnis bekerja**.

### Yang tercatat

Percobaan masuk, akses data sensitif, penerimaan dan penyelesaian peringatan, persetujuan
dan penolakan rekomendasi, pencatatan tindakan, pemasukan data, penjalanan penilaian dan
prediksi, perubahan penugasan pengguna — beserta nilai **sebelum dan sesudah**.

Peristiwa yang tidak dipicu pengguna ditandai **“peristiwa sistem, tanpa pengguna”** —
bukan diisi nama pengganti yang seolah-olah ada pelakunya.

### Dua sifat yang membuatnya bernilai sebagai bukti

**Hanya-tambah.** Tidak ada satu pun jalan mengubah maupun menghapus catatan audit —
termasuk bagi Administrator, dan termasuk lewat API. Catatan yang dapat disunting bukan
bukti. Ketiadaan jalan itu dijaga sebuah test yang memeriksa daftar endpoint yang
benar-benar terdaftar.

**Tidak dapat dibatasi wilayah.** Catatan audit tidak menyimpan lokasi, sehingga jejak ini
mustahil dipersempit per polsek. Itulah sebabnya kewenangan membacanya hanya diberikan
kepada peran bercakupan penuh — dan sebabnya `audit:read` dicabut sementara dari peran
Polsek dan Fungsi: memberikannya berarti memberi akses penuh, dan itu pelebaran kewenangan
yang menunggu keputusan pemilik proyek.

### Menyaring

Menurut hasil, jenis aksi, jenis sumber daya, dan rentang tanggal. Rentang dibaca sebagai
waktu setempat dan **mencakup seluruh hari yang dipilih** — memilih satu tanggal yang sama
untuk awal dan akhir tetap menampilkan aktivitas hari itu. Satu permintaan dibatasi 366
hari.

---

## 21. BATASAN YANG WAJIB DIPAHAMI

Bagian ini bukan penafian formalitas. Menyampaikannya terbuka justru yang membuat
klaim sistem ini dapat dipertahankan.

| Batasan | Keterangan |
|---|---|
| **Data sintetis** | Seluruh data adalah bangkitan, bukan data operasional Polres. Tidak ada identitas nyata |
| **Belum memakai model terlatih** | Prediksi berasal dari aturan berbobot. Seluruh faktor berlabel `RULE` |
| **Bobot dan ambang sudah ditetapkan, belum terbukti** | Versi `dummy-v1` berstatus `FINAL` sejak 9 September 2026. Ditetapkan berarti berlaku sebagai ketentuan, bukan berarti terbukti tepat — itu urusan evaluasi |
| **Prediksi bukan kepastian** | Menunjuk **wilayah dan rentang waktu**, bukan individu, dan bukan jaminan kejadian |
| **Bukan alat penindakan** | Keluaran sistem adalah bahan pertimbangan, bukan dasar tindakan terhadap seseorang |
| **Batas wilayah adalah perkiraan** | Bentuk pada peta diturunkan dari koordinat, bukan batas administratif resmi |

---
