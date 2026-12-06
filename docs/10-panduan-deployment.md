# PANDUAN DEPLOYMENT — PREDIKSI PRESISI

> Status: **BERLAKU** untuk Tahap E (`docs/09-rencana-menuju-paparan.md`) — TASK D-1 dan D-2.
> Pembaca yang dituju: pemilik proyek, bukan penghafal perintah Docker.
> Seluruh perintah ditulis lengkap dan boleh disalin apa adanya.

---

## 0. GAMBARAN SINGKAT — APA YANG SEBENARNYA DIPASANG

Tiga container aplikasi berjalan berdampingan, di belakang satu reverse proxy:

```text
                     Internet
                        │
                     HTTPS (443)
                        │
                        ▼
        ┌───────────────────────────────┐
        │  reverse proxy                │  ← satu-satunya yang terbuka ke internet
        │  (Traefik-nya Coolify)        │
        └───────────────┬───────────────┘
                        │  jaringan internal
                        ▼
        ┌───────────────────────────────┐
        │  web     — Next.js            │
        └───────────────┬───────────────┘
                        │
                        ▼
        ┌───────────────────────────────┐
        │  api     — FastAPI            │
        └───────────────┬───────────────┘
                        │
                        ▼
        ┌───────────────────────────────┐
        │  db      — PostgreSQL+PostGIS │
        └───────────────────────────────┘
```

Yang penting dipahami: **hanya reverse proxy yang dapat dihubungi dari internet.**
Database dan API tidak memiliki pintu ke luar sama sekali. Ini mungkin karena halaman web
memanggil API dari sisi server Next.js, bukan dari peramban pengunjung
(`apps/web/src/lib/api.ts`). Akibatnya token tidak pernah menyentuh peramban, dan tidak ada
alamat backend yang perlu dijaga.

Berkas yang mengatur semuanya:

| Berkas | Isi |
|---|---|
| `infra/docker/docker-compose.prod.yml` | susunan `db`, `api`, `web` — **tanpa** pintu masuk |
| `infra/docker/docker-compose.coolify.yml` | **JALUR A** — pintu masuk lewat Traefik-nya Coolify |
| `infra/docker/docker-compose.caddy.yml` | **JALUR B** — pintu masuk dengan Caddy sendiri |
| `infra/docker/Caddyfile` | aturan HTTPS dan header keamanan untuk JALUR B |
| `apps/api/Dockerfile` | cara image API dibangun |
| `apps/web/Dockerfile` | cara image web dibangun |
| `.env.production` | **seluruh nilai rahasia — tidak di-commit** |

---

## 1. MEMILIH JALUR — BACA INI LEBIH DAHULU

Berkas dasar `docker-compose.prod.yml` sengaja **tidak** memuat reverse proxy dan tidak
membuka satu port pun ke host. Pintu masuknya dipilih dengan menambahkan satu berkas.

### JALUR A — **INILAH YANG DIPAKAI SERVER DEMO**

Server ini **sudah menjalankan Coolify**, dan proxy bawaannya (`coolify-proxy`,
Traefik v3.6) sudah memegang port 80, 443, dan 8080. Fakta yang diperiksa langsung di
server, bukan dugaan:

```text
coolify-proxy   traefik:v3.6   0.0.0.0:80->80, 0.0.0.0:443->443, 0.0.0.0:8080->8080, 443/udp
coolify         coollabsio/coolify   0.0.0.0:8000->8080
coolify-db, coolify-redis, coolify-sentinel, coolify-realtime
predpol-db      postgis/postgis:17-3.5   127.0.0.1:5432->5432 ← database PENGEMBANGAN
```

```text
nama network milik proxy : coolify
entrypoint Traefik       : http (:80) dan https (:443)
penerbit sertifikat      : certificatesresolvers.letsencrypt (tantangan HTTP)
provider                 : docker, exposedbydefault=false
```

Tiga akibat yang menentukan seluruh susunan ini:

1. **Jangan pernah mengikat port 80 atau 443 ke host.** Container yang mencobanya tidak
   akan pernah menyala — port sudah dipakai. Karena itu JALUR A tidak memuat proxy
   sendiri sama sekali.
2. **Perutean diatur lewat label Traefik**, bukan lewat berkas konfigurasi proxy.
   Karena `exposedbydefault=false`, container yang tidak memasang `traefik.enable=true`
   memang tidak akan dirutekan — itulah sebabnya `api` dan `db` aman secara bawaan.
3. **Sertifikat HTTPS bukan urusan kita.** Traefik-nya Coolify yang menerbitkan dan
   memperbaruinya lewat resolver `letsencrypt`. Menambahkan certbot/acme sendiri untuk
   domain yang sama hanya akan membuat keduanya saling menggagalkan.

### JALUR B — server bersih tanpa Coolify

Disediakan untuk keadaan yang berbeda: server lain, pemindahan aplikasi, atau kebutuhan
menjalankan demo tanpa bergantung pada perangkat lunak pihak lain. Di jalur ini reverse
proxy-nya milik kita sendiri (Caddy), yang mengikat port 80 dan 443 dan mengurus
sertifikatnya sendiri.

**Menjalankan JALUR B di server demo ini akan gagal** dengan pesan
`bind: address already in use`. Itu bukan kerusakan, melainkan tanda bahwa jalur yang
dipilih salah.

### Ringkasan perbedaan perintah

| | JALUR A (dipakai) | JALUR B (alternatif) |
|---|---|---|
| Berkas tambahan | `docker-compose.coolify.yml` | `docker-compose.caddy.yml` |
| Port host yang diikat | tidak ada | 80, 443 |
| Penerbit sertifikat | Traefik-nya Coolify | Caddy |
| `ACME_EMAIL` di `.env.production` | tidak dipakai | wajib diisi |
| Network tambahan | `coolify` (sudah ada, `external`) | tidak ada |

---

## 2. PRASYARAT

### 2.1 Perangkat lunak

```bash
docker --version          # perlu Docker Engine 24 atau lebih baru
docker compose version    # perlu Compose v2
```

### 2.2 Hak akses Docker — sering terlewat

Perintah `docker` gagal dengan pesan berikut bila pengguna belum tergabung ke grup `docker`:

```text
permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
```

Perbaikannya:

```bash
sudo usermod -aG docker $USER
```

Lalu **keluar dan masuk kembali** ke server (`exit`, kemudian `ssh` lagi). Keanggotaan grup
baru berlaku pada sesi baru. Bila terpaksa harus bekerja pada sesi yang sedang berjalan,
setiap perintah dapat dibungkus:

```bash
sg docker -c "docker ps"
```

Periksa hasilnya:

```bash
docker info | grep -i "Server Version"
```

Bila baris versi server muncul, akses sudah benar.

### 2.3 Port — hanya relevan untuk JALUR B

JALUR A tidak mengikat port apa pun, jadi langkah ini dilewati.

Untuk JALUR B, port **80** dan **443** harus bebas dan terbuka di firewall:

