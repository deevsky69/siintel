# 202 — Status wilayah dan imbauannya lewat bot (6 Desember 2026)

**Permintaan pemilik proyek, 6 Desember 2026:** bot WhatsApp SIGAP, selain membuat laporan,
dapat juga memperlihatkan status wilayah dan rekomendasinya.

## Yang sudah ada sebelumnya

- Rekomendasi untuk warga sudah tersedia sebagai **imbauan** (`/info <kelurahan>`, alias lama
  `/rekomendasi`; langganan `/langganan`; kiriman bulanan ke grup) — catatan 175 dan 182.
- Status wilayah baru ada di web (`/peta`, `GET /public/areas/summary`); di bot hanya berupa
  tautan (`/dasbor`).

## Yang ditambahkan

- Perintah **`/wilayah <kelurahan>`** (alias `/cekwilayah`; kata polos `wilayah` tanpa nama
  menjawab petunjuk). Berlaku di percakapan pribadi semua kanal (mesin percakapan bersama:
  WhatsApp WAHA/Meta/Twilio dan Telegram) dan di grup warga; di grup terdaftar cukup `/wilayah`.
- Jawaban: status wilayah → imbauan bulan depan (teks `/info` yang sama) → tautan peta.
- `GET /messaging/area-status?kelurahan=` (kunci bot). Teks disusun API
  (`citizen_advisory.render_area_status`), bot hanya menyandingkan.

## TECHNICAL DECISION

- **Tidak ada informasi baru yang dibuka.** Isi status wilayah = kartu kelurahan pada peta
  warga (keputusan 2 November 2026 butir 1): tingkat kasar, jumlah historis 12 bulan, rincian
  per jenis, nilai rasa aman. Endpoint memakai `published_summary`, sehingga persetujuan Humas
  per periode berlaku sama; sebelum disetujui tidak ada angka maupun tingkat yang keluar.
- Tingkat RENDAH/SEDANG/TINGGI tetap aturan tertil **PROPOSED**; teksnya menyebut begitu.
- "Rekomendasi" bagi warga tetap imbauan kehati-hatian, bukan rekomendasi operasional
  (fungsi/taktik kepolisian tetap hanya di `/ops`).
- Hanya bentuk bergaris miring yang menerima nama kelurahan, agar uraian laporan yang diawali
  kata "wilayah" tidak tertangkap sebagai perintah.
- Tidak ada perubahan basis data.

## Terbuka (keputusan pemilik proyek bila diinginkan)

- Imbauan pada `/wilayah` mengikuti `/info` (bulan **depan**). Bila yang diinginkan bulan
  berjalan, itu satu parameter di `core.area_reply`.
- WAHA tetap hanya untuk peragaan (keputusan 3 November 2026).

**Verifikasi.** Bot: `pytest` 50 lulus, `ruff`, `mypy`. API: `pytest` penuh pada basis data
sementara yang di-seed, `ruff`, `mypy`.

## Tambahan 6 Desember 2026 — sapaan pertama berisi daftar perintah

**USER DECISION.** Pemilik proyek: "ketika orang chat apa pun pertama kali, beri tahu perintah
apa saja yang bisa diakses." Di percakapan pribadi, pesan apa pun saat tidak ada laporan yang
sedang diisi (termasuk `/start` bawaan Telegram) dijawab `WELCOME` = salam + daftar perintah.
Sebelumnya pesan pertama langsung membuka alur laporan. Laporan kini dimulai dengan `/mulai`
atau `lapor`; pesan pembuka laporan ikut menyebut `/wilayah` dan `/bantuan`. Grup tidak berubah
(pesan biasa di grup tetap tidak dijawab). Keadaan percakapan hidup di memori, jadi "pertama
kali" berarti setiap kali tidak ada laporan berjalan — termasuk setelah laporan terkirim.

## Tambahan 6 Desember 2026 — memilih wilayah dari daftar

**USER DECISION.** Pemilik proyek: pengguna tidak mungkin hafal nama wilayah; bot harus
memberi tahu wilayah apa saja yang dapat dicek.

- Percakapan pribadi: `/wilayah` tanpa nama → pilih kecamatan → pilih kelurahan (tombol di
  Telegram, daftar bernomor di WhatsApp; pola yang sama dengan `/babin`). `/wilayah <kecamatan>`
  langsung ke daftar kelurahannya; nama yang tidak dikenal → daftar kecamatan. Nama yang
  sekaligus kelurahan dan kecamatan (mis. Jagakarsa) dibaca sebagai kelurahan.
- Grup (tanpa percakapan berlangkah): daftar teks kelurahan per kecamatan — seluruhnya bila grup
  belum terdaftar atau nama tidak dikenal, satu kecamatan bila yang diketik nama kecamatan.
- Daftar berasal dari `GET /public/report-options` (master lokasi); tidak ada endpoint baru.
- `/info` dan `/langganan` belum memakai daftar pilihan ini.
