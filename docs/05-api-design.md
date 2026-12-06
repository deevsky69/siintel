# API DESIGN — PREDIKSI PRESISI

> Status: **Konvensi & bentuk kontrak = `TECHNICAL DECISION`.**
> Skema payload rinci per endpoint ditetapkan pada TASK 030–040 bersama implementasi dan OpenAPI.
> Aturan kewenangan yang bersifat organisasi masih `PROPOSED` (lihat docs/03 §4).

Kontrak ini menjadi batas antara web frontend, backend, dan aplikasi Android di kemudian hari.
Klien tidak pernah mengakses database secara langsung (CLAUDE.md §8).

---

## 1. KONVENSI

| # | Ketentuan |
|---|---|
| 1 | REST + JSON. Base path berversi: **`/api/v1`**. Perubahan tidak kompatibel menaikkan versi (CLAUDE.md §22). |
| 2 | Waktu pada payload: ISO-8601 dengan offset (`2025-12-26T18:00:00+07:00`). Penyimpanan UTC (docs/02 K-3). |
| 3 | Penamaan field: `snake_case`. Nilai enum: `UPPER_SNAKE` (docs/02 K-7). |
| 4 | Otorisasi selalu di server. Setiap endpoint mencantumkan permission yang dibutuhkan. |
| 5 | Semua input divalidasi; data dari klien tidak dipercaya. |
| 6 | Endpoint daftar wajib mendukung pagination, filter, dan sort. |
| 7 | Sumber kebenaran skema: OpenAPI yang digenerate backend; tipe TypeScript frontend digenerate dari sana (docs/07). |

### Autentikasi

`TECHNICAL DECISION` (SDL-06):

- `POST /api/v1/auth/login` mengembalikan **access token (JWT, umur pendek)** pada body dan **refresh token** pada cookie `httpOnly; Secure; SameSite=Lax`.
- Permintaan terproteksi memakai header `Authorization: Bearer <access_token>`.
- `POST /api/v1/auth/refresh` menukar refresh token dengan access token baru.
- Password di-hash Argon2id. Frontend tidak pernah menyimpan secret.

> `NOT SPECIFIED` (U-05): umur token, kebijakan password, MFA, ketersediaan SSO Polri. Nilai pada `.env.example` adalah default pengembangan.

### Format daftar & pagination

```json
{
  "data": [ ... ],
  "pagination": { "page": 1, "page_size": 50, "total_items": 1200, "total_pages": 24 }
}
```

Query standar: `page`, `page_size` (default 50, maks 200), `sort` (mis. `-occurred_at`),
`date_from`, `date_to`, `location_id`, `grid_id`, `polsek`, `kecamatan`, `threat_type`, `status`.

### Format error

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Permintaan tidak valid.",
    "details": [ { "field": "date_from", "issue": "must be <= date_to" } ],
    "request_id": "01JD..."
  }
}
```

| HTTP | `code` | Dipakai untuk |
|---|---|---|
| 400 | `VALIDATION_ERROR` | Input tidak valid |
| 401 | `UNAUTHENTICATED` | Token tidak ada/kedaluwarsa |
| 403 | `FORBIDDEN` | Permission/scope tidak mencukupi → audit `DENIED` |
| 404 | `NOT_FOUND` | Resource tidak ada, atau ada tetapi di luar scope pengguna |
| 409 | `CONFLICT` | Transisi status tidak sah (mis. approve rekomendasi yang sudah diputus) |
| 422 | `BUSINESS_RULE_VIOLATION` | Aturan bisnis dilanggar |
| 429 | `RATE_LIMITED` | Melebihi batas permintaan |
| 500 | `INTERNAL_ERROR` | Kesalahan tak terduga (detail tidak dibocorkan) |

`TECHNICAL DECISION`: resource di luar scope pengguna dijawab **404**, bukan 403, agar keberadaan data di wilayah lain tidak bocor.

### Scope

Endpoint daftar otomatis difilter sesuai `scope` pada `role_permissions` (`ALL` / `OWN_JURISDICTION` / `OWN_FUNCTION`). Klien tidak dapat melewati filter ini dengan parameter query.

---

## 2. KELOMPOK ENDPOINT

Kolom **Permission** merujuk katalog `docs/03` §2. Semua endpoint memerlukan autentikasi kecuali `login`.

### 2.1 Authentication

| Method | Path | Permission | Audit |
|---|---|---|---|
| POST | `/auth/login` | — | `LOGIN` |
| POST | `/auth/refresh` | — | — |
| POST | `/auth/logout` | terautentikasi | `LOGOUT` |
| GET | `/auth/me` | terautentikasi | — |

`/auth/me` mengembalikan profil, role, daftar permission efektif, dan scope — dipakai frontend hanya untuk tampilan, bukan sebagai penentu izin.

### 2.2 Administrasi

| Method | Path | Permission |
|---|---|---|
| GET | `/users` | `user:read` — ✅ **ADA** |
| PATCH | `/users/{code}` | `user:manage` — ✅ **ADA** |
| GET | `/roles` | `role:read` — ✅ **ADA** |
| POST | `/users` | `user:manage` — **belum**, dan sengaja: membuat pengguna menuntut penetapan password, yang jalurnya terpisah (CLI di server) |
| PUT | `/roles/{id}/permissions` | `role:manage` — **belum**, dan sebaiknya tidak dibuat: daftar permission berasal dari `config/rbac/permissions.yaml` dan diselaraskan seed. Menyuntingnya lewat API membuat berkas itu berhenti menjadi sumber kebenaran |
| GET | `/audit-logs` | `audit:read` — ✅ **ADA** |
| GET | `/audit-logs/summary` | `audit:read` — ✅ **ADA** |

Tidak ada `POST`, `PATCH`, maupun `DELETE` pada jejak audit, dan **ketiadaannya adalah
sifat yang dijaga**, bukan pekerjaan yang belum sempat: catatan yang dapat disunting bukan
bukti (CLAUDE.md §29). `test_the_audit_trail_offers_no_way_to_write` memeriksanya terhadap
skema OpenAPI aplikasi yang benar-benar berjalan.
| GET | `/permissions` | `role:read` |
| GET | `/audit-logs` | `audit:read` |
| GET/PUT | `/config/risk-weights`, `/config/warning-thresholds`, `/config/taxonomy` | `config:read` / `config:manage` — **belum dibuat** |
| GET | `/risk-scores/config` | `config:read` — ✅ **ADA** |
| POST | `/risk-scores/run` | `risk_score:run` — ✅ **ADA** |
| POST | `/predictions/run` | `prediction:run` — ✅ **ADA** |
| POST | `/predictions/{code}/publish` | `prediction:publish` — ✅ **ADA**; sejak 1 Oktober 2026 juga **menerbitkan peringatan + rekomendasi** bila skor mencapai ambang terbit (respons membawa `issuance`) |
| POST | `/predictions/publish-run` | `prediction:publish` — ✅ **ADA** (1 Oktober 2026): publikasi massal satu penjalanan (`prediction_date` + `horizon`), `dry_run` bawaan true, menolak akun bercakupan sebagian |
| GET | `/patrol-plan` | `recommendation:read` — ✅ **ADA** (4 Oktober 2026): usulan slot patroli kelurahan × blok 3 jam × jenis untuk tahun sasaran dari pola tahun dasar (`config/patrol/plan-rules.yaml`, PROPOSED); tidak disimpan, dihitung saat diminta; menghormati cakupan Polsek |
| GET | `/patrol-plan/evaluation` | `evaluation:read` — ✅ **ADA**: rencana yang **berlaku** (menurut keputusan terakhir; usulan bila belum diputus) dicocokkan kejadian nyata tahun sasaran — kemiripan pola jam, pola wilayah, ketepatan slot, cakupan kejadian (definisi pada `similarity_basis`, PROPOSED) |
| POST | `/patrol-plan/decisions` | `commander_decision:approve` — ✅ **ADA** (4 Oktober 2026): `{decision: APPROVED\|MODIFIED\|REJECTED, reason, kept_slots}`. MODIFIED hanya **memilih** slot usulan (bukan menambah); REJECTED wajib beralasan; usulan disalin ke `plan_snapshot`; audit `APPROVE/MODIFY/REJECT_PATROL_PLAN` |
| GET | `/patrol-plan/decisions` | `commander_decision:read` — ✅ **ADA**: riwayat keputusan; yang berlaku adalah yang terakhir per tahun sasaran + cakupan |
| POST | `/crimes` | `crime:write` — ✅ **ADA** |
| POST | `/crimes/{code}/status` | `crime:write` — ✅ **ADA** |
| POST | `/citizen-reports/{code}/status` | `citizen_report:write` — ✅ **ADA** |
| GET | `/police-units` | `police_unit:read` — ✅ **ADA** |

Dua endpoint konfigurasi di atas **sengaja berbeda**, bukan duplikasi. `/config/risk-weights`
adalah **pengelolaan** berkas konfigurasi, lengkap dengan `PUT` dan `config:manage` — belum
dibuat, dan menyuntingnya lewat API berarti mengubah bobot yang sedang dirujuk baris
`risk_scores`, yang justru dilarang oleh mekanisme versi.

`/risk-scores/config` menyajikan konfigurasi **sebagaimana dipakai mesin penilaian**: versi
aktif, profil beserta bobotnya, jenis ancaman yang dicakup, dan faktor mana yang benar-benar
dapat disimpan pada tabel. Yang terakhir itu tidak ada di berkas konfigurasi — ia sifat
schema — sehingga tidak dapat dijawab oleh endpoint pengelolaan config.

Audit: `CREATE_USER`, `UPDATE_USER`, `CHANGE_ROLE_PERMISSION`, `CHANGE_CONFIGURATION` (menyimpan nilai sebelum/sesudah pada `detail`).
Tidak ada endpoint tulis/hapus untuk `/audit-logs`.

### 2.3 Data Kamtibmas

| Method | Path | Permission |
|---|---|---|
| GET | `/locations`, `/locations/{id}` | `location:read` |
| GET | `/police-units` | `police_unit:read` |
| POST/PATCH | `/locations`, `/locations/{id}` | `location:write` |
| GET | `/crimes`, `/crimes/{id}` | `crime:read` |
| POST/PATCH | `/crimes`, `/crimes/{id}` | `crime:write` |
| GET | `/crimes/export` | `crime:export` |
| GET/POST | `/intelligence-reports` | `intelligence:read` / `intelligence:write` — ✅ **ADA** |
| GET/POST | `/patrol-activities` | `patrol:read` / `patrol:write` |
| GET/POST | `/police-units` | `police_unit:read` / `police_unit:write` |

Audit: `VIEW_SENSITIVE_DATA` untuk detail kejadian, `IMPORT_DATA` untuk impor.

### 2.4 Peta

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/map/historical` | `map:read`, `crime:read` | ✅ **ADA** — layer historis: cacah per kecamatan **dan** titik lokasi; parameter `months` |
| GET | `/map/incidents` | `map:read` | ~~Titik kejadian (GeoJSON)~~ — digabung ke `/map/historical` |
| GET | `/map/historical-heatmap` | `map:read` | ~~Agregasi historis per grid~~ — digabung ke `/map/historical` |
| GET | `/map/current-risk` | `map:read`, `risk_score:read` | Layer risiko berjalan; `level=kecamatan|kelurahan`, `kecamatan=` (1 Oktober 2026) |
| GET | `/map/predictive-heatmap` | `map:read`, `prediction:read` | Layer prediktif; parameter `horizon`, `level`, `kecamatan`. Hanya prediksi **PUBLISHED** — VALIDATED milik evaluasi |
| GET | `/map/area/{kecamatan}?kelurahan=` | `map:read` | Panel rincian dipersempit ke satu kelurahan (5 Oktober 2026): potensi ancaman, jendela rawan, prediksi + WHY, riwayat, peringatan — semua pada sel kelurahan itu; kelurahan tak dikenal → 404 |
| GET | `/map/area/{kecamatan}` | `map:read` | Rincian wilayah: ancaman berperingkat, jam rawan, riwayat kejadian, peringatan aktif, prediksi + WHY. **22 November 2026 (catatan 191):** `history` memuat juga `additional_verified` (laporan warga terverifikasi tanpa padanan resmi; tidak dijumlahkan ke `total_incidents`) dan `data_updated_at` |
| GET | `/map/grid/{location_id}` | `map:read` | Detail satu sel grid — **belum dibuat** |