```bash
sudo ss -lntp | grep -E ':80 |:443 '     # harus kosong
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

Port 80 tetap diperlukan meski situs berjalan di HTTPS: Let's Encrypt memakainya untuk
memverifikasi kepemilikan domain.

### 2.4 Sumber daya server

Perkiraan minimum yang wajar: **2 vCPU, 4 GB RAM, 20 GB disk**. Bagian yang paling haus
memori adalah `docker compose build`. Perlu diingat Coolify dan enam containernya sudah
memakai sebagian sumber daya server ini.

---

> ### ⚠ NGINX DI DEPAN MEMATIKAN SELURUH SERVER ACTION — belum diperbaiki di sisi nginx
>
> Sejak 7 September 2026 demo dilayani lewat **nginx pada mesin lain** (`202.56.161.114`),
> yang meneruskan permintaan ke server ini (`10.3.3.87`). Mesin itu **tidak dapat dihubungi
> dari server ini** — SSH-nya tertutup — sehingga perbaikan di bawah harus dikerjakan oleh
> yang memegangnya.
>
> **Gejalanya:** setiap tombol yang MENULIS gagal dengan HTTP 500 tanpa pesan apa pun di
> layar. Menyetujui rekomendasi, menerima peringatan, mentriase laporan, menerbitkan
> imbauan — semuanya. Setiap halaman yang hanya MEMBACA tetap normal, sehingga demo tampak
> sehat sepenuhnya. Keterangannya hanya ada di log container:
>
> ```text
> `x-forwarded-host` header with value `10.3.3.87` does not match `origin` header
> with value `sigap.awansurya.com` from a forwarded Server Actions request.
> ```
>
> Next membandingkan keduanya sebagai penangkal CSRF pada Server Action. nginx meneruskan
> alamat IP, peramban mengirim nama domain, keduanya tidak cocok, action dibatalkan.
>
> **Perbaikan di nginx** (`/etc/nginx/sites-available/…` pada mesin itu):
>
> ```nginx
> location / {
>     proxy_pass http://10.3.3.87:443;
>
>     # Dua baris inilah yang menentukan. Tanpa keduanya, nginx meneruskan alamat
>     # backend sebagai nama host, dan Next menolak SETIAP Server Action.
>     proxy_set_header Host              $host;
>     proxy_set_header X-Forwarded-Host  $host;
>
>     proxy_set_header X-Real-IP         $remote_addr;
>     proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
>     proxy_set_header X-Forwarded-Proto $scheme;
> }
> ```
>
> **Tambalan sementara yang sudah terpasang.** `apps/web/next.config.ts` mendaftarkan nama
> host publik pada `serverActions.allowedOrigins`, diteruskan sebagai build arg. Ini
> membuat demo berjalan tanpa menyentuh nginx, dan **tidak** melemahkan perlindungan CSRF —
> dibuktikan: permintaan dengan `Origin` palsu tetap dijawab 500, sedangkan yang sah lewat.
> Tambalan ini tetap perlu dicabut setelah nginx diperbaiki, agar hanya ada satu tempat
> yang menentukan asal yang sah.
>
> **Mendeteksinya:** `pnpm prod:periksa` — pemeriksaan ini dibuat justru karena kegagalan
> tersebut senyap selama entah berapa lama.

> ### ⚠ NGINX DEPAN: TIMPA `X-Forwarded-For`, JANGAN TAMBAH — 2 November 2026
>
> Pembatas laju kanal publik (laporan, ulasan, lacak LP, cek kendaraan) menghitung per
> alamat dari entri PERTAMA `X-Forwarded-For`. Bila nginx depan memakai
> `$proxy_add_x_forwarded_for`, pengirim dapat mengarang entri pertama dan melewati
> pembatas. Pasang pada blok `server` sigap:
>
> ```nginx
> proxy_set_header X-Forwarded-For $remote_addr;
> ```
>
> Tebakan PIN pada lacak laporan tetap terkunci per nomor LP (5 kali/jam) apa pun alamatnya.

> ### ✅ DOMAIN BERGANTI KE `sigap.awansurya.com` — 20 Oktober 2026 (sehari sebelumnya sempat `prediksi.awansurya.com`)
>
> Keputusan pemilik proyek. Seluruh rujukan domain (compose, skrip, Android, web, modul)
> diganti; `DOMAIN` pada `.env.production` disesuaikan; nginx depan sudah menyajikan
> sertifikat Let's Encrypt yang sah untuk nama ini. Insiden di bawah dengan demikian selesai.

> ### ⚠ SERTIFIKAT DI NGINX DEPAN TERTUKAR — 19 Oktober 2026 (selesai: domain diganti)
>
> Setelah deploy `31193ec`, pemeriksaan gagal pada langkah pertama padahal API sehat:
> nginx di `202.56.161.114` **tetap meneruskan** `sigap.awansurya.com` ke server ini
> (dengan `-k` menjawab 200, migrasi 0014), tetapi **menyajikan sertifikat
> `sigap.awansurya.com`** untuk nama `sigap.awansurya.com`. Peramban menolak, Android
> dan bot pun gagal. Tidak ada yang dapat diperbaiki dari server ini.
>
> **Perbaikan pada mesin nginx:** pastikan blok `server { server_name sigap.awansurya.com; }`
> memuat `ssl_certificate`/`ssl_certificate_key` miliknya sendiri (Let's Encrypt
> `sigap.awansurya.com`, bukan `sigap.awansurya.com`), lalu `nginx -t && systemctl
> reload nginx`. Penyebab yang lazim: blok `siintel` kehilangan dua baris itu saat domain
> `prediksi` ditambahkan, sehingga nginx memakai sertifikat *default server*.
> `scripts/periksa-produksi.sh` kini menyebut keadaan ini secara eksplisit.

> ### ⚠ IP PUBLIK BERUBAH — 7 September 2026
>
> IP publik server berganti dari `111.68.123.134` menjadi `202.56.161.114`, dan bersamaan
> dengan itu **penerusan port 8997 dan 8998 berhenti bekerja pada kedua alamat**. Port 8999
> (SSH) selamat. Aplikasinya sendiri tidak terpengaruh sama sekali — dari dalam server ia
> tetap menjawab 200.
>
> Dua hal yang perlu dikerjakan di luar server ini:
>
> 1. **Pasang kembali penerusan port** `8997 → 80` dan `8998 → 443` pada router, mengarah
>    ke alamat privat server ini.
> 2. **Ubah A record** `siintel` ke IP yang berlaku. Saat catatan ini ditulis ia masih
>    menunjuk `111.68.123.134`.
>
> Sertifikat sudah diterbitkan ulang mencakup **kedua** IP, jadi tidak perlu disentuh lagi
> apa pun alamat yang akhirnya dipakai. Menjalankan ulang
> `scripts/pasang-sertifikat-sendiri.sh` aman: CA-nya dipakai ulang, sehingga kedua APK
> tetap bekerja.
>
> **Kejadian ini adalah alasan terkuat memindahkan sistem ke server ber-IP publik sendiri.**
> Penerusan port pada IP dinamis akan terus putus tanpa peringatan, dan setiap kali putus
> gejalanya sama: aplikasi sehat sempurna, tetapi tidak dapat dijangkau siapa pun.

## 3. MENGARAHKAN DOMAIN KE SERVER

### 3.0 Keadaan jaringan server ini — diperiksa 1 September 2026

| Hal | Nilai |
|---|---|
| Alamat IP publik | `111.68.123.134` |
| Alamat mesin di jaringan lokal | `10.3.3.87` (privat, di belakang NAT) |
| Domain | `sigap.awansurya.com` → A record → `111.68.123.134` ✅ |
| `111.68.123.134:8999` | → SSH (port 22) |
| `111.68.123.134:8997` | → port **80** server ✅ terbukti tembus dari internet |
| `111.68.123.134:8998` | → port **443** server ✅ terbukti tembus dari internet |
| Port **80** dan **443** publik | ❌ **tidak** diteruskan |

Ketiganya diuji dari luar jaringan, bukan diduga. Yang membuktikan port 8998 terbuka
adalah jawaban `ERR_CERT_AUTHORITY_INVALID`: koneksi TLS **berhasil**, hanya
sertifikatnya yang belum tepercaya — kesalahan itu mustahil muncul bila port tertutup.

> **ufw bukan faktor di sini.** Docker memasang aturan iptables-nya sendiri pada rantai
> `DOCKER`, yang dilewati **sebelum** rantai `INPUT` tempat ufw bekerja. Port yang
> dipublish container karena itu tidak tertahan ufw. Konsekuensi lain: mengandalkan ufw
> untuk menutup port container adalah keliru — satu-satunya pengaman yang benar adalah
> mengikat port ke `127.0.0.1` di berkas compose (§12).

### 3.1 Alamat demo yang berlaku sekarang

```
https://sigap.awansurya.com:8998
```

`http://sigap.awansurya.com:8997` ikut bekerja dan mengalihkan ke alamat di atas.
Pengalihan itu **wajib menyebut nomor port** (`PUBLIC_HTTPS_PORT=8998` di
`.env.production`); tanpa itu Traefik mengalihkan ke port 443 yang tidak diteruskan,
dan situs tampak mati padahal hidup.

> **Peramban akan menampilkan peringatan keamanan**, dan itu memang belum bisa
> dihindari — lihat §3.2. Untuk melihat aplikasinya, lanjutkan lewat
> "Advanced / Lanjutkan ke situs". Setelah itu seluruh aplikasi berfungsi penuh,
> termasuk login: cookie sesi bertanda `Secure`, dan tanda itu terpenuhi karena
> sambungannya benar-benar HTTPS meskipun sertifikatnya belum tepercaya.

**HTTP polos bukan jalan keluar.** Menyajikan aplikasi di `http://…:8997` tanpa
pengalihan memang menampilkan halaman, tetapi login akan gagal tanpa pesan apa pun:
cookie `Secure` dibuang peramban pada sambungan tidak terenkripsi. Menurunkan tanda
`Secure` demi demo berarti mengirim kredensial dalam keadaan terbuka — tidak pantas
untuk sistem yang membawa data kamtibmas, bahkan pada prototipe.

### 3.2 Sertifikat lewat DNS-01 — bila tetap memakai penerusan port

> **Baca §3.2b lebih dulu.** Bila Anda memilih Cloudflare Tunnel, seluruh bagian ini
> tidak perlu dikerjakan: sertifikat disediakan Cloudflare, dan nomor port hilang dari
> alamat. Bagian ini tetap disimpan untuk keadaan ketika lalu lintas tidak boleh
> melewati pihak ketiga.

Let's Encrypt **selalu** menghubungi port **80** (tantangan HTTP-01) atau port **443**
(TLS-ALPN-01) pada domain yang diverifikasi. Nomor port itu tidak dapat diubah, dan
meneruskan `8997 → 80` tidak menolong: yang dihubungi Let's Encrypt tetap port 80 di
`111.68.123.134`, yang belum diteruskan ke mana pun.

Karena itu `certresolver` **sengaja tidak dipasang** pada susunan berjalan. Meminta
sertifikat selagi prasyaratnya belum ada bukan sekadar sia-sia: setiap kegagalan
terhitung pada batas Let's Encrypt (5 kegagalan per host per jam), sehingga justru
menunda sertifikat asli ketika portnya nanti dibuka.

Tiga jalan, berurut dari yang paling dianjurkan:

**Jalur yang berlaku untuk server ini: DNS-01.**

Server berbagi satu alamat IP publik dengan host lain, sehingga port 80 dan 443 pada
IP itu tidak dapat dialihkan ke mesin ini. Karena nomor port pada HTTP-01 dan
TLS-ALPN-01 tidak dapat diubah, keduanya gugur. Yang tersisa adalah **DNS-01**, dan
DNS-01 justru tidak peduli pada port sama sekali: Let's Encrypt hanya membaca satu
record TXT, tanpa satu pun sambungan masuk ke server.

Jadi jawabannya: **sertifikat Let's Encrypt tetap dapat diperoleh**, hanya jalannya
berbeda dari bawaan Coolify.

Nameserver `awansurya.com` adalah `ns1/ns2.domainesia.net`. acme.sh belum memiliki
plugin otomatis untuk DomaiNesia, sehingga record TXT dipasang sendiri lewat panel
dan perpanjangannya manual tiap 90 hari.

#### Langkah

**1. Minta nilai TXT** (di server):

```bash
~/.acme.sh/acme.sh --issue --dns -d sigap.awansurya.com \
  --server letsencrypt --yes-I-know-dns-manual-mode-enough-go-ahead-please
```

Keluarannya menyebut nama dan nilai record.

**2. Pasang record di panel DNS DomaiNesia:**

| Kolom | Isi |
|---|---|
| Tipe | `TXT` |
| Nama / Host | `_acme-challenge.siintel` |
| Nilai | nilai dari langkah 1 |
| TTL | terendah yang tersedia |

> Kolom "Nama" diisi **tanpa** `.awansurya.com` — panel menambahkannya sendiri.
> Nama lengkap yang harus terbentuk: `_acme-challenge.sigap.awansurya.com`.

**3. Tunggu penyebaran, lalu periksa:**

```bash
dig +short TXT _acme-challenge.sigap.awansurya.com @8.8.8.8
```

Biasanya beberapa menit. Jangan lanjut sebelum nilainya muncul — verifikasi yang
gagal terhitung pada batas Let's Encrypt.

**4. Terbitkan dan pasang:**

```bash
bash scripts/pasang-sertifikat.sh
```

Skrip itu menyelesaikan verifikasi, memasang sertifikat lewat **file provider**
Traefik (`/traefik/dynamic/`) yang memang sudah menyala pada proxy Coolify, lalu
menunjukkan penerbit sertifikat yang benar-benar disajikan. Resolver ACME milik
Coolify tidak disentuh, dan tidak ada berkas Coolify yang diubah — hanya tiga berkas
baru yang ditambahkan, dan menghapusnya mengembalikan keadaan semula.

Setelah itu `https://sigap.awansurya.com:8998` terbuka tanpa peringatan.

---

### 3.2b CLOUDFLARE TUNNEL — jalur yang dianjurkan untuk paparan

Pemetaan port tidak lazim meninggalkan dua gangguan yang keduanya terasa saat paparan:
alamat harus selalu ditulis `:8998`, dan peramban menyambut penguji dengan peringatan
keamanan. Cloudflare Tunnel menghapus keduanya sekaligus.

`cloudflared` membuka sambungan **keluar** ke jaringan Cloudflare, lalu lalu lintas
masuk mengalir balik lewat sambungan itu. Tidak ada port masuk yang dibutuhkan sama
sekali — pemetaan 8997/8998 menjadi tidak relevan, dan alamatnya menjadi
`https://sigap.awansurya.com` tanpa nomor port.

> **Ini menggantikan pekerjaan DNS-01 pada §3.2.** Sertifikat disediakan Cloudflare di
> tepi jaringan, jadi `scripts/pasang-sertifikat.sh` tidak perlu dijalankan dan record
> TXT `_acme-challenge.siintel` boleh dihapus. Jangan menjalankan keduanya bersamaan.

#### ⚠ Satu keputusan yang harus diambil sadar, bukan sekadar diikuti

Pada jalur ini, **TLS berakhir di Cloudflare**, bukan di server ini. Artinya lalu lintas
aplikasi — termasuk kredensial saat masuk — melewati infrastruktur pihak ketiga di luar
Polri dalam keadaan dapat dibaca oleh penyedia layanan tersebut.

| Keadaan | Pertimbangan |
|---|---|
| **Prototipe sekarang** | Data seluruhnya sintetis, tidak ada identitas nyata. Risikonya rendah |
| **Bila kelak memakai data nyata** | Ini menjadi persoalan klasifikasi dan kedaulatan data. **REQUIRES HUMAN / POLICY APPROVAL** — tidak dapat diputuskan secara teknis |

Bila jawabannya tidak boleh, jalan keluarnya adalah meminta ISP membuka port 80/443
apa adanya, lalu memakai `pnpm prod:up:tls` (§3.2). Susunan compose sengaja memisahkan
pintu masuk ke berkas tersendiri agar penggantian ini tidak membongkar aplikasi.

#### Sebelum memilih jalur ini: ada jalan yang jauh lebih murah

Kebuntuan DNS-01 pada §3.2 **bukan** karena zona `awansurya.com` menolak nama berawalan
garis bawah. Zona itu sudah memuat dua di antaranya — `_dmarc` dan `default._domainkey` —
dan keduanya terbaca normal. Yang menolak adalah **formulir tambah-record di panel
DomaiNesia**, yang menolaknya tanpa pesan galat sehingga tampak seolah tersimpan.

Artinya satu pesan ke dukungan DomaiNesia — *"tolong tambahkan record TXT
`_acme-challenge.siintel` pada zona awansurya.com"* — kemungkinan besar menyelesaikan
seluruh persoalan, tanpa memindahkan apa pun.

**Timbanglah itu lebih dulu.** Memindahkan nameserver sebuah domain yang membawa email
aktif, demi sebuah sertifikat, adalah menukar masalah kecil dengan risiko yang jauh lebih
besar. Jalur di bawah tetap layak — tetapi karena keuntungannya sendiri (tanpa nomor port,
perpanjangan otomatis), bukan sebagai jalan pintas dari kebuntuan tadi.

#### Langkah

**1. Daftarkan `awansurya.com` di Cloudflare**

Buat akun (paket gratis memadai), tambahkan situs `awansurya.com`, dan biarkan
Cloudflare memindai record DNS yang ada.