`/map/current-risk` dan `/map/predictive-heatmap` dipisah karena keduanya layer berbeda (docs/04).

**TECHNICAL DECISION — dua endpoint historis digabung menjadi satu.** Rancangan awal
memisahkan `/map/incidents` (titik, GeoJSON) dari `/map/historical-heatmap` (agregasi per
grid). Keduanya digabung menjadi `GET /map/historical` dengan dua alasan:

1. **Keduanya selalu digambar bersamaan, pada jendela waktu yang sama.** Dipisah, keduanya
   dapat menjawab jendela yang berbeda — titik untuk 12 bulan di atas bidang warna untuk 3
   bulan — dan tidak ada di layar yang akan menunjukkan bahwa itu terjadi. Satu endpoint
   membuat ketidakcocokan itu mustahil, bukan sekadar tidak mungkin terjadi.
2. **Satuan "per grid" salah untuk layer ini**, dengan alasan yang sama yang membuat
   `/map/area` memakai kecamatan: sel grid terlalu sempit untuk membawa cacah yang bermakna.
   Bidang warna karena itu per kecamatan, dan titiknya per **lokasi**.

Titik berada di koordinat `locations`, **bukan** di tempat kejadian sebenarnya:
`crime_incidents` menyimpan `location_id` dan tidak menyimpan koordinatnya sendiri, sehingga
seluruh kejadian pada satu lokasi menumpuk di satu titik. Respons menyatakan ini pada
`aggregation_basis`; menyembunyikannya akan membuat titik terbaca sebagai TKP.

Bentuk GeoJSON tidak dipakai — tidak ada consumer yang membutuhkannya, dan peta digambar
sebagai SVG tanpa pustaka peta.

Responsnya **tidak pernah membawa `risk_class` maupun `risk_score`.** Yang dicacah adalah
kejadian, bukan risiko; memberi kelas pada cacah mentah akan menyatakan wilayah dengan
kejadian terbanyak sebagai wilayah paling rawan, dan itu tidak dapat disimpulkan tanpa
pembobotan maupun normalisasi terhadap luas dan penduduk. `test_historical_never_reports_a_risk_class`
menjaganya.

**Perubahan setelah implementasi (TASK 082–084):** satuan rincian yang benar-benar dipakai
layar adalah **kecamatan**, bukan sel grid. Pengguna bertanya "apa ancaman di Tebet",
bukan "apa ancaman di sel GRD-017"; satu sel juga terlalu sempit untuk membawa riwayat
yang bermakna. `/map/grid/{location_id}` tetap dicantumkan untuk kebutuhan analitik lanjutan.

`/map/predictive-heatmap` **tidak membawa `risk_class` sama sekali.** `predictions` tidak
menyimpan kelas, dan memberinya kelas berarti menerapkan ambang `config/risk/warning-thresholds.yaml`
yang masih berstatus `DEMO / PROPOSED` (U-01). Layer prediktif karena itu menyajikan skor
mentah dan menyatakannya terbuka lewat `basis`.

### 2.5 Analitik

| Method | Path | Permission | Status |
|---|---|---|---|
| GET | `/analytics/crime-pattern-dna` | `analytics:read` | ✅ **ADA** |
| GET | `/analytics/trend` | `analytics:read` | ✅ **ADA** |
| GET | `/analytics/time-pattern` | `analytics:read` | ✅ **ADA** — matriks hari × **blok 3 jam** (56 sel) sejak 30 September 2026; `unknown_time`, `block_basis`, `source.data_sources` |
| GET | `/analytics/spatial-pattern` | `analytics:read` | ✅ **ADA** — perbandingan antarkecamatan |
| GET | `/analytics/location-profile/{location_id}` | `analytics:read` | belum |
| GET | `/analytics/export` | `analytics:export` | belum |

Setiap respons analitik menyertakan `source` (rentang data & jumlah baris) agar dapat ditelusuri
kembali ke data sumber (TASK 090–094).

**Crime Analytics dan Crime Pattern DNA sengaja tidak digabung**, meskipun keduanya membaca
`crime_incidents` dan berbagi pembantu agregasi yang sama (`api/analysis.py`). Sudut pandangnya
berbeda: DNA memprofilkan **satu jenis gangguan** pada lima dimensinya, sedangkan Analytics
**membandingkan lintas jenis dan lintas waktu**. `/analytics/time-pattern` menghasilkan matriks
hari × jam — perkalian dua sebaran yang pada DNA hanya tersedia terpisah — dan
`/analytics/spatial-pattern` **menolak** parameter `threat_type`, sebab menyaringnya ke satu
jenis akan mengubahnya menjadi dimensi WHERE milik DNA.

Angka keduanya wajib sama untuk pertanyaan yang sama; dijaga
`test_analytics_agrees_with_crime_pattern_dna_on_the_same_numbers`.

**Catatan path (TASK 090).** Implementasi Crime Pattern DNA sempat dibangun pada `/patterns/dna`
— nama yang saya sebut keliru pada instruksi, bukan yang tertulis di kontrak ini. Kode
disesuaikan ke kontrak, bukan sebaliknya: pengelompokan di bawah `/analytics` sejalan dengan
permission yang dipakainya (`analytics:read`), dan kontrak di sini tidak sedang keliru.
Ini berbeda dari perubahan `/map/area/{kecamatan}` pada §2.4, yang mengubah kontrak justru
karena premis kontraknya yang terbukti tidak tepat setelah dibangun.