> ### ⚠ DOMAIN INI MEMBAWA EMAIL YANG SEDANG HIDUP
>
> Mengganti nameserver memindahkan **seluruh** `awansurya.com`, bukan hanya subdomain
> ini. Record yang tidak ikut tersalin akan mati begitu nameserver berpindah.
>
> Pada domain ini taruhannya lebih tinggi daripada biasanya: `_dmarc` berbunyi
> **`p=reject`**. Artinya bila SPF atau DKIM tidak ikut berpindah dengan benar, email
> yang Anda kirim **ditolak mentah-mentah** oleh penerima — bukan sekadar masuk folder
> spam, dan tanpa pemberitahuan kepada Anda.
>
> Inventaris zona per 2 September 2026, hasil pembacaan langsung dari
> `ns1.domainesia.net`. Cocokkan baris demi baris di Cloudflare **sebelum** langkah 2:
>
> | Nama | Tipe | Isi | Proxy Cloudflare |
> |---|---|---|---|
> | `awansurya.com` | A | `203.135.178.8` | terserah |
> | `awansurya.com` | MX | `0 mx.mailspace.id.` | **tidak bisa diproxy** |
> | `awansurya.com` | TXT | `v=spf1 a mx include:relay.mailchannels.net ~all` | — |
> | `www` | CNAME | `awansurya.com` | terserah |
> | `ftp` | CNAME | `awansurya.com` | **DNS only** |
> | `mail` | A | `103.147.154.136` | **DNS only** — wajib |
> | `_dmarc` | TXT | `v=DMARC1; p=reject; rua=mailto:dmarc@awansurya.com` | — |
> | `default._domainkey` | TXT | kunci DKIM (panjang, tersimpan sebagai **dua potongan**) | — |
> | `siintel` | A | `111.68.123.134` | **hapus** — digantikan terowongan pada langkah 5 |
>
> Tiga hal yang paling sering merusak email pada perpindahan seperti ini:
>
> 1. **`mail.awansurya.com` ikut diproxy** (awan jingga). Server surat tidak berbicara
>    HTTP, jadi memproxynya memutus pengiriman. Pastikan abu-abu, **DNS only**.
> 2. **DKIM terpotong.** Kuncinya melebihi 255 karakter sehingga disimpan sebagai dua
>    string. Sebagian panel menyalinnya menjadi satu baris yang terpotong di tengah, dan
>    tanda tangannya lalu selalu gagal. Bandingkan panjangnya, bukan hanya awalannya.
> 3. **Perpindahan dilakukan sebelum daftarnya dicocokkan.** Setelah nameserver berganti,
>    Anda tidak lagi bisa membaca zona lama untuk membandingkan.
>
> Salin dulu inventaris di atas ke tempat yang aman. Setelah nameserver berpindah, daftar
> di DomaiNesia tidak lagi menjadi acuan.

**2. Ganti nameserver di DomaiNesia**

Cloudflare memberi dua nameserver. Pasang keduanya di panel DomaiNesia menggantikan
`ns1/ns2.domainesia.net`. Aktivasi biasanya beberapa menit sampai beberapa jam.

**3. Buat tunnel**

Di dasbor Cloudflare: **Zero Trust → Networks → Tunnels → Create a tunnel** →
pilih **Cloudflared** → beri nama, misalnya `siintel-jaksel`.

Cloudflare menampilkan perintah instalasi yang memuat **token**. Ambil **hanya token**
itu — bagian panjang setelah `--token`.

> Token ini rahasia: pemegangnya dapat menyambungkan terowongan atas nama Anda.
> **Jangan pernah mengirimkannya lewat percakapan, chat, atau email.** Tempelkan
> langsung di server.

**4. Simpan token di server**

Sunting `.env.production` di server, isi barisnya:

```bash
CLOUDFLARE_TUNNEL_TOKEN=<tempel token di sini>
```

**5. Tentukan tujuan terowongan**

Masih di halaman tunnel, buka tab **Public Hostname** → **Add a public hostname**:

| Kolom | Isi |
|---|---|
| Subdomain | `siintel` |
| Domain | `awansurya.com` |
| Type | `HTTP` |
| URL | `coolify-proxy:80` |

Cloudflare akan membuat sendiri record DNS untuk `sigap.awansurya.com`. Bila sudah ada
record A lama yang menunjuk `111.68.123.134`, **hapus** — record itu tidak lagi dipakai.

> Tujuannya `coolify-proxy:80`, bukan `web:3000`, supaya lalu lintas tetap melewati
> Traefik dan memakai header keamanan yang sama seperti jalur lain.

**6. Nyalakan**

```bash
pnpm prod:up:tunnel
```

Periksa sambungannya:

```bash
pnpm prod:tunnel:logs
```

Baris yang dicari berbunyi `Registered tunnel connection` — biasanya empat sambungan ke
pusat data Cloudflare terdekat.

**7. Tegakkan HTTPS di sisi Cloudflare**

Pengalihan HTTP→HTTPS milik Traefik **dimatikan** pada jalur ini (bila menyala, ia akan
memantulkan permintaan ke `:8998` dan terowongan menjadi tidak berguna). Penegakannya
berpindah ke Cloudflare:

**SSL/TLS → Edge Certificates → Always Use HTTPS: On**

**8. Buka dan pastikan**

```
https://sigap.awansurya.com
```

Tanpa nomor port, tanpa peringatan sertifikat.

#### Setelah terowongan bekerja

- **Cabut penerusan port 8997 dan 8998 di router.** Membiarkannya berarti aplikasi tetap
  dapat dijangkau lewat jalur bersertifikat tidak sah — jalur itu akan membingungkan
  siapa pun yang menemukannya, dan tidak ada lagi gunanya.
- `PUBLIC_HTTPS_PORT` di `.env.production` menjadi tidak terpakai.
- Record TXT `_acme-challenge.siintel` boleh dihapus.

#### Bila terowongan bermasalah

| Gejala | Sebab yang paling mungkin |
|---|---|
| Log berhenti di `Unauthorized` | Token salah tersalin — pastikan hanya bagian setelah `--token`, tanpa spasi |
| `error="dial tcp: lookup coolify-proxy"` | Container `cloudflared` tidak berada di network `coolify` |
| Cloudflare menjawab **502** | Traefik menerima permintaan tetapi tidak ada router yang cocok — periksa `DOMAIN` di `.env.production` |
| Cloudflare menjawab **1033** | Terowongan tidak tersambung; periksa `pnpm prod:tunnel:logs` |
| Halaman berputar-putar mengalihkan | `docker-compose.cloudflare.yml` tidak ikut disertakan, sehingga pengalihan ke `:8998` masih menyala |

### 3.3 Melihat aplikasi tanpa peringatan sertifikat

Selama sertifikat sah belum ada, tampilan paling bersih justru lewat terowongan SSH
yang sudah Anda punya. Di server:

```bash
pnpm prod:preview
```

Berkas `infra/docker/docker-compose.preview.yml` membuka `web` **hanya pada 127.0.0.1**
server — tidak ke jaringan, tidak ke internet. Lalu dari komputer Anda:

```bash
ssh -p 8999 -L 3000:127.0.0.1:3000 kim@111.68.123.134
```

dan buka `http://localhost:3000`. Tidak ada peringatan sertifikat, dan login tetap
berfungsi karena peramban memperlakukan `localhost` sebagai asal tepercaya sehingga
cookie `Secure` tetap diterima.

Setelah sertifikat sah terpasang, tutup lubang pratinjau:

```bash
pnpm prod:preview:off
```

---

## 4. MENYIAPKAN `.env.production`

### 4.1 Menyalin berkas contoh

Dari akar repository (`/home/kim/siintel`):

```bash
cp .env.production.example .env.production
chmod 600 .env.production
```

`chmod 600` membuat berkas hanya dapat dibaca pemiliknya. Berkas ini memuat kata sandi
database dan kunci sesi.

### 4.2 Membuat nilai acak

Jalankan dua perintah berikut dan **simpan keluarannya**:

```bash
# Kata sandi database — huruf dan angka saja
openssl rand -hex 24

# Kunci penanda tangan sesi (JWT_SECRET) — jauh lebih panjang dari 32 byte
openssl rand -base64 48
```

Bila `openssl` tidak tersedia:

```bash
python3 -c "import secrets; print(secrets.token_hex(24))"
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
```

**Mengapa panjang itu penting.** API sengaja **menolak menyala** bila `JWT_SECRET` kosong
atau lebih pendek dari 32 byte saat `APP_ENV=production`
(`apps/api/src/prediksi_presisi_api/config.py`). Kunci pendek membuat tanda tangan token
dapat ditebak (RFC 7518 §3.2). Container yang gagal start di sini adalah pengaman yang
bekerja, bukan kerusakan. Pesannya berbunyi:

```text
RuntimeError: JWT_SECRET wajib diisi pada lingkungan produksi.
```

**Mengapa kata sandi database harus huruf dan angka saja.** Nilai itu disusun menjadi URL
koneksi di dalam compose. Tanda seperti `@ : / # ?` akan memutus URL tersebut.

### 4.3 Mengisi berkas

```bash
nano .env.production
```

Yang wajib diisi:

| Variabel | Isi |
|---|---|
| `DOMAIN` | nama domain tanpa `https://`, mis. `prediksipresisi.id` |
| `POSTGRES_PASSWORD` | keluaran `openssl rand -hex 24` |
| `JWT_SECRET` | keluaran `openssl rand -base64 48` |
| `DEMO_REFERENCE_TIME` | lihat peringatan di bawah |
| `DISPLAY_DATA_UNTIL` | `2025-12-31` — layar hanya memuat kejadian sampai tanggal ini (keputusan 4 Oktober 2026); kosong = tanpa batas |
| `ACME_EMAIL` | **hanya untuk JALUR B**; boleh dikosongkan pada JALUR A |
| `MESSAGING_API_KEY` | kunci bersama API ⇄ bot; dibuat `scripts/pasang-kanal-perpesanan.sh`. Kosong = kanal perpesanan tidak aktif |
| `TELEGRAM_BOT_TOKEN` | token dari @BotFather; kosong = bot Telegram tidak dijalankan |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_WHATSAPP_FROM`, `TWILIO_WEBHOOK_URL` | WhatsApp lewat Twilio (Sandbox untuk peragaan); diisi `scripts/pasang-kanal-perpesanan.sh` |
| `WAHA_BASE_URL`, `WAHA_API_KEY`, `WAHA_SESSION`, `WAHA_WEBHOOK_HMAC_KEY` | WhatsApp lewat WAHA — klien tidak resmi, **peragaan saja** dengan nomor cadangan (§6b.2c); diisi `WAHA=peragaan bash scripts/pasang-kanal-perpesanan.sh` |
| `WHATSAPP_ACCESS_TOKEN`, `WHATSAPP_PHONE_NUMBER_ID`, `WHATSAPP_APP_SECRET`, `WHATSAPP_VERIFY_TOKEN` | dari Meta Business Suite (App Secret dari pengaturan aplikasi Meta; dipakai memverifikasi tanda tangan webhook); kosong = kanal WhatsApp tidak dijalankan |

**Peringatan tentang `DEMO_REFERENCE_TIME`.** Data asli Pusiknas berposisi 29 September 2026
(kejadian terakhir 28 September). Bila dibiarkan kosong, aplikasi memakai waktu server yang
sebenarnya, sehingga panel "24 jam terakhir" membaca rentang sesudah data berakhir dan
tampak **kosong**. Isi dengan posisi data:

```text
DEMO_REFERENCE_TIME=2026-01-01T00:00:00+07:00
DISPLAY_DATA_UNTIL=2025-12-31
```

Sejak 4 Oktober 2026 aplikasi berdiri di **awal 2026**: layar memuat kejadian sampai
31 Desember 2025, dan kejadian 2026 hanya dibaca pencocokan rencana patroli serta evaluasi
mundur. (1–3 Oktober 2026 nilainya `2026-09-29T00:00:00+07:00`; sampai 30 September 2026
`2025-12-31T21:00:00+07:00`, akhir dataset sintetis.) Pemindahannya ke produksi:
`bash scripts/terapkan-awal-2026-produksi.sh`.

Aplikasi menyatakan terbuka di antarmuka bahwa waktu acuan sedang dipakai — ini transparansi
yang disengaja (`services/clock.py`), dan justru itu yang membuat klaim tetap dapat
dipertanggungjawabkan saat ditanya penguji.

Simpan dengan `Ctrl+O`, `Enter`, lalu keluar dengan `Ctrl+X`.

### 4.4 Memeriksa isian tanpa menjalankan apa pun

```bash
docker compose --env-file .env.production \
  -f infra/docker/docker-compose.prod.yml \
  -f infra/docker/docker-compose.coolify.yml config >/dev/null && echo "Konfigurasi terbaca dengan benar."
```

Bila ada variabel wajib yang belum diisi, perintah ini berhenti dan menyebut namanya.

---

## 5. MENJALANKAN

Seluruh perintah di bawah dijalankan **dari akar repository**.

Karena setiap perintah selalu memerlukan tiga argumen yang sama, simpan singkatannya sekali
di awal sesi:

```bash
cd /home/kim/siintel

# JALUR A — server demo ini
alias predpol='docker compose --env-file .env.production -f infra/docker/docker-compose.prod.yml -f infra/docker/docker-compose.coolify.yml'

# JALUR B — server bersih tanpa Coolify (JANGAN dipakai di server demo)
# alias predpol='docker compose --env-file .env.production -f infra/docker/docker-compose.prod.yml -f infra/docker/docker-compose.caddy.yml'
```

> `alias` hanya berlaku selama sesi terminal itu. Bila sudah ada script di `package.json`
> (lihat §12), gunakan `pnpm prod:up` dan seterusnya sebagai gantinya.

### 5.1 Membangun image

```bash
predpol build
```

Pembangunan pertama memakan waktu beberapa menit karena mengunduh dependensi Python dan
Node. Pembangunan berikutnya jauh lebih cepat.

### 5.2 Menyalakan

```bash
predpol up -d
```

`-d` berarti berjalan di latar belakang; terminal dapat ditutup tanpa mematikan aplikasi.

### 5.3 Memeriksa kondisi

```bash
predpol ps
```

Kolom `STATUS` untuk `db` dan `api` harus menunjukkan `healthy`. Bila `web` masih
`starting`, tunggu sekitar 20 detik lalu ulangi.

Pastikan pula container `web` benar-benar tersambung ke jaringan proxy:

```bash
docker network inspect coolify --format '{{range .Containers}}{{.Name}} {{end}}'
```

Nama `predpol-prod-web` harus muncul di antara container Coolify. Bila tidak, Traefik tidak
akan pernah melihatnya.

### 5.4 Sertifikat HTTPS

Pada JALUR A, penerbitan sertifikat dikerjakan Traefik-nya Coolify dan berlangsung otomatis
saat permintaan HTTPS pertama untuk domain tersebut tiba. Bila situs belum dapat dibuka,
lihat log proxy milik Coolify — bukan log aplikasi kita:

```bash
docker logs --tail 100 coolify-proxy
```

### 5.5 Membuka aplikasi

```text
https://DOMAIN-ANDA
```

Pada tahap ini halaman masuk sudah tampil, tetapi **belum ada data dan belum ada akun yang
dapat dipakai**. Lanjut ke §6.

### 5.6 Alternatif: mendaftarkan aplikasi lewat antarmuka Coolify

Cara di atas menjalankan compose secara langsung; Traefik mengenalinya dari label, dan itu
sudah cukup. Bila lebih nyaman mengelola lewat antarmuka Coolify (menambahkan domain,
tombol redeploy, riwayat deployment), aplikasi ini juga dapat didaftarkan sebagai resource
bertipe **Docker Compose** di Coolify, dengan `.env.production` disalin ke bagian
Environment Variables miliknya. Pada cara itu Coolify yang menuliskan label dan domainnya
sendiri, sehingga `docker-compose.coolify.yml` tidak perlu diikutkan.

Untuk paparan, cara langsung pada §5.1–5.3 lebih sedikit bagiannya, jadi lebih sedikit pula
yang dapat salah.

---

## 6. MIGRATION DAN SEED DI SERVER

Dijalankan **satu kali** setelah menyala pertama, dan diulang hanya bila database dikosongkan.

### 6.1 Membuat struktur tabel

```bash
predpol exec api alembic upgrade head
```

> Seluruh perintah pada bab ini juga tersedia sebagai script pnpm, yang sudah
> membawa `--env-file` dan kedua berkas compose: `pnpm prod:migrate`,
> `pnpm prod:seed`, `pnpm prod:password -- demo.pimpinan`, `pnpm prod:users`,
> `pnpm prod:up`, `pnpm prod:ps`, `pnpm prod:logs`. Pakai yang mana pun yang
> lebih nyaman — keduanya menjalankan hal yang persis sama.

Perintah ini membuat 20 tabel, ekstensi PostGIS, seluruh constraint, index, dan trigger.
Aman diulang: migration yang sudah diterapkan akan dilewati.

Periksa hasilnya:

```bash
predpol exec api alembic current
```

### 6.2 Mengisi data

**Data asli (sejak 30 September 2026).** Seluruh langkah — cadangan, migrasi 0010,
pengosongan data sintetis, seed data asli, mesin penilaian/prediksi/publikasi, evaluasi
mundur, pemeriksaan — ada pada satu skrip yang berhenti meminta ketikan `LANJUT` sebelum
langkah yang tidak dapat dibatalkan:

```bash
bash scripts/terapkan-data-asli-produksi.sh
```

Prasyaratnya: berkas resmi di `data/raw/` (tidak pernah masuk repo), `data/processed/`
dibangun oleh `scripts/import/pusiknas.py`, dan `.env.production` berisi
`DEMO_REFERENCE_TIME` posisi data. Compose produksi memasang `data/processed/` ke
container API (baca-saja) agar seed dapat dijalankan di dalamnya:

```bash
predpol exec api python -m prediksi_presisi_api.seeding --source processed all
```

**Data sintetis (sebelum 30 September 2026 — hanya untuk lingkungan uji):**

```bash
predpol exec api python -m prediksi_presisi_api.seeding all
```

Perintah ini memuat seluruh data sintetis dari `data/sample/` — lokasi, kejadian, prediksi,
peringatan, rekomendasi, keputusan, dan data evaluasi. Ringkasan jumlah baris per tabel akan
ditampilkan di akhir.

### 6.2b Mengubah konfigurasi memerlukan pembangunan ulang image API

Berkas di `config/` — katalog permission, bobot risiko, ambang, taksonomi — **ikut
dipanggang ke dalam image API**, bukan dibaca dari repositori saat berjalan.

Konsekuensinya mudah terlewat dan membingungkan: menyunting
`config/rbac/permissions.yaml` lalu menjalankan seed di server **tidak mengubah apa pun**.
Seed membaca berkas di dalam container, yang masih berisi versi lama, sehingga
keluarannya melaporkan "sudah ada" untuk semuanya dan tidak ada satu pun kewenangan yang
berpindah.

Urutan yang benar setelah mengubah berkas `config/`:

```bash
pnpm prod:build        # atau: predpol build api
pnpm prod:up
pnpm prod:migrate      # bila schema ikut berubah
predpol exec api python -m prediksi_presisi_api.seeding master
```

Baris terakhir yang membuktikan berhasil berbunyi seperti ini — perhatikan catatan dalam
kurung siku, yang hanya muncul bila ada yang benar-benar berpindah:

```text
role_permissions     +1      (sudah ada: 100)  [cakupan diperbarui: 0, pemberian dicabut: 1]
```

Bila catatan itu tidak muncul padahal Anda baru saja mengubah kewenangan, image-nya belum
dibangun ulang.

---

### 6.3 Memastikan berhasil

```bash
predpol exec api python -m prediksi_presisi_api.cli list-users
```

Enam akun demo harus muncul, seluruhnya dengan kredensial **`terkunci`**. Itu memang
disengaja — lanjut ke §7.

---

## 6b. KANAL PERPESANAN — BOT TELEGRAM (DAN WHATSAPP)

Ditambahkan 8 Oktober 2026. Kontainer `predpol-prod-bot` dibangun dari `apps/bot` dan ikut
dinyalakan `deploy-produksi.sh`; tanpa token ia menyala tetapi diam.

### 6b.1 Telegram

1. Di Telegram, buka **@BotFather** → `/newbot` → beri nama (mis. *LAPOR PRESISI*) dan
   username (harus berakhiran `bot`). BotFather memberi **token**.
2. Di server:

```bash
TELEGRAM_BOT_TOKEN='123456789:AA...' bash scripts/pasang-kanal-perpesanan.sh
bash scripts/deploy-produksi.sh
```

   Skrip pertama membuat `MESSAGING_API_KEY` bila belum ada dan menyimpan token ke
   `.env.production` tanpa mencetaknya. Deploy membangun kontainer bot dan memulai ulang API
   dengan kunci itu.
3. Uji: buka bot di Telegram, ketik `/mulai`. Laporan yang terkirim tampil di **Laporan
   Masyarakat** seperti laporan web, dengan `channel: TELEGRAM` pada audit.
4. Kabar perkembangan: ketika petugas mengubah status laporan, bot mengirim pesan ke
   percakapan asal dalam ≤30 detik (`NOTIFY_INTERVAL_SECONDS`).

Telegram memakai *long polling*: bot yang menghubungi Telegram, bukan sebaliknya. Tidak ada
port atau rute publik yang dibuka.

### 6b.2 WhatsApp (setelah akun bisnis Meta ada)

Syarat di luar kode: akun Meta Business terverifikasi atas nama lembaga, nomor telepon khusus
yang didaftarkan ke WhatsApp Business Platform, dan metode pembayaran (biaya per percakapan).
Setelah ada, dari Meta Business Suite → WhatsApp → API Setup ambil **access token** (yang
permanen, dari system user) dan **phone number id**, lalu:

```bash
WHATSAPP_ACCESS_TOKEN='...' WHATSAPP_PHONE_NUMBER_ID='...' WHATSAPP_APP_SECRET='...' \
  bash scripts/pasang-kanal-perpesanan.sh