### 2.6 Risiko & Prediksi

| Method | Path | Permission |
|---|---|---|
| GET | `/risk-scores`, `/risk-scores/{id}` | `risk_score:read` |
| POST | `/risk-scores/run` | `risk_score:run` |
| GET | `/predictions`, `/predictions/{id}` | `prediction:read` |
| POST | `/predictions/run` | `prediction:run` |
| POST | `/predictions/{id}/publish` | `prediction:publish` |

Respons prediksi memuat `dominant_factors` beserta `source` (`RULE`/`MODEL`) — CLAUDE.md §27.
Audit: `RUN_RISK_SCORING` (resource `risk_score`), `RUN_PREDICTION` (resource `prediction`), `PUBLISH_PREDICTION`.

### 2.7 Early Warning & Alert Publik

| Method | Path | Permission |
|---|---|---|
| GET | `/warnings`, `/warnings/{id}` | `warning:read` |
| POST | `/warnings/{id}/acknowledge` | `warning:acknowledge` |
| POST | `/warnings/{id}/resolve` | `warning:resolve` |
| GET | `/public-alerts` | `public_alert:read` |
| GET | `/public-alerts/candidates` | `public_alert:publish` |
| POST | `/public-alerts` | `public_alert:publish` |
| POST | `/public-alerts/{code}/resolve` | `public_alert:publish` |
| GET | `/public/alerts` | **tanpa autentikasi** |

`resolve` ditambahkan karena status `RESOLVED` sudah dipakai tetapi sebelumnya tidak punya endpoint.
Audit: `ACK_WARNING`, `RESOLVE_WARNING`, `PUBLISH_PUBLIC_ALERT`, `RESOLVE_PUBLIC_ALERT`.

**Dibangun 9 September 2026 (TASK 111).** Sebelumnya `public_alerts` punya tabel, model,
seeder, dan 25 baris — tetapi tidak satu endpoint pun. Rantai CLAUDE.md §9 berhenti di
dalam organisasi.

Empat hal yang mengikat kanal ini:

1. **`/public/alerts` adalah satu-satunya isi kamtibmas yang keluar tanpa akun**, dan ia
   boleh keluar justru karena tiap barisnya sudah melewati keputusan publikasi. Responsnya
   tidak memuat `risk_score`, `confidence`, `grid_id`, `kelurahan`, maupun kode peringatan
   internal; wilayah disebut setingkat kecamatan. Dijaga
   `test_the_public_channel_never_leaks_internal_detail`.
2. **`candidates` dibatasi `public_alert:publish`, bukan `:read`** — daftar itu antrean
   kerja penerbit, dan menampilkannya kepada peran yang tidak dapat berbuat apa-apa hanya
   menjanjikan tombol yang tidak ada.
3. **Satu peringatan tidak punya dua imbauan aktif.** Penerbitan kedua dijawab 409; cara
   mengganti isi yang keliru adalah mencabut lalu menerbitkan ulang.
4. **`suggested_message` adalah RANCANGAN**, diturunkan aturan dari kolom peringatannya dan
   tidak pernah tersimpan sendiri. Yang tersimpan adalah teks yang dikirim penerbitnya.

> **DITETAPKAN (separuh U-10), 9 September 2026:** kewenangan `public_alert:publish` ada
> pada **Pimpinan** (docs/03 §4 P-2).
>
> **Masih terbuka:** severity minimum yang boleh diumumkan. Karena itu **tidak ada gerbang
> severity** pada endpoint mana pun di sini — seluruh peringatan hidup dapat diterbitkan,
> apa pun tingkatnya — dan setiap respons menyatakannya lewat `severity_gate_basis`.
> Menambahkan ambang diam-diam berarti memutuskan kebijakan yang belum diputus.

### 2.8 Rekomendasi & Keputusan Komandan

| Method | Path | Permission |
|---|---|---|
| GET | `/recommendations`, `/recommendations/{id}` | `recommendation:read` |
| POST | `/recommendations` | `recommendation:write` |
| GET | `/recommendations/{id}/decisions` | `commander_decision:read` |
| POST | `/recommendations/{id}/decisions` | `commander_decision:approve` |
| GET | `/commander-decisions`, `/commander-decisions/{id}` | `commander_decision:read` |

`TECHNICAL DECISION`: keputusan dibuat lewat **satu** endpoint `POST /recommendations/{id}/decisions` dengan body `{ "decision": "APPROVED" | "MODIFIED" | "REJECTED", "reason": "...", "modified_text": "..." }`, menggantikan tiga endpoint aksi terpisah (`/approve`, `/modify`, `/reject`).
Alasan: keputusan adalah **entitas** (`commander_decisions`), bukan tiga aksi berbeda; satu endpoint membuat validasi, audit, dan aturan transisi berada di satu tempat. `modified_text` wajib ketika `decision = MODIFIED`.
Audit: `APPROVE_RECOMMENDATION` / `MODIFY_RECOMMENDATION` / `REJECT_RECOMMENDATION`, resource `recommendation`.

**Setelah implementasi (TASK 130):** rekomendasi yang sudah diputus **tidak dapat diputus
ulang** — permintaan kedua dijawab `409 CONFLICT`. Memutus dua kali mengaburkan siapa yang
memutuskan apa; perubahan pendirian adalah keputusan baru atas rekomendasi baru, bukan
penimpaan. `MODIFIED` tanpa `modified_text` dijawab `422 BUSINESS_RULE_VIOLATION`, dan
`recommendations.recommendation_text` **tidak pernah** ditimpa (U-07): respons membawa
`original_recommendation` bersama `modified_text` agar layar dapat menyandingkannya.
Rekomendasi di luar cakupan wilayah pengguna dijawab `404`, bukan `403`.

`GET /recommendations/{id}/decisions` belum dibuat; riwayat diambil lewat
`GET /commander-decisions`, yang sudah menegakkan cakupan wilayah dan fungsi.

> **`GET /police-units` (TASK 131).** `police_units.jurisdiction` berisi nama polsek **atau**
> nama Polres untuk satuan yang bertugas lintas polsek. Menyaring dengan pencocokan tepat akan
> menyembunyikan satuan tingkat Polres dari pengguna polsek — padahal satuan itu justru
> bertugas di wilayahnya juga, dan menyembunyikannya membuat petugas mengira satuan itu tidak
> ada. Karena itu satuan tingkat Polres dikenali dari datanya sendiri: `jurisdiction` yang
> bukan salah satu polsek pada tabel `locations`. Tidak ada nama Polres yang ditanam di kode.
> Aturannya dinyatakan pada `scope_basis` di respons, bukan disembunyikan.
>
> Pada data berjalan: Command Center 6 satuan, Polsek Tebet 4 (miliknya + tiga tingkat Polres),
> Fungsi RESKRIM 1.

### 2.9 Operasi

| Method | Path | Permission |
|---|---|---|
| GET | `/operations`, `/operations/{id}` | `operation:read` |
| POST | `/operations` | `operation:write` |
| GET | `/operations/pending-decisions` | `operation:read` |
| POST | `/operations/{code}/result` | `operation:write` |
| PATCH | `/operations/{id}` | `operation:write` — **belum dibuat** |

`POST /operations` menolak keputusan yang tidak berstatus `APPROVED`/`MODIFIED` → `422 BUSINESS_RULE_VIOLATION`.

**Setelah implementasi (TASK 131):**

Badan permintaan memakai **kode**, bukan UUID: `{decision_code, unit_code, start_at?, notes?}`.
Seluruh API lain juga memakai kode pada permukaannya, dan kode dapat dibaca manusia saat paparan.

`location_id` **tidak** diterima dari klien. Lokasi penugasan diambil dari prediksi yang
mendasari rekomendasi, agar tindakan tetap dapat ditelusuri ke wilayah yang diprediksi dan tidak
dapat diarahkan ke wilayah lain lewat permintaan.

Satu keputusan menghasilkan **paling banyak satu** tindakan; permintaan kedua dijawab `409`.

`POST /operations/{code}/result` menerima `{status, result, end_at?}` dengan `status` berupa
`COMPLETED` atau `CANCELLED`. Bila `end_at` tidak lebih akhir daripada `start_at`, permintaan
dijawab `422` — bukan diperbaiki diam-diam. Keadaan ini lazim saat demo karena jam acuan beku
(SDL-16), dan menambahkan durasi karangan agar constraint lolos akan memasukkan angka palsu ke
dalam data yang kelak dipakai evaluasi. Tindakan yang sudah berstatus akhir dijawab `409`.

`GET /operations/pending-decisions` menampilkan keputusan `APPROVED`/`MODIFIED` yang belum
memiliki tindakan — keadaan "sudah diputus tetapi tidak pernah dijalankan", yang sebelumnya
tidak dapat dilihat dari mana pun.

Audit: `CREATE_OPERATION`, `RECORD_OPERATION_RESULT` (termasuk `result = FAILED` untuk transisi
yang ditolak), resource `operation`.
Audit: `CREATE_OPERATIONAL_ACTION`, `UPDATE_OPERATIONAL_ACTION`.

### 2.10 Evaluasi

| Method | Path | Permission |
|---|---|---|
| GET | `/evaluation/summary` | `evaluation:read` |
| GET | `/evaluation/prediction-vs-actual` | `evaluation:read` |
| GET | `/evaluation/metrics` | `evaluation:read` |
| POST | `/evaluation/run` | `evaluation:run` |

`/evaluation/metrics` mengembalikan precision, recall, false positive, false negative (CLAUDE.md §26) beserta `evaluated_from/to`, `unevaluable_incidents` (kejadian tanpa jam pada periode), `warning_floor`, `threshold_version`, `threat_types` (dari versi bobot aktif), dan **aturan pencocokan yang dipakai** (`basis`). Barisnya ditulis oleh evaluasi mundur `python -m prediksi_presisi_api.cli backtest --dari --sampai` (pekerjaan batch di server, bukan endpoint — `/evaluation/run` tidak dibuat).
> Selama aturan pencocokan belum ditetapkan (U-03), respons wajib menandai hasil sebagai `PROPOSED` dan tidak boleh disajikan sebagai validasi model final.

### 2.10b Perkiraan singkat bulan depan (9 Oktober 2026)

| Method | Path | Permission |
|---|---|---|
| GET | `/patrol-plan/outlook?month=YYYY-MM&format=json\|docx` | `recommendation:read` (cakupan Polsek) |

Kelurahan × blok 3 jam × jenis dari bulan kalender yang sama pada tahun-tahun sebelumnya
(aturan slot sama dengan rencana patroli), rekomendasi dari `function-rules.yaml`. `format=docx`
mengunduh dokumen Word; audit `VIEW_OUTLOOK` / `EXPORT_OUTLOOK`. Status PROPOSED.

**Status laporan (9 Oktober 2026).** `POST /citizen-reports/{code}/status` kini menuntut
`citizen_report:triage` dan `POST /crimes/{code}/status` menuntut `crime:triage` — keduanya hanya
Administrator. `GET /notifications` membawa `urgent`/`urgent_total` per kelompok dan `urgent` per
item (darurat; laporan berkategori mendesak).

### 2.11 Partisipasi Masyarakat

| Method | Path | Permission |
|---|---|---|
| GET | `/citizen-reports`, `/citizen-reports/{id}` | `citizen_report:read` |
| POST | `/citizen-reports` | `citizen_report:write` |
| PATCH | `/citizen-reports/{id}` | `citizen_report:write` |
| GET | `/community-feedback` | `community_feedback:read` |

### 2.11b Kanal publik LAPOR PRESISI — **tanpa autentikasi**

| Method | Path | Permission |
|---|---|---|
| GET | `/public/report-options` | — ✅ **ADA** |
| POST | `/public/citizen-reports` | — ✅ **ADA** |
| GET | `/public/citizen-reports/{code}` | — ✅ **ADA** (token klaim, 9 September 2026) |
| POST | `/public/attachments` | — ✅ **ADA** |
| GET | `/public/alerts` | — ✅ **ADA** |

**Kelurahan pada laporan (5 Oktober 2026).** `GET /public/report-options` kini memuat `areas`
(kelurahan per kecamatan beserta titik pusatnya dari master lokasi — bukan data kejadian).
`POST /public/citizen-reports` menerima `kelurahan` opsional; responsnya menyebut `kelurahan`
dan `area_source`: `KELURAHAN_DIPILIH` (pelapor memilih), `KELURAHAN_TERDEKAT` (diturunkan
PostGIS dari koordinat yang dibagikan, pada kecamatan yang disebut), atau `KECAMATAN`. Dengan
itu laporan dari laptop pun terhubung ke peta kelurahan.

**Token klaim — cara pelapor melihat status laporannya sendiri (menutup sebagian U-13).**

`POST /public/citizen-reports` kini juga menjawab `claim_token`: 256 bit acak, diterbitkan
**sekali**, tidak dapat diminta ulang. Basis data hanya menyimpan SHA-256-nya
(`claim_token_hash`, migration 0009), sehingga salinan basis data yang bocor tidak memberi
siapa pun hak membaca status laporan orang lain.

`GET /public/citizen-reports/{code}` menuntut token itu pada header **`X-Claim-Token`** —
bukan query string, karena query string tercatat di log akses proxy, di riwayat peramban,
dan pada header `Referer` yang terkirim ke pihak ketiga.

| Keadaan | Jawaban |
|---|---|
| Tiket benar + token benar | 200, berisi status, label, kategori, dan jumlah lampiran |
| Tiket benar, tanpa token | 404 |
| Tiket benar, token salah | 404 |
| Tiket tidak ada | 404 |
| Laporan lama tanpa token (150 baris dummy) | 404 |

Keempat kegagalan menjawab **404 yang identik**, termasuk pesannya. Membedakannya akan
mengubah endpoint ini menjadi alat memastikan sebuah nomor tiket benar-benar ada — dan
nomor tiket berurut, sehingga menebaknya mudah.

`urgency_score` dan `verification_score` **tidak ikut**: keduanya penilaian internal atas
laporan itu, bukan milik pelapor, dan membocorkannya memberi tahu seseorang seberapa serius
satuan menganggapnya.

**Keputusan pemilik proyek, 2 September 2026.** Bentuknya mengikuti `docs/14` §3:
pengiriman **tanpa akun**, dan nomor tiket sebagai satu-satunya penanda yang dipegang
pelapor. Ini satu-satunya bagian API yang dilayani tanpa autentikasi, sehingga batasnya
ditulis di sini secara lengkap:

| Batas | Alasannya |
|---|---|
| **Field tak dikenal ditolak** (`extra="forbid"`), bukan diabaikan | Pengirim yang menyertakan nama atau nomor telepon menerima penolakan yang menyebut fieldnya. Membuang diam-diam terasa lebih ramah tetapi menyesatkan orang yang menyerahkan datanya: ia menerima keberhasilan dan mengira namanya tersimpan |
| **`status` selalu `RECEIVED`; `urgency_score` dan `verification_score` tidak diterima** | Keduanya penilaian petugas. Membiarkan pelapor mengisinya berarti membiarkan siapa pun menaikkan prioritas laporannya sendiri |
| **Kategori dari daftar tertutup** `citizen_report_categories` | Isian bebas memecah analisis pola dengan dua ejaan untuk satu hal, dan pada kanal publik ejaannya pasti bermacam-macam |
| **Koordinat dari master lokasi**, pelapor hanya memilih kecamatan | Meminta koordinat kepada pelapor berarti menerima titik yang tidak dapat diperiksa siapa pun. Ketepatannya sebatas kecamatan, dan respons menyatakannya pada `coordinate_basis` |
| **Pembatas laju 10 kiriman/jam/alamat IP** → `429` | Kolom teks yang dapat diisi tanpa akun adalah tempat paling mudah membanjiri basis data. Angkanya longgar: satu kantor dapat berbagi satu IP |
| **Waktu kejadian ≤ 30 hari** | Laporan yang lebih lama bukan laporan kamtibmas yang dapat ditindak; pesan penolakannya mengarahkan ke Polsek setempat |
| **`GET /public/report-options` hanya mengembalikan pilihan isian** | Kanal publik tidak boleh menjadi jendela ke dalam sistem. Ada test yang mengunci daftar field responsnya |

Jejak auditnya dicatat dengan **`user_id` kosong** — memang tidak ada pengguna di balik
peristiwa ini, dan mengisinya dengan akun sistem akan membuat audit menyatakan sesuatu yang
tidak terjadi.

> **Masih `NOT SPECIFIED` (U-13):** identitas pelapor, lampiran bukti (foto/video/audio),
> dan cara pelapor memantau status laporannya sendiri. Kanal di atas sengaja dirancang agar
> **tidak menuntut** satu pun dari ketiganya, sehingga keputusan kebijakannya tetap utuh di
> tangan pemilik proyek. Aplikasi Android LAPOR PRESISI (PHASE 17) tetap direncanakan
> terpisah.