bash scripts/deploy-produksi.sh
```

App Secret (Meta for Developers → aplikasi → Settings → Basic) wajib: setiap POST webhook
dicocokkan tanda tangannya (`X-Hub-Signature-256`) sebelum dibaca, dan kanal menolak
berjalan tanpanya — tanpa itu siapa pun yang tahu alamat webhook dapat mengirim pesan palsu
atas nama nomor mana pun.

Skrip membuat `WHATSAPP_VERIFY_TOKEN`. Daftarkan webhook di Meta:
`https://<domain>/webhook/whatsapp` dengan verify token itu, dan langganan field `messages`.
Rute `/webhook/whatsapp` menuju kontainer bot ditambahkan `docker-compose.coolify.yml`.

### 6b.2b WhatsApp lewat Twilio Sandbox — untuk peragaan tanpa akun bisnis Meta

Ditambahkan 9 Oktober 2026 karena onboarding langsung ke Meta memblokir akun baru. Twilio
adalah penyedia resmi WhatsApp; **Sandbox for WhatsApp**-nya gratis pada akun percobaan dan
tidak menuntut akun bisnis Meta. Mekanismenya:

```text
peserta ──"join <dua-kata>"──▶ nomor sandbox Twilio ──POST /webhook/twilio──▶ bot ──REST Twilio──▶ peserta
```

1. Daftar di https://www.twilio.com/try-twilio (akun percobaan). Di Console salin
   **Account SID** dan **Auth Token** (halaman muka Console).
2. Console → **Messaging** → **Try it out** → **Send a WhatsApp message**. Di sana ada nomor
   sandbox dan kata kunci `join <dua-kata>`; kirim pesan itu dari WhatsApp Anda ke nomor
   tersebut (peserta lain melakukan hal yang sama — ini syarat sandbox).
3. Di server:

```bash
TWILIO_ACCOUNT_SID='AC...' TWILIO_AUTH_TOKEN='...' bash scripts/pasang-kanal-perpesanan.sh
bash scripts/deploy-produksi.sh
```

4. Kembali ke Twilio: tab **Sandbox settings**, isi *When a message comes in* dengan
   `https://<domain>/webhook/twilio`, metode **HTTP POST**, simpan.
5. Dari WhatsApp kirim `mulai` ke nomor sandbox.

Batas sandbox: nomor milik Twilio; keanggotaan `join` kedaluwarsa 72 jam tanpa pesan;
tanpa tombol (pilihan dijawab nomor); kabar perkembangan hanya sampai dalam 24 jam sejak
pesan terakhir pelapor. Setiap POST diverifikasi tanda tangan `X-Twilio-Signature`
(HMAC-SHA1 dengan Auth Token atas URL `TWILIO_WEBHOOK_URL`); URL itu harus **persis** sama
dengan yang didaftarkan di Twilio, termasuk tanpa garis miring akhir.

### 6b.2c WhatsApp lewat WAHA — PERAGAAN SAJA, klien tidak resmi, nomor cadangan