### 2.11d SIGAP BERSAMA — ringkasan wilayah publik dan Survey Rasa Aman (2 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/public/areas/summary` | — | per kelurahan: jumlah 3C 12 bulan terakhir, per jenis, per bulan, tingkat RENDAH/SEDANG/TINGGI (tertil, PROPOSED), rata-rata ulasan tayang; agregat per kecamatan. Tanpa prediksi/skor/titik. **Sejak 21 November 2026 (0033, catatan 189):** angka hanya dikirim bila periode itu sudah disetujui Humas — sebelum itu `published: false`, `areas` dan `kecamatan` kosong, `notice` terisi; `directory` (kelurahan, kecamatan, polsek, nilai survei) selalu ada |
| GET / POST | `/area-summary/approval` `{note?}` | `bulletin:read` / `public_info:approve` (Humas) | pratinjau dan persetujuan ringkasan wilayah periode berjalan (bulan terakhir jendela 12 bulan); POST 201, 409 bila sudah disetujui; audit `APPROVE_AREA_SUMMARY` |
| GET | `/sop/calendar?period=YYYY-MM` | `dashboard:read` | **22 November 2026 (0034, catatan 192):** delapan butir berkala SOP untuk satu periode (bawaan bulan berjalan) dengan `done`, pencatat, catatan, fakta sistem, `can_record`, dan rekap triwulan (`median_quality_sigap`, `median_quality_manual`, `median_minutes_ready_to_validated`) |
| POST | `/sop/calendar/{period}/{item} {note?}` | izin per butir (`monthly_product:review`, `audit:read`, `monthly_product:validate`) | mencatat satu butir sudah dikerjakan; 201, 403 bila bukan pencatatnya (tercatat DENIED), 409 bila sudah dicatat atau butir itu diturunkan dari sistem, 404 butir tak dikenal; audit `RECORD_SOP_CHECK` |
| GET | `/polda/recap` | `analytics:read` dengan cakupan ALL | **25 November 2026 (0035, catatan 196):** rekap Pusiknas per Polres se-Polda Metro Jaya posisi terbaru — `units[]` (CT, CC, CR, jenis 3C, porsi, peringkat), `totals`, `equal_period`, `monthly`, `settlements`, `top_types`, `basis`; `available: false` bila belum ada data; 403 untuk akun yang analitiknya sebatas satu wilayah (tercatat DENIED) |
| PUT | `/polda/recap` | `config:manage` | memasukkan satu posisi data (skema ketat, kolom lain ditolak); 422 bila jumlah per satuan ≠ baris JUMLAH, rincian jenis ≠ jumlah 3C, atau jumlah per bulan ≠ setahun; posisi yang sama diganti; audit `IMPORT_POLDA_RECAP` |
| POST | `/public/reviews` | — | ulasan anonim (kecamatan, kelurahan, rating 1–5, komentar ≤300); kuota 3/jam per alamat; masuk PENDING; audit `SUBMIT_AREA_REVIEW` |
| GET | `/public/reviews?kelurahan=` | — | ulasan PUBLISHED + rata-rata + jumlah |
| GET | `/public/survey/quarterly` | — | **17 November 2026 (naskah Taskap 4.7 h):** empat triwulan kalender terakhir — responden (ulasan tayang), nilai rata-rata, kelurahan terwakili dari seluruh kelurahan, `coverage_pct`; triwulan berjalan ditandai `running` |
| GET | `/reviews/quarterly` | `review:moderate` | sama, ditambah `submitted` (seluruh ulasan masuk) dan rincian per kecamatan |
| GET | `/public/guides` | — | **17 November 2026 (naskah 4.7 f):** panduan pengamanan kos, parkir, gedung, RT/RW dari `config/recommendation/security-guides.yaml` (PROPOSED); tiap panduan membawa `pattern` — agregat 3C 12 bulan terakhir pada jenis tempat itu (jumlah, porsi, modus terbanyak, blok jam terbanyak) — dan `text` siap kirim untuk bot |
| GET | `/reviews?status=` | `review:moderate` | antrean moderasi |
| POST | `/reviews/{code}/moderate` | `review:moderate` | `PUBLISH` / `REJECT` + catatan; audit `MODERATE_AREA_REVIEW` |

Sejak 17 November 2026 `area_reviews.submitted_at` memakai waktu sebenarnya
(`clock.citizen_now`), seperti laporan warga — hasil triwulanan hanya bermakna bila cap
waktunya nyata.

Tabel `area_reviews` (migration 0015). `GET /notifications` memuat kelompok `REVIEW` bagi
pemegang `review:moderate`. Tautan `href` pada `/notifications` kini berawalan `/ops`
karena sisi kepolisian web pindah ke bawah jalur itu.

### 2.11e Berkas perkara — lacak laporan dan cek kendaraan (tahap 2, 2 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/public/cases/track?lp=&pin=` | — | tahap + riwayat perkara milik pelapor; LP tidak ada / PIN salah dijawab 404 yang sama; 10/jam per alamat; audit `TRACK_CASE` tanpa PIN |
| GET | `/public/vehicles/check?plat=\|rangka=` | — | hanya tercatat/tidak, jenis, bulan laporan, kecamatan, `recovered`, `is_dummy`; tanpa nama/LP; audit `CHECK_VEHICLE` tanpa plat |
| GET | `/case-files?stage=&q=` | `case_file:read` (Polsek: wilayahnya) | daftar; `dummy_pin` hanya untuk baris DUMMY |
| POST | `/case-files` | `case_file:write` | mencatat perkara; `reporter_pin` dijawab **sekali**, yang tersimpan hash-nya |
| POST | `/case-files/{lp:path}/stage` | `case_file:write` | memindahkan tahap (DITERIMA, LIDIK, SIDIK, P21, SP3, SELESAI — istilah SP2HP, urutan tidak dipaksa; PROPOSED) + catatan; audit `UPDATE_CASE_STAGE` |

Tabel `case_files` dan `case_file_stages` (migration 0016). Data dummy berlabel:
`predpol seed-case-files-dummy` / `scripts/isi-perkara-dummy-produksi.sh` (deterministik,
idempoten, mencetak LP + PIN contoh).

### 2.11k Imbauan bulanan warga — pratinjau (10 November 2026; menggantikan persetujuan 3A)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/advisories/preview?month=` | `bulletin:read` | `automatic: true`, jumlah grup terdaftar dan yang sudah menerima bulan itu, contoh teks |
| ~~GET/POST~~ | ~~`/advisories/approvals`~~ | — | **dihapus 10 November 2026**: imbauan tidak lagi menunggu persetujuan Pimpinan (keputusan 3A dicabut). Tabel `advisory_approvals` (0022) dibiarkan, tidak dibaca |

`GET /messaging/advisories/pending` selalu mengembalikan grup terdaftar yang belum menerima
imbauan bulan berjalan; `GET /messaging/advisory` (perintah bot **`/info`**, alias lama
`/rekomendasi`) menjawab teks bulan depan tanpa syarat.

**Persetujuan Humas (19 November 2026, naskah Taskap final B.4.7):** `POST /advisories/approvals
{month, note?}` (`public_info:approve`, peran Humas; 409 bila sudah disetujui; audit
`APPROVE_CITIZEN_ADVISORY`). Sebelum bulan itu disetujui, `GET /messaging/advisories/pending`
dan `GET /messaging/subscriptions/pending` menjawab daftar kosong dengan `awaiting_approval`.
`GET /advisories/preview` memuat `approved`, `approved_at`, `approval_note`; `automatic` kini
`false`. `/messaging/advisory` (perintah `/info`) tidak ditahan.

**Status wilayah untuk bot (6 Desember 2026, catatan 202)** — `GET /messaging/area-status?kelurahan=`
(kunci bot `X-Messaging-Key`; 404 bila kelurahan tidak dikenal). Perintah bot **`/wilayah`**.
Sumbernya `published_summary` yang sama dengan `GET /public/areas/summary`: jawaban memuat
`kelurahan`, `kecamatan`, `polsek`, `period`, `published`, `status`, `text`, dan — hanya bila
periode itu sudah disetujui Humas — `level`, `total`, `by_threat`, `window_from`, `window_to`,
`rating`, `rating_count`. Sebelum disetujui `published: false` dan `text` berisi pemberitahuan
tanpa angka maupun tingkat. Penambahan saja; endpoint lain tidak berubah.

**Langganan warga (17 November 2026, naskah Taskap 4.7 b "Pemberitahuan wilayah")** — kunci
bot `X-Messaging-Key`:

| Method | Path | Keterangan |
|---|---|---|
| POST | `/messaging/subscriptions {channel, chat_id, kelurahan}` | warga berlangganan dari percakapan PRIBADI (`/langganan <kelurahan>`); kanal `WHATSAPP`/`TELEGRAM`; chat grup (`@g.us`) ditolak 400; satu percakapan satu kelurahan (berlangganan lagi = pindah); audit `SUBSCRIBE_AREA_ADVISORY` tanpa pengenal percakapan |
| GET | `/messaging/subscriptions?channel=&chat_id=` | langganan percakapan itu; 404 bila tidak ada |
| DELETE | `/messaging/subscriptions?channel=&chat_id=` | berhenti (`/berhenti`): baris **dihapus**; audit `UNSUBSCRIBE_AREA_ADVISORY` |
| GET | `/messaging/subscriptions/pending` | pelanggan yang belum menerima imbauan bulan berjalan, dengan teksnya |
| POST | `/messaging/subscriptions/sent {subscription_id, month, delivery}` | menandai bulan itu — juga saat gagal, supaya tidak diulang tiap putaran; audit `SEND_SUBSCRIBER_ADVISORY` |

Tabel `area_subscriptions` (0025): kanal, pengenal percakapan, kelurahan, bulan imbauan
terakhir. Pengenal percakapan WhatsApp memuat nomor telepon — data pribadi yang diminimalkan
(`models/area_subscription.py`). `GET /advisories/preview` kini juga memuat `subscribers`
dan `subscribers_sent`.

### 2.11j Evaluasi bulanan (Modul 5 mekanisme, 6 November 2026; PAI dan uji historis 17 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/evaluation/monthly?month=YYYY-MM` | `evaluation:read` | per peringkat beku: **cakupan** = kejadian aktual bulan itu di N kelurahan teratas / seluruh yang dapat dipetakan (N = jumlah yang ditetapkan Pimpinan, atau `evaluation.default_top_n` = 6); pembanding peta 3/12 bulan pada N dan batas data yang sama; `decision` (kelurahan pilihan: aktual, jumlah kegiatan); `quality` (diterima/direvisi/ditolak + alasan, tahap yang dikembalikan). PAI `null` — luas kelurahan belum ada di API |

| GET | `/evaluation/monthly/backtest?scope=&first=&last=&top_n=` | `evaluation:read` | **17 November 2026 (Tabel 12 naskah):** uji historis bulan demi bulan di luar masa latih model — per periode (tiap tahun, dan seluruh masa uji) tiap metode: `covered`/`total`, `coverage_pct`, `area_pct`, `pai`; `sign_tests` = uji tanda satu arah model terhadap tiap pembanding (`wins`, `losses`, `ties`, `p_value`); `model` (versi, masa latih, parameter, bobot masukan). Bawaan: cakupan `VEHICLE`, enam kelurahan, sampai bulan utuh terakhir |

Kejadian bulan sasaran dibaca melewati batas tampilan (`visibility.all_incidents`) — hanya
untuk pencocokan.

Sejak 17 November 2026 `GET /evaluation/monthly` juga menilai MODEL, bulan sebelumnya, dan
peta tahunan tetap pada N dan batas data yang sama; setiap baris membawa `method_label`,
`area_pct`, dan `pai` (tidak lagi `null`). PAI = porsi kejadian tercakup / porsi luas
kelurahan pilihan; luas dari `config/ranking/kelurahan-area.yaml`.

**22 November 2026 (naskah revisi 7, catatan 193).** Luas kini angka BPS dari naskah
Lampiran J bagian M (28 kelurahan, wilayah hukum 144,75 km²); `area_pct`/`pai` bernilai
`null` bila ada kelurahan pilihan tanpa luas atau angka dibatasi satu Polsek.
`GET /evaluation/monthly` menambah `kelurahan_total`, `random_coverage_pct`, `area_source`,
dan `vs_random` per metode. `GET /evaluation/monthly/backtest` menambah per periode `random`
(`coverage_pct`, `expected_covered`), per metode `vs_random`, per uji tanda `pai_wins`, pada
skenario tetap `area_pct`/`pai`/`vs_random`, serta `area_total_km2` dan `criterion`
(`months`, `min_margin_pct`, `min_pai`). Bukti pilihan metode (`method_choice.evidence`)
menambah `margin_pct`, `model_pai`, `met`, `criterion`. Seluruhnya penambahan field.

**22 November 2026 (catatan 195).** `GET /evaluation/monthly/backtest` memakai rekaman pilihan
naskah (`config/ranking/uji-naskah.yaml`) untuk baris `MODEL` dan `MODEL_FIXED` bila cakupan
`VEHICLE`, seluruh wilayah, dan `top_n` ≤ 6; field baru `recorded` (`source`,
`monthly_months`, `monthly_differing`, `fixed_months`, `fixed_differing`) atau `null`.

### 2.11i Produk bulanan (Modul 4 mekanisme, 6 November 2026; empat tahap sejak 19 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/monthly-products` | `monthly_product:read` | daftar bulan + status, bulan yang disarankan |
| POST | `/monthly-products {month}` | `monthly_product:draft` (Analis Intelkam; Administrator tidak lagi sejak 17 November 2026) | draf dari peringkat bulan itu — **dibekukan otomatis** bila belum (`facts.ranking_frozen_by_draft`, audit `FREEZE_RANKING` detail `by: draft`); item = `draft_top_n` kelurahan teratas dengan pola (jenis dominan, blok jam puncak) dan usulan dari function-rules; 409 bila sudah ada |
| GET | `/monthly-products/{month}` | `monthly_product:read` | item, tahap, kegiatan |
| POST | `/monthly-products/{month}/analyst {items[{kelurahan,status,text?,reason?}], note?}` | `monthly_product:draft` | ACCEPTED / REVISED (teks + alasan wajib) / REJECTED (alasan wajib); status → ANALYST_REVIEWED = **menunggu telaah Kasat Intelkam** (`awaiting_review`); sebelum 17 November 2026: menunggu Pimpinan (`awaiting_decision: true`, `next_stage: PIMPINAN`) |
| POST | `/monthly-products/{month}/kasat {outcome, reason?}` | `monthly_product:validate` (Kasat Intelkam) | **dihidupkan lagi 17 November 2026 (0026):** telaah atas produk berstatus ANALYST_REVIEWED (atau KBO_CHECKED tinggalan). `ACCEPTED` → VALIDATED = menunggu Pimpinan (`awaiting_decision`); `REJECTED` → kembali DRAFT, **alasan wajib** (400 bila kosong). Tidak mengubah isi usulan. Audit `VALIDATE_MONTHLY_PRODUCT` |
| POST | `/monthly-products/{month}/kbo {outcome, reason?}` | `monthly_product:review` (KBO) | **dihidupkan lagi 19 November 2026 (0029):** pemeriksaan mutu atas produk ANALYST_REVIEWED. `ACCEPTED` → KBO_CHECKED = menunggu telaah Kasat (`awaiting_review`); `REJECTED` → kembali DRAFT, alasan wajib. Audit `REVIEW_MONTHLY_PRODUCT_KBO`. Telaah Kasat kini hanya menerima KBO_CHECKED |
| POST | `/monthly-products/{month}/wakasat {outcome, reason?}` | `monthly_product:examine` (Wakasat Intelkam) | **21 November 2026 (0031, catatan 188; naskah Taskap revisi Gambar 4.3):** pemeriksaan atas produk KBO_CHECKED. `ACCEPTED` → WAKASAT_CHECKED = menunggu telaah Kasat (`awaiting_review`); `REJECTED` → kembali DRAFT, alasan wajib. Audit `REVIEW_MONTHLY_PRODUCT_WAKASAT`. Sejak itu KBO_CHECKED berarti menunggu Wakasat (`awaiting_wakasat`), dan telaah Kasat hanya menerima WAKASAT_CHECKED |
| POST | `/monthly-products/{month}/work-log {quality_sigap, quality_manual?, received_at?, data_ready_at?, map_ready_at?, note?}` | `monthly_product:review` (KBO) | **21 November 2026 (0032, catatan 188; naskah Tabel 4.17 dan Lampiran L huruf D):** mencatat skor mutu draf (empat unsur rubrik, tiap unsur 0–2) dan cap waktu kerja. 400 bila unsur kurang, skor di luar 0–2, atau urutan waktu terbalik. Balasan = ringkasan (`quality_*_total`, `minutes_ready_to_validated`, …) yang juga tampil sebagai `work` pada `GET /evaluation/monthly`. `draft_ready_at` dan `validated_at` diturunkan dari catatan sistem. Audit `RECORD_MONTHLY_WORK_LOG` |
| POST | `/monthly-products/{month}/decide {selected[{kelurahan,action?}], reason?}` | `monthly_product:decide` (Pimpinan) | hanya dari VALIDATED (sudah ditelaah Kasat; 409 bila belum); menetapkan jumlah dan kelurahan prioritas; yang ditolak analis tidak dapat dipilih; → DECIDED |
| POST | `/monthly-products/{month}/items/{kelurahan}/actions {unit?, acted_at, place, action, result?}` | `monthly_product:execute` (Fungsi, Polsek) | kegiatan nyata; Polsek hanya kelurahan di polseknya (404) |

Tabel `monthly_products`, `monthly_product_items`, `monthly_product_stages`, `monthly_actions`
(0021). Audit: `DRAFT_/REVIEW_/VALIDATE_/DECIDE_MONTHLY_PRODUCT`, `RECORD_MONTHLY_ACTION`.
`GET /monthly-products/{month}` memuat `next_stage` (`ANALYST` / `KASAT` / `PIMPINAN`),
`awaiting_review`, dan `awaiting_decision`. `GET /notifications` memberi Kasat Intelkam
antrean produk yang menunggu telaahnya.
Peringkat awal (tabel 0020) dan keputusan Pimpinan (item `selected`/`decided_action`,
tahap PIMPINAN) tersimpan terpisah.