Ditambahkan 3 November 2026 atas keputusan pemilik proyek (pilihan A, lihat `docs/01` §19).
**WAHA** (WhatsApp HTTP API, https://github.com/devlikeapro/waha, Apache-2.0) membungkus
klien WhatsApp Web **tidak resmi** menjadi REST API yang dijalankan sendiri. Meta tidak
mengizinkan klien tidak resmi dan dapat memblokir nomornya kapan saja, karena itu:

- **hanya untuk peragaan dan uji coba internal**, dengan **nomor cadangan** (kartu prabayar
  khusus), **bukan** nomor resmi Polres dan **bukan** kanal warga umum;
- kontainer WAHA hanya hidup di jaringan internal (tanpa port ke host, tanpa rute Traefik);
- kanal resmi untuk warga tetap §6b.2 (Cloud API) atau Twilio.

```text
pelapor ──WhatsApp──▶ nomor cadangan (sesi WAHA) ──POST http://bot:8080/webhook/waha──▶ bot ──REST WAHA──▶ pelapor
```

Yang berbeda dari Twilio: nomornya milik sendiri, peserta tidak perlu `join`, tidak ada
jendela 24 jam, tidak ada biaya per percakapan. Yang sama: tidak ada tombol (pilihan dijawab
nomor), lokasi lewat ikon lampiran → Lokasi.

1. Siapkan nomor cadangan pada ponsel yang terpasang WhatsApp.
2. Di server:

```bash
WAHA=peragaan bash scripts/pasang-kanal-perpesanan.sh   # membuat WAHA_API_KEY, WAHA_WEBHOOK_HMAC_KEY
bash scripts/deploy-produksi.sh                         # menyalakan layanan `waha` (profile) lalu bot
```

   Bot membuat sesi WAHA sendiri saat menyala (`POST /api/sessions`, webhook `message` dengan
   kunci HMAC); konfigurasi sesi yang sudah ada tidak ditimpa.
3. Pasangkan nomor: `bash scripts/waha-qr.sh` menyimpan kode QR ke `.waha-qr.png` (berlaku
   ±20 detik). Salin ke komputer Anda, buka, lalu pindai dari WhatsApp nomor cadangan →
   *Perangkat tertaut* → *Tautkan perangkat*. Ulangi skrip bila QR kedaluwarsa; status
   `WORKING` berarti terpasang. Kredensial sesi tersimpan di volume `waha-sessions`, jadi
   QR tidak perlu dipindai ulang setelah `deploy-produksi.sh` berikutnya.
4. Dari WhatsApp lain kirim `mulai` ke nomor cadangan.

Keamanan: setiap POST webhook diverifikasi tanda tangan `X-Webhook-Hmac` (HMAC-SHA512
heksadesimal atas isi mentah, kunci `WAHA_WEBHOOK_HMAC_KEY`) sebelum dibaca; kunci API WAHA
hanya dikirim ke host `waha`; media hanya diunduh dari host itu. Bot membalas saja (tidak
pernah memulai percakapan) dan mengirim *seen* sebelum menjawab — dua anjuran WAHA untuk
mengurangi risiko pemblokiran; kabar perkembangan dikirim ke pelapor yang sudah bercakap.

Grup warga (4 November 2026): masukkan nomor cadangan ke grup WhatsApp kelurahan (anggota:
perwakilan RT/RW, Babin), lalu dari dalam grup ketik `/daftar <nama kelurahan>` — kelurahan
itu harus sudah punya kontak di `/ops/babin`. Sejak itu imbauan kehati-hatian bulan berjalan
dikirim otomatis pada pemeriksaan pertama setiap bulan baru (tanpa persetujuan — keputusan
10 November 2026), dan `/info` di grup membalas imbauan bulan depan; `/wilayah` membalas status wilayah kelurahan itu beserta imbauannya (catatan 202). Teks imbauan: `config/recommendation/citizen-advice.yaml`.

Mematikan: hapus `WAHA_API_KEY` dari `.env.production`, lalu
`docker compose … stop waha` dan deploy ulang; sesi di ponsel dicabut lewat *Perangkat tertaut*.

Variabel: `WAHA_BASE_URL` (`http://waha:3000`), `WAHA_API_KEY`, `WAHA_SESSION` (`default`),
`WAHA_WEBHOOK_HMAC_KEY`, opsional `WAHA_IMAGE` (bawaan `devlikeapro/waha:noweb`, mesin tanpa
Chromium; sematkan tag versi untuk peragaan yang stabil).

### 6b.3 Yang disimpan dari pelapor

Hanya kanal dan pengenal percakapan (`citizen_report_contacts`), untuk mengirim kabar. Pada
WhatsApp pengenal itu nomor telepon — data pribadi — dan tidak tampil pada layar petugas mana
pun. Menghapus satu baris tabel itu menghentikan kabar tanpa menyentuh laporannya.

## 7. MENETAPKAN PASSWORD AKUN DEMO

### 7.1 Mengapa akun sengaja terkunci

Berkas seed **tidak pernah memuat password**. Akun hasil seed berstatus terkunci sampai
password ditetapkan langsung di server. Dengan begitu tidak ada satu pun kredensial yang
tersimpan di repository, dan tidak ada password bawaan yang diam-diam terbawa ke instalasi
mana pun.

> ### ⚠ WAJIB SEBELUM DIBUKA KE PUBLIK
>
> **Password produksi sudah ditetapkan acak** dan tersimpan di
> `~/siintel-demo-passwords.txt` pada server (mode 600, hanya dapat dibaca pemiliknya).
> Nilainya tidak pernah ditampilkan di percakapan kerja maupun masuk repository.
> Tetap ganti sebelum paparan resmi bila berkas itu pernah disalin ke tempat lain.
>
> Password uji **`Paparan#Sespimma2026`** dipakai pada database **pengembangan** untuk
> akun `demo.pimpinan`, `demo.polsek`, dan `demo.analyst`. Nilai itu sudah tertulis
> dalam percakapan kerja, jadi harus dianggap **sudah bocor**: jangan pernah dipakai
> di server ini, dan gantilah juga di database pengembangan bila mesinnya dapat
> dijangkau dari luar. Gunakan nilai baru yang berbeda untuk setiap akun.

### 7.2 Menetapkan password

Untuk setiap akun, jalankan:

```bash
predpol exec api python -m prediksi_presisi_api.cli set-password demo.pimpinan
```

Perintah akan meminta password dua kali. **Ketikan tidak terlihat di layar** — itu normal,
bukan keyboard yang mati. Password minimal 12 karakter.

Ulangi untuk kedelapan akun (termasuk `demo.kbo` dan `demo.humas` sejak migrasi 0029) (`demo.kasat` dikunci migrasi 0023 dan dihidupkan lagi migrasi 0026,
17 November 2026 — sampai kata sandinya ditetapkan di sini, akun itu belum dapat dipakai masuk):

```bash
predpol exec api python -m prediksi_presisi_api.cli set-password demo.pimpinan
predpol exec api python -m prediksi_presisi_api.cli set-password demo.commandcenter
predpol exec api python -m prediksi_presisi_api.cli set-password demo.analyst
predpol exec api python -m prediksi_presisi_api.cli set-password demo.fungsi
predpol exec api python -m prediksi_presisi_api.cli set-password demo.polsek
predpol exec api python -m prediksi_presisi_api.cli set-password demo.admin
```

> **Hubungannya dengan `pnpm user:password`.** Keduanya memanggil program yang sama,
> `prediksi_presisi_api.cli set-password`. Bedanya hanya tempat: `pnpm user:password`
> dijalankan dari mesin pengembangan terhadap database pengembangan, sedangkan di server
> produksi database sengaja tidak memiliki port yang terbuka — sehingga perintah harus
> dijalankan **di dalam container** seperti di atas. Pemeriksaan panjang password dan cara
> penyimpanan hash-nya identik.

### 7.3 Memeriksa hasilnya

```bash
predpol exec api python -m prediksi_presisi_api.cli list-users
```

Kolom kredensial harus berubah dari `terkunci` menjadi `aktif`.

Catat pasangan akun dan password pada catatan luring (bukan di dalam repository ini), dan
siapkan hanya akun yang benar-benar akan dipakai saat paparan.

---

## 8. MENGHENTIKAN, MENYALAKAN ULANG, DAN MELIHAT LOG

### 8.1 Menghentikan sementara

```bash
predpol stop
```

Container berhenti, **data tetap utuh**. Menyalakan lagi:

```bash
predpol start
```

### 8.2 Menghentikan dan membersihkan container

```bash
predpol down
```

Container dihapus, tetapi **volume data tetap aman**. Ini perintah yang benar sebelum
memasang versi baru.

> ### ⚠ JANGAN memakai `down -v`
>
> Tambahan `-v` **menghapus volume**, artinya seluruh isi database hilang. Tidak ada
> konfirmasi dan tidak ada pembatalan.
>
> Perlu diketahui juga: `down` **tidak** menyentuh network `coolify` karena network itu
> ditandai `external` — milik Coolify, bukan milik kita.

### 8.3 Memasang versi baru dari kode terbaru

```bash
git pull
predpol build
predpol up -d
predpol exec api alembic upgrade head    # bila ada migration baru
```

### 8.4 Melihat log

```bash
predpol logs -f            # seluruh layanan
predpol logs -f api        # hanya API
predpol logs -f web        # hanya web
predpol logs --tail 100 api

docker logs --tail 100 coolify-proxy   # JALUR A: masalah HTTPS/perutean terlihat di sini
predpol logs -f proxy                  # JALUR B: proxy milik kita sendiri
```

`Ctrl+C` menghentikan tampilan log, bukan aplikasinya.

### 8.5 Memeriksa kesehatan tanpa peramban

```bash
predpol exec api python -c "import urllib.request;print(urllib.request.urlopen('http://127.0.0.1:8000/api/v1/health').read().decode())"
```

Balasannya menyebut status aplikasi **dan** status database beserta nomor revisi migration.

---

## 9. BACKUP DAN PEMULIHAN DATABASE

### 9.1 Membuat backup

```bash
mkdir -p ~/backup-predpol
predpol exec -T db pg_dump -U predpol -d prediksi_presisi -Fc \
  > ~/backup-predpol/predpol-$(date +%Y%m%d-%H%M).dump
```

Penjelasan singkat:

| Bagian | Artinya |
|---|---|
| `exec -T` | tanpa terminal interaktif, supaya keluaran dapat dialihkan ke berkas |
| `-Fc` | format terkompresi milik PostgreSQL, lebih kecil dan lebih fleksibel |
| `$(date ...)` | nama berkas otomatis memuat tanggal dan jam |

Periksa berkasnya benar-benar terisi:

```bash
ls -lh ~/backup-predpol/
```

Ukuran beberapa ratus KB sampai beberapa MB adalah wajar. Ukuran **0 byte berarti backup
gagal** — periksa pesan kesalahan.

**Ambil backup tepat sebelum hari paparan**, dan salin satu berkasnya ke luar server
(laptop atau penyimpanan lain). Backup yang hanya ada di server yang sama tidak menolong
bila server itu yang bermasalah.

### 9.2 Memulihkan dari backup

```bash
predpol exec -T db pg_restore -U predpol -d prediksi_presisi --clean --if-exists \
  < ~/backup-predpol/predpol-20260901-1030.dump
```

`--clean --if-exists` menghapus objek lama sebelum memuat ulang. **Isi database saat ini akan
ditimpa.** Jalankan hanya bila memang itu yang diinginkan.

Setelah pemulihan, periksa:

```bash
predpol exec api alembic current
predpol exec api python -m prediksi_presisi_api.cli list-users
```

### 9.3 Membangun ulang dari nol

Bila database perlu dikosongkan sepenuhnya dan disusun ulang dari kode:

```bash
predpol down
docker volume rm prediksi-presisi-prod_db-data     # menghapus SELURUH data
predpol up -d
predpol exec api alembic upgrade head
predpol exec api python -m prediksi_presisi_api.seeding all
```

Password akun demo ikut hilang dan harus ditetapkan ulang (§7).

---

## 10. BILA ADA MASALAH

| Gejala | Kemungkinan sebab | Tindakan |
|---|---|---|
| `permission denied ... docker.sock` | pengguna belum di grup `docker` | §2.2, lalu masuk ulang |
| `bind: address already in use` pada 80/443 | menjalankan JALUR B di server yang sudah memakai Coolify | pakai JALUR A (§1) |
| Domain tidak menemukan aplikasi (503 dari proxy) | `web` tidak tersambung network `coolify`, atau label Traefik tidak terbaca | `docker network inspect coolify`, lalu `docker logs coolify-proxy` |
| Sertifikat tidak terbit | A record belum menunjuk ke server | `dig +short DOMAIN-ANDA` |
| Container `api` berhenti terus | `JWT_SECRET` kosong atau kurang dari 32 byte | `predpol logs api`, lalu perbaiki `.env.production` (§4.2) |
| Halaman tampil, tetapi seluruh panel kosong | migration/seed belum dijalankan, atau `DEMO_REFERENCE_TIME` kosong | §6 dan §4.3 |
| Tidak bisa masuk dengan akun demo | password belum ditetapkan | §7 |
| Perubahan kode tidak muncul | image belum dibangun ulang | `predpol build && predpol up -d` |

Untuk melihat pesan kesalahan yang sebenarnya, selalu mulai dari:

```bash
predpol ps
predpol logs --tail 100
```

---

## 11. DAFTAR PERIKSA SEBELUM PAPARAN

Kerjakan berurutan pada **H-1**, bukan pada pagi hari paparan.

### Akses dan keamanan

- [ ] `https://DOMAIN-ANDA` terbuka dan gembok HTTPS muncul di peramban
- [ ] `http://DOMAIN-ANDA` otomatis dialihkan ke HTTPS
- [ ] Password uji `PaparanTaskap#2026` **sudah tidak berlaku** di server ini
- [ ] Kedelapan akun demo berstatus `aktif` dengan password baru yang tercatat luring (termasuk `demo.kasat` sejak migrasi 0026)
- [ ] `.env.production` berizin `600` dan tidak muncul di `git status`
- [ ] Halaman `https://DOMAIN-ANDA/docs` **tidak** dapat diakses (dimatikan saat `APP_ENV=production`)
- [ ] `predpol ps` menunjukkan **tidak ada** port host yang dipublish oleh `db`, `api`, maupun `web`
- [ ] Container `predpol-db` sudah dibuat ulang (`pnpm db:down && pnpm db:up`) agar
      pengikatan `127.0.0.1` benar-benar berlaku (lihat §12)

### Data dan tampilan

- [ ] `predpol exec api alembic current` menunjukkan revisi terbaru
- [ ] `DEMO_REFERENCE_TIME` terisi dan panel "24 jam terakhir" tidak kosong
- [ ] Dashboard, peta, warning center, rekomendasi, dan halaman evaluasi terbuka tanpa error
- [ ] Masuk dan keluar berhasil pada minimal dua peran berbeda
- [ ] Angka di layar cocok dengan isi database (bukan angka yang ditulis di kode)

### Kesiapan operasional

- [ ] Backup terbaru sudah dibuat **dan sudah disalin ke luar server**
- [ ] `predpol ps` menunjukkan seluruh container `healthy`
- [ ] Server diuji sekali `reboot`, lalu container menyala sendiri (`restart: unless-stopped`)
- [ ] Perangkat dan jaringan yang dipakai saat paparan sudah dicoba membuka domain tersebut
- [ ] Rencana cadangan bila jaringan lokasi paparan bermasalah sudah disiapkan

### Kejujuran materi

- [ ] Siap menyatakan terbuka bahwa data bersifat **sintetis**, dan bahwa bobot serta
      threshold berstatus `DEMO / PROPOSED`, bukan hasil model terlatih
      (`docs/09` §5, CLAUDE.md §11)
- [ ] Siap menunjukkan bahwa rantai keputusan bersifat human-in-the-loop: rekomendasi
      bukan perintah, dan tindakan operasional memerlukan persetujuan manusia

---

## 12. CATATAN KEAMANAN YANG BELUM SELESAI

Dua hal ditemukan saat menyiapkan deployment ini:

1. **Database pengembangan mempublikasikan port 5432 ke semua antarmuka.** Container
   `predpol-db` dari `infra/docker/docker-compose.yml` mengikat `0.0.0.0:5432->5432`, dengan
   kredensial bawaan `predpol/predpol` yang tertulis di `.env.example`.

   **Seberapa parah — diperiksa, bukan diduga.** Alamat IPv4 global mesin ini adalah
   `10.3.3.87`, yaitu alamat privat RFC1918 di belakang NAT, dan `ufw` berstatus aktif.
   Jadi database ini **tidak** terjangkau langsung dari internet; yang dapat mencobanya
   adalah host lain di jaringan lokal yang sama. Itu tetap lebih luas daripada yang
   diperlukan, tetapi bukan keadaan darurat.

   **Sudah diperbaiki di berkas**: pemetaan port kini `127.0.0.1:${POSTGRES_PORT:-5432}:5432`.
   Perubahan itu baru berlaku ketika container dibuat ulang:

   ```bash
   pnpm db:down && pnpm db:up
   ```

   Data tersimpan di volume bernama `prediksi-presisi_db-data`, sehingga tidak hilang.
   **Ini bukan container produksi** — susunan produksi tidak membuka port database sama sekali.

2. **Aplikasi Coolify terbuka pada port 8000** (`0.0.0.0:8000->8080`). Itu bawaan Coolify,
   bukan buatan proyek ini, tetapi pantas dibatasi ke alamat tertentu bila server dipakai
   untuk paparan resmi.

---

## 13. RINGKASAN PERINTAH

Bila script produksi sudah ditambahkan ke `package.json` root, bentuk pendeknya:

| Keperluan | Perintah pendek | Perintah lengkap (JALUR A) |
|---|---|---|
| Membangun image | `pnpm prod:build` | `docker compose --env-file .env.production -f infra/docker/docker-compose.prod.yml -f infra/docker/docker-compose.coolify.yml build` |
| Menyalakan | `pnpm prod:up` | `... up -d` |
| Menghentikan | `pnpm prod:down` | `... down` |
| Melihat kondisi | `pnpm prod:ps` | `... ps` |
| Melihat log | `pnpm prod:logs` | `... logs -f` |
| Migration | `pnpm prod:migrate` | `... exec api alembic upgrade head` |
| Seed | `pnpm prod:seed` | `... exec api python -m prediksi_presisi_api.seeding all` |
| Password akun | `pnpm prod:password demo.pimpinan` | `... exec api python -m prediksi_presisi_api.cli set-password demo.pimpinan` |
| Daftar akun | `pnpm prod:users` | `... exec api python -m prediksi_presisi_api.cli list-users` |
| Konfigurasi (JALUR B) | `pnpm prod:caddy:up` | `docker compose --env-file .env.production -f infra/docker/docker-compose.prod.yml -f infra/docker/docker-compose.caddy.yml up -d` |