### 2.11h Peringkat bulanan kelurahan (Modul 2–3 mekanisme, 6 November 2026; model 17 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/rankings/options` | `ranking:read` | metode: **MODEL** (gradient boosting; metode utama sejak 17 November 2026, menggantikan keputusan 2A), pembanding HISTORY_3M, HISTORY_12M, HISTORY_1M, ANNUAL — masing-masing dengan `kind` dan `available`; `default_method` = metode dasar usulan hasil penjaga, `configured_method`, `method_choice` (`reason`, `evidence`), `model` (kartu model); cakupan (ALL_3C/VEHICLE, bawaan VEHICLE), bulan yang disarankan, daftar yang sudah dibekukan |
| GET | `/rankings?month=YYYY-MM&method=&scope=` | `ranking:read` | peringkat 65 kelurahan; `frozen: true` bila sudah dibekukan, selain itu hitungan saat ini |
| POST | `/rankings/freeze {month, method?, scope?, data_cutoff?}` | `ranking:manage` (Administrator) | membekukan beserta batas data, versi metode, jumlah laporan menunggu konfirmasi; 409 bila sudah ada; audit `FREEZE_RANKING` |

Tanpa `method`, `GET /rankings` dan `POST /rankings/freeze` memakai metode dasar usulan
bulan itu (`ranking.operational`): MODEL bila cakupannya pada bulan-bulan uji terakhir lebih
tinggi daripada pembanding terbaik, selain itu peta historis. Baris MODEL membawa
`basis.factors` — kontribusi tiap masukan, dihitung dari pohon model. CHECK `method`
diperluas pada 0024. Sejak 19 November 2026 model mengikuti naskah Lampiran 8 E (catatan 185);
`basis.factors[].effect_pct` adalah pengaruh masukan sebagai persen (model berskala log).
`GET /evaluation/monthly/backtest` menambah `fixed` (skenario tetap) dan menerima `top_n`
4, 6, atau 8.

Tabel `monthly_rankings` + `monthly_ranking_rows` (0020). Perkiraan = keluaran model, atau
rata-rata bulanan pada bulan dasar untuk peta historis; hanya kejadian yang **dilaporkan**
sampai batas data; seri menurut nama.
IKW (frekuensi 12 bulan, tren, konsistensi; `config/ranking/monthly.yaml`, PROPOSED)
tampil di samping, tidak menentukan urutan.

### 2.11g Pembakuan laporan kejadian (Modul 1 mekanisme, 6 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/crimes/standardization` | `crime:triage` | antrean: kelurahan tertunda (`area_pending`) dan dugaan ganda (`SUSPECTED`), beserta jumlahnya dan pilihan kelurahan per kecamatan |
| POST | `/crimes/{code}/area {location_code, note?}` | `crime:triage` | memastikan kelurahan (harus di kecamatan yang sama); revisi `location`; audit `CONFIRM_CRIME_AREA` |
| POST | `/crimes/{code}/duplicate {status: CONFIRMED/CLEARED, duplicate_of?, note?}` | `crime:triage` | mencocokkan dugaan ganda; revisi `duplicate_status`; audit `RESOLVE_CRIME_DUPLICATE` |
| GET | `/crimes/{code}/revisions` | `crime:read` | riwayat koreksi |
| GET | `/crimes?vehicle_object=&area_pending=&duplicate_status=` | `crime:read` | saringan baru; tiap baris memuat keempat penanda dan `data_source` |

`POST /crimes` (entri petugas) kini mengisi `data_source = ENTRI:<polsek/fungsi/peran>`,
`receiving_unit`, `vehicle_object`, `area_pending`, dan menandai dugaan ganda
(sejenis, lokasi sama, ±1 hari — PROPOSED). Perubahan status juga menulis revisi.

**Mutu data (18 November 2026, naskah Taskap 4.1; catatan 184)** — semuanya `crime:triage`:

| Method | Path | Keterangan |
|---|---|---|
| GET | `/data-quality` | `completeness` (kelurahan, jam, koordinat, objek sasaran, tempat kejadian: terisi dan %), `flags` (jumlah per tanda), `counting` (`official`, `linked_reports`, `additional_verified`, `awaiting_match`, `awaiting_verification`) |
| GET | `/data-quality/flags?kind=&limit=` | kejadian bertanda `NO_TIME`, `NO_TARGET`, `NO_PLACE`, `LABEL_OBJECT`, `REPORT_BEFORE_INCIDENT`; aturan tertulis, bukan model |
| GET | `/data-quality/matches` | laporan warga terverifikasi yang belum diputuskan, masing-masing dengan paling banyak 5 usulan kejadian resmi (wilayah sama, ±3 hari) |
| POST | `/citizen-reports/{code}/match {decision, incident_code?, reason}` | `MATCHED` (wajib `incident_code`) / `NOT_MATCHED`; `reason` wajib; 409 bila laporan masih RECEIVED; audit `MATCH_CITIZEN_REPORT` |

**Dampak dan IKW (19 November 2026, naskah final B.4.2 dan Lampiran 9):** `POST
/crimes/{code}/impact {loss_status, injury_level, status, source}` (`crime:triage`; `source`
wajib; `VERIFIED` ditolak bila masih ada isian `UNKNOWN`; audit `RECORD_CRIME_IMPACT`) dan
`GET /data-quality/impact` (laporan tiga bulan terakhir yang dampaknya belum terverifikasi).
Baris `/rankings` membawa `basis.ikw` = `{value, category, status, frequency, impact,
recurrence, impact_reports, impact_verified, review_now, quartiles}`; `ikw` bernilai `null`
bila berstatus `DITAHAN`. Kolom dampak pada `crime_incidents` (0028).

`POST /crimes/{code}/duplicate` kini mewajibkan `note` (alasan). Kolom `citizen_reports`
`matched_incident_id`, `match_decision`, `match_reason`, `matched_by`, `matched_at` (0027).

### 2.11f Babinkamtibmas dan buletin kelurahan (tahap 3, 2 November 2026)

| Method | Path | Permission | Keterangan |
|---|---|---|---|
| GET | `/public/babin?kelurahan=` | — | nama, pangkat, **nomor dinas**, tautan grup; tanpa nomor WhatsApp Babin/chat id |
| GET | `/babin` | `babin:read` | daftar lengkap |
| PUT | `/babin/{kelurahan}` | `babin:manage` (Administrator) | buat/ubah; audit `CREATE_BABIN`/`UPDATE_BABIN` |
| GET | `/bulletins?week=&status=` | `bulletin:read` | daftar + `suggested_week` |
| POST | `/bulletins/generate {week?}` | `bulletin:manage` (Administrator) | DRAFT seluruh kelurahan dari minggu Senin–Minggu itu; draf disegarkan, yang disetujui tidak disentuh |
| POST | `/bulletins/{id}/approve` | `bulletin:approve` (**Pimpinan**) | penerbitan ke masyarakat — human-in-the-loop |
| GET | `/messaging/bulletins/pending` | kunci bot | APPROVED belum terkirim + `telegram_chat_id`/`whatsapp_number` |
| POST | `/messaging/bulletins/{id}/sent` | kunci bot | hasil per kanal; SENT bila ada yang `ok`; audit `SEND_BULLETIN` |

Tabel `babinkamtibmas`, `bulletins` (0017). Isi buletin: kejadian 3C minggu itu di kelurahan,
imbauan ACTIVE kecamatan, rekomendasi yang disetujui/diubah Pimpinan, ajakan dari
function-rules — aturan, bukan model bahasa (`services/bulletin.py`). Bot mengirim ke grup
Telegram kelurahan dan/atau WhatsApp Babin (API resmi tidak menjangkau grup WhatsApp); menu
bot `/babin` dan `/dasbor`.

### 2.11c Kanal perpesanan — bot Telegram / WhatsApp (8 Oktober 2026)

Keputusan pemilik proyek: laporan masyarakat juga dapat masuk lewat **bot Telegram** (dan
**WhatsApp Business Platform** setelah akun bisnis Meta tersedia), dan pengenal percakapan
**boleh disimpan** untuk mengabari perkembangan laporan. Layanan bot ada di `apps/bot`; ia
tidak menyentuh basis data dan hanya memanggil endpoint di bawah ini dengan kunci bersama
`X-Messaging-Key` (= `MESSAGING_API_KEY`). Kunci kosong → 503; kunci salah → 401.

| Method | Path | Kunci | Keterangan |
|---|---|---|---|
| POST | `/messaging/reports` | bot | isi sama dengan `POST /public/citizen-reports` + `channel`, `chat_id`; kuota 10/jam **per percakapan**; menyimpan `citizen_report_contacts`; tanpa `claim_token` |
| POST | `/messaging/attachments` | bot | multipart `berkas` + `channel`, `chat_id` → `handle` |
| GET | `/messaging/reports?channel&chat_id` | bot | laporan milik percakapan itu (untuk `/status`), tanpa penilaian petugas |
| GET | `/messaging/updates?channel` | bot | laporan yang `status` ≠ `last_notified_status` |
| POST | `/messaging/updates/ack` | bot | menandai kabar terkirim; audit `NOTIFY_CITIZEN_REPORTER` |

Tabel `citizen_report_contacts` (migration 0013): `report_id` (unik, FK CASCADE), `channel`
(TELEGRAM/WHATSAPP), `chat_id`, `last_notified_status`. Pada WhatsApp `chat_id` adalah nomor
telepon — data pribadi — sehingga **tidak ada endpoint berperan** yang mengembalikannya; test
`test_officer_screens_never_receive_the_chat_id` menjaganya. Audit `SUBMIT_CITIZEN_REPORT`
mencatat `channel` tanpa `chat_id`.

### 2.12 Dashboard & Executive Brief

| Method | Path | Permission |
|---|---|---|
| GET | `/dashboard/summary` | `dashboard:read` |
| GET | `/dashboard/trends` | `dashboard:read` |
| GET | `/dashboard/active-warnings` | `dashboard:read`, `warning:read` |
| GET | `/dashboard/leadership` | `dashboard:read` — ✅ **ADA** |
| GET | `/notifications` | `dashboard:read` — ✅ **ADA**; sejak 12 November 2026 kelompoknya: `PANIC`, `MONTHLY_PRODUCT` (decide: menunggu penetapan; draft: draf belum dikirim), `BULLETIN` (`bulletin:approve`), `CITIZEN_REPORT`, `REVIEW` — kelompok rantai harian `WARNING`/`DECISION`/`PREDICTION`/`OPERATION`/`PATROL_PLAN` dihapus (catatan 179) |

**`/dashboard/leadership` (TASK 150).** Permintaan pemilik proyek, 2 September 2026: layar
beranda yang tersusun mengikuti urutan pertanyaan seorang pimpinan, bukan urutan
ketersediaan data. Satu endpoint membawa tujuh blok karena ketujuhnya dibaca bersamaan pada
satu layar, dan blok yang dipisah dapat menjawab jendela waktu yang berbeda tanpa apa pun di
layar yang menunjukkannya.

Empat hal pada kontraknya yang menentukan cara membacanya:

1. **`reports_24h` mencacah tiga jenis catatan terpisah** — `crime_incidents`,
   `intelligence_reports`, `citizen_reports` — beserta totalnya. Menyajikan total saja akan
   membuat pembaca menyimpulkan hal yang berbeda dari yang dihitung. `intelligence_reports`
   dicacah per **hari** karena tabelnya hanya menyimpan `report_date` tanpa jam; responsnya
   membawa `intelligence_date` dan menyatakan hal itu pada `basis`.

2. **`citizen_reports` tanpa `location_id` tidak dibuang.** Sebagian laporan masyarakat
   tidak punya lokasi yang cocok dengan master lokasi. Bagi pengguna tanpa batas wilayah
   laporan itu tetap dicacah dan jumlahnya disebut terpisah
   (`citizen_reports_without_location`, `unattributed_reports`); bagi pengguna ber-cakupan
   wilayah ia tidak ditampilkan, karena tidak dapat dipastikan berada di wilayahnya.
   `JOIN` biasa akan membuangnya untuk semua orang, dan selisihnya tidak akan terlihat.

3. **`area_status` memetakan EMPAT kelas risiko ke TIGA nama status** (Aman/Waspada/Siaga),
   dan pemetaannya dibaca dari `config/risk/warning-thresholds.yaml` blok
   `leadership_display.area_status`. Responsnya selalu membawa `mapping` dan
   `mapping_status`, dibaca apa adanya dari konfigurasi — **DITETAPKAN (U-22)
   9 September 2026**, lihat catatan di bawah.
   Skor kecamatan memakai definisi yang sama dengan `/map/current-risk`, yaitu sel
   tertinggi, dijaga `test_area_status_follows_the_same_definition_the_map_uses`.

4. **`top_report_areas` memeringkat volume laporan, bukan risiko.** Responsnya tidak
   membawa `risk_score` maupun `risk_class` sama sekali, dan tingkatnya
   (Kritis/Sedang/Rendah) relatif terhadap wilayah dengan laporan terbanyak pada jendela
   yang tampil. `policy.recommendations` seluruhnya berlabel `source: RULE`.

> **DITETAPKAN (U-22), 9 September 2026: pemetaan status wilayah.** Nama Aman/Waspada/Siaga
> diminta pemilik proyek; sistem memiliki empat kelas risiko sedangkan namanya tiga, jadi
> dua kelas harus digabung dan penggabungan itu mengubah makna. Yang ditetapkan adalah
> `HIGH + CRITICAL -> SIAGA`, dipilih karena kesalahan kedua arah tidak sepadan:
> menggabungkan dari bawah akan menyebut wilayah `MODERATE` sebagai "Aman".
>
> Konsekuensinya tetap berlaku dan tetap dinyatakan layar: wilayah `CRITICAL` dan `HIGH`
> tampil dengan satu nama yang sama, sehingga yang membedakan keduanya adalah angka
> skornya — yang selalu ikut tampil.
>
> **Tingkat volume laporan (`top_report_areas.level_status`) TIDAK ikut ditetapkan** dan
> tetap `PROPOSED`. Ambang 0,70 dan 0,40 tidak pernah menjadi bagian U-22, dan ia bahkan
> bukan tentang risiko: menetapkannya menuntut pertanyaannya sendiri, yaitu apakah
> "Kritis" pantas disematkan pada wilayah yang hanya ramai melapor.

> `NOT SPECIFIED` (U-11): sumber konten **Executive Brief**. Belum ada entitas, penyedia, maupun task di roadmap. Endpoint `/executive-brief` **tidak didefinisikan** sampai diputuskan apakah kontennya dihasilkan template rule atau model bahasa (keputusan bisnis + kebijakan).

### 2.13 Sistem

| Method | Path | Permission |
|---|---|---|
| GET | `/health` | — |
| GET | `/openapi.json` | — (non-produksi) |

---

## 3. KEAMANAN

- Rate limiting pada `/auth/login` dan endpoint `run`/`export` (CLAUDE.md §28).
- Secure headers dan CORS terbatas pada origin yang dikonfigurasi.
- Setiap respons membawa `request_id` untuk korelasi dengan audit dan log.
- Endpoint `export` dan detail data sensitif mencatat audit `VIEW_SENSITIVE_DATA` / `EXPORT_DATA`.
- Pesan error tidak memuat query, stack trace, atau struktur internal.

## 4. YANG DITETAPKAN PADA TASK BERIKUTNYA

Skema request/response per endpoint, contoh payload, dan aturan validasi rinci ditulis bersama implementasi (TASK 030–040) dan diverifikasi lewat OpenAPI + test. Dokumen ini menetapkan bentuk kontrak, bukan menggantikan OpenAPI.


---

## 8. CATATAN PENEGAKAN PADA `PATCH /users/{code}`

Empat penolakan ditegakkan endpoint ini, dan ketiganya diperiksa **terhadap keadaan basis
data**, bukan terhadap nama peran — sehingga tetap benar bila nama peran berubah atau
`config/rbac/permissions.yaml` disesuaikan.

| Keadaan | Jawaban | Alasan |
|---|---|---|
| Badan memuat bidang kredensial | `400` | Password hanya ditetapkan lewat CLI di server (TASK 050). Bidang lain yang tak dikenal diabaikan diam-diam; yang menyerupai kredensial **ditolak dengan tegas** supaya kekeliruannya terlihat |
| Pengguna mengubah perannya sendiri | `409` | Tanpa ini, seorang Administrator dapat mengangkat dirinya menjadi Pimpinan dan seluruh pemisahan kewenangan runtuh |
| Perubahan menghabiskan pemegang `commander_decision:approve` yang masih aktif | `409` | Berlaku untuk pemindahan peran **maupun** penonaktifan akun: keduanya mematikan rantai persetujuan dengan cara yang sama persis |
| Peran ber-cakupan diberikan tanpa atributnya | `400` | Akun `OWN_JURISDICTION` tanpa `polsek` akan ditolak setiap endpoint ber-cakupan dan tampak seperti sistem rusak |

Audit `UPDATE_USER` memuat nilai sebelum dan sesudah untuk keempat bidang yang boleh
berubah. **Nilai bidang kredensial tidak pernah masuk ke sana** — hanya namanya, dan hanya
pada catatan penolakan.


### Catatan 7 Oktober 2026 — `GET /recommendations`

Setiap baris kini membawa `threat_type`, `time_window`, `risk_score`, `kecamatan`, `kelurahan` dari prediksi sumbernya (tambahan, kompatibel ke belakang), supaya layar rekomendasi menjawab apa/di mana/kapan/seberapa besar tanpa membuka layar lain.
