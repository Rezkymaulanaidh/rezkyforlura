# Ditangkap Menara: Cara SpaceX Menangkap Ship 42 dari Orbit (2026)

> **Status riset:** 21 Desember 2026, ±11.50 UTC. Fokus: perkembangan **2026** — Block 3/Raptor 3, Flight 14 (orbit pertama), Flight 15 (Ship 42 ditangkap), dan Flight 16 (uji tangkap ganda, dijadwalkan 21 Des 2026 21.00 UTC). Saat naskah ini ditulis, Flight 16 belum diluncurkan.
>
> **VO terukur:** `assets/audio/vo/starship-catch-2026-vo.wav` — **480,81 detik (8:00,81)**, 24 kHz mono. Segmen di bawah memakai timing hasil penyelarasan VO (bukan estimasi lagi): total komposisi **481,00 dtk**.
>
> **Format:** long-form 6–8 menit, 1920×1080 60fps, Bahasa Indonesia santai-informatif. **VO 100% direkam user** (tidak ada TTS). **BGM/SFX** sudah disintesis lokal dengan numpy: `assets/audio/bgm/starship-catch-bgm.mp3` (481 dtk, -29 LUFS) dan 13 file `assets/audio/sfx/ss-*.wav`; generator di `scripts/synth-starship-audio.py`. Komposisi: `compositions/starship-catch-2026.html` (total 481,00 dtk, 179 cue SFX).
>
> **Visual:** hanya foto stok/ilustrasi + animasi 2D/3D buatan sendiri; **tanpa stock video**. Palet RFL: bg `#1d1d1d`, teks `#ffffff`, abu terang `#bebebe`, abu gelap `#767676`, aksen ungu `#8529b0`, font Inter. Watermark `assets/images/brand/rfl-wordmark.png` statis di kiri atas sepanjang video. Tanpa intro/outro tetap dan tanpa CTA tetap. Foto arsip berlisensi tercatat di `assets/images/stock/README.md`.
>
> **Catatan:** timing tiap segmen di bawah sudah diselaraskan ke VO (480,81 dtk) dan dipakai di komposisi. Bila naskah/VO direkam ulang, ukur ulang dengan `ffprobe` lalu sesuaikan `data-start` dan `data-duration`.

---

## Aturan gerak & audio (wajib, permintaan user 21 Des 2026)

Video **tidak boleh terasa diam**: kompleks, penuh gerak, grafis, dan motion graphics dari awal sampai akhir.

- **Visual:** setiap saat minimal 2 lapisan bergerak (kamera/parallax, grid/partikel, garis data, teks kinetik, cahaya). **Tidak ada bidikan diam lebih dari ±1 detik**; hold statis dilarang, termasuk pada foto stok — semua foto wajib push-in/pan/parallax/mask reveal/speed-ramp halus.
- **Motion graphics:** diagram teknis hidup (aliran propelan, lintasan, winch/katrol, grid fin, urutan mesin 3→2→1, dashboard data), angka berjalan, garis ukur, callout, split-screen, transisi antar-segmen yang saling tumpang tindih. Gaya: geometris, presisi, gelap-minimalis RFL.
- **Ritme:** ganti beat visual tiap ±1–2 detik mengikuti VO; jangan ada satu komposisi menganggur menunggu kalimat selesai. Gerak mikro (drift, pulse, grain bergerak, light sweep, partikel) selalu aktif.
- **Audio:** bed BGM instrumental kontinu sepanjang video (di-duck saat VO), SFX tekstur/transisi tiap ±2–4 detik; **tidak ada keheningan total lebih dari ±0,5–1 detik** di tengah video. Jeda napas VO diisi bed/SFX, bukan hening. Ekor akhir boleh memudar singkat.
- **Dilarang:** frame hitam diam, teks muncul lalu diam lama, foto stok dipajang mati, potongan tanpa gerak kamera, jeda audio kosong beberapa detik.
- **Cek nanti:** setelah VO ada, susun beat sheet per ±1,5 detik; sampling beberapa frame untuk memastikan tidak ada hold; ukur audio untuk memastikan tidak ada gap hening; `ffprobe` untuk durasi; `npm run lint` 0 error; Earshot QA CI harus lolos.

### Peta beat gerak per segmen

| Segmen | Beat visual wajib (bergerak terus) |
|---|---|
| S1 | Orbit melintasi bola Bumi → garis cahaya masuk atmosfer → foto Ship 42 terungkap dengan parallax + partikel ungu → teks "Booster 22 hilang" retak/glitch halus |
| S2 | Timeline 2026 hidup: 4 node muncul berurutan, garis lintasan berubah bentuk, thumbnail bergerak pelan, counter orbit/ketinggian berjalan |
| S3 | Roket terurai berlapis (booster terpisah dari ship), garis ukur memanjang, kamera zoom ke menara, siluet 146 m tumbuh dibanding gedung |
| S4 | Potongan menara hidup: winch berputar, kabel bergerak, carriage naik-turun, lengan membuka-menutup, track menyala, ikon 3 fungsi berganti |
| S5 | Diagram Raptor 3: dua jalur propelan mengalir ke preburner → turbin berputar → ruang bakar menyala; partikel gas, tekanan/panas berdenyut, nozzle close-up |
| S6 | Lintasan booster: MECO → hot staging berkedip → balik arah → grid fin mengoreksi lintasan → landing burn → lengan menutup → booster turun ke mount |
| S7 | Orbit Bumi berputar, garis deorbit masuk atmosfer, heat glow, checklist Hawaii/Chile bercentang, hitung 18 detik dengan 3→2→1 mesin, lengan menutup |
| S8 | Split-screen kaki Falcon 9 vs Super Heavy tanpa kaki, neraca massa bergerak, perbandingan air vs menara, label "inspeksi tetap perlu" muncul dinamis |
| S9 | Dinding checklist kriteria berkedip, satu indikator berubah oranye, peta divert ke Teluk, landing burn di laut, ikon FTS, kontras Ship 42 tetap ditangkap |
| S10 | Timeline hasil flight 2026 dengan centang/silang berurutan, grafik booster vs ship tumbuh, skor "full recovery: belum" berdenyut |
| S11 | Dua lintasan (booster dari samping, ship dari orbit) menuju menara, jadwal Flight 16, kamera pull-back ke menara dan langit, teks penutup bergerak, fade out singkat |

---

## Rencana segmen (VO terukur 8 menit 00,81 detik → komposisi 481,00 dtk)

### S1 — Pembuka: roket pulang, ditangkap di udara (0,00–40,00 · 40,00 dtk)

**VO:**
> Bayangkan roket sebesar gedung kembali dari orbit setelah dua puluh dua jam di angkasa. Dia masuk atmosfer dengan kecepatan ribuan kilometer per jam, terbakar panas, lalu... bukan mendarat di laut, bukan di landasan, tapi ditangkap dua lengan baja raksasa di atas menara. Itu terjadi 14 November 2026. Namanya Ship 42: untuk pertama kalinya, tahap atas Starship pulang dari orbit dan ditangkap menara. Tapi cerita Flight 15 nggak sesederhana itu: kapalnya berhasil, boosternya hilang. Di situ kita mulai melihat betapa rumitnya teknologi ini.

**Teks layar:** "14 November 2026" · "Ship 42 ditangkap dari orbit" · "Booster 22 hilang" · "Bukan akhir yang sederhana"

**Visual:** hook dingin — animasi garis orbit Bumi mengarah ke Texas, potongan foto Ship 42 di lengan menara muncul dari kegelapan; teks muncul satu per satu; watermark RFL tetap.

**SFX/BGM:** drone rendah + whoosh masuk; satu sub-drop saat "ditangkap"; pulse pelan mulai.

---

### S2 — Kenapa 2026 ini berbeda (40,00–75,00 · 35,00 dtk)

**VO:**
> Sepanjang 2026, Starship berubah cepat. Mei, Block 3 dan Raptor 3 terbang perdana dari Pad 2. Juli, Starship mulai membawa Starlink V3. September, Flight 14 jadi penerbangan orbital pertama: 26 satelit dilepas, lalu Ship 41 mendarat di Pasifik karena misi diperpendek setelah masalah mesin. Jadi sebelum November, tahap atas Starship selalu berakhir di air. Flight 15 mengubah itu. Kenapa menangkap tahap atas lebih sulit daripada booster? Karena dia datang dari orbit.

**Teks layar:** "Mei — Block 3 + Raptor 3" · "Juli — Starlink V3" · "September — orbit pertama" · "November — Ship 42" · "Dari orbit, bukan dari ketinggian biasa"

**Visual:** timeline horizontal 2026 dengan 4 titik; tiap titik memakai thumbnail foto stok/ilustrasi; garis lintasan berubah dari lengkung suborbital ke orbit penuh; animasi "air" vs "menara".

**SFX/BGM:** tick saat tiap titik timeline muncul; whoosh kecil saat garis berubah jadi orbit.

---

### S3 — Anatomi roket dan menara (75,00–115,25 · 40,25 dtk)

**VO:**
> Biar jelas, kita bedah kendaraannya. Starship terdiri dari dua tahap. Di bawah ada Super Heavy: tinggi 72,3 meter, diameter 9 meter, 33 mesin Raptor 3, total dorongan sekitar 80 meganewton saat lepas landas. Di atasnya Ship, sekitar 50 meter, dengan enam mesin: tiga Raptor untuk atmosfer dan tiga Raptor Vacuum untuk ruang hampa. Total tingginya sekitar 124 meter. Untuk menangkapnya, SpaceX pakai menara setinggi sekitar 146 meter di Starbase, Texas. Itulah Mechazilla, dan dua lengannya adalah "capit" raksasa yang kita lihat di video.

**Teks layar:** "Super Heavy: 72,3 m · 33 Raptor 3 · ±80 MN" · "Ship: ±50 m · 6 Raptor" · "Tumpukan: ±124 m" · "Menara: ±146 m"

**Visual:** animasi 2D/3D roket terurai: booster dan ship terpisah, label ukuran dan mesin; kamera zoom ke menara Mechazilla; siluet tinggi menara dibandingkan gedung/tumpukan roket; garis ukur ungu.

**SFX/BGM:** mekanis halus saat bagian roket terpisah; tick untuk angka; pulse BGM tetap rendah.

---

### S4 — Cara menara bergerak dan menangkap (115,25–147,30 · 32,05 dtk)

**VO:**
> Tapi Mechazilla bukan cuma menara dengan dua lengan. Di sisi menara ada carriage yang naik-turun di rel. Di dasar, winch dan kabel baja menariknya lewat katrol di puncak. Dua lengan baja itu dibuka dan ditutup aktuator hidraulik linier. Di atas lengan ada track untuk menggeser dan memosisikan roket. Jadi menara ini merangkap tiga pekerjaan: derek raksasa, penyangga saat roket di landasan, dan penangkap saat roket pulang. Semua harus bekerja dengan timing yang tepat.

**Teks layar:** "Carriage di rel" · "Winch + kabel + katrol" · "Aktuator hidraulik" · "Track untuk posisi" · "Derek · Penyangga · Penangkap"

**Visual:** animasi potongan menara (side view): winch di dasar, kabel naik ke katrol puncak, carriage turun-naik; lengan membuka-menutup; highlight track; tiga ikon fungsi menara muncul bergantian.

**SFX/BGM:** suara motor winch rendah (synth), klik hidraulik lembut saat lengan menutup; tick tiap fungsi.

---

### S5 — Jantung teknologi: Raptor 3 (147,30–188,40 · 41,10 dtk)

**VO:**
> Jantung teknologinya ada di mesin Raptor 3. Mesin ini pakai metana cair dan oksigen cair yang didinginkan di bawah titik didihnya supaya lebih padat. Siklusnya disebut full-flow staged combustion. Seluruh bahan bakar dan oksigen lewat dua preburner terpisah, berubah jadi gas panas, memutar turbin pompa, lalu dibakar di ruang utama. Nggak ada propelan yang dibuang sia-sia seperti di mesin gas generator. Hasilnya lebih efisien dan bersih untuk dipakai berulang. Tapi konsekuensinya? Tekanan dan panasnya ekstrem, dan turbin oksigen harus tahan lingkungan yang sangat korosif. Raptor 3 dianggap salah satu mesin roket paling sulit di dunia.

**Teks layar:** "Metana cair + oksigen cair" · "Full-flow staged combustion" · "Dua preburner → turbin → ruang bakar" · "Efisien, tapi ekstrem"

**Visual:** animasi diagram aliran mesin: dua jalur propelan masuk preburner, berubah gas, memutar turbin, menyatu di ruang bakar; partikel gas ungu/putih; potongan close-up nozzle; teks peringatan tekanan/panas.

**SFX/BGM:** whoosh gas halus, low rumble saat ruang bakar menyala; denyut musik sedikit naik.

---

### S6 — Perjalanan booster dan momen penangkapan (188,40–236,00 · 47,60 dtk)

**VO:**
> Sekarang ikuti booster-nya. Dua menit setelah lepas landas, sebagian besar mesin Super Heavy mati, lalu hot staging: Ship menyalakan mesinnya dan lepas dari booster. Booster membalik, menyalakan lagi mesinnya untuk boostback, membalikkan arah pulang. Setelah itu dia meluncur tanpa mesin, diarahkan sirip kisi atau grid fin. Di Block 3, grid fin-nya tiga, dan dua di antaranya punya titik penahan untuk ditangkap. Posisinya sengaja lebih rendah supaya tidak terlalu panas saat hot staging. Sekitar enam menit setelah lepas landas, mesin inti dinyalakan untuk landing burn, memperlambat roket sampai hampir menggantung, lalu bergeser ke tengah menara. Lengan menutup, mesin dimatikan, dan beban roket pindah ke lengan. Kalau mulus, booster diturunkan ke landasan peluncur.

**Teks layar:** "T+2:19 MECO" · "Hot staging" · "Boostback" · "Grid fin = kemudi + titik tangkap" · "Landing burn ±T+6 menit" · "Lengan menutup → mesin mati"

**Visual:** animasi lintasan vertikal: roket naik, hot staging, booster balik; close-up grid fin dan titik penahan; animasi booster hampir hover di samping menara lalu bergeser ke tengah; lengan menutup; booster turun ke launch mount.

**SFX/BGM:** sub-drop saat hot staging; whoosh balik; tick di tiap milestone; "clunk" berat saat lengan menerima beban.

---

### S7 — Ship 42: dari orbit ke lengan menara (236,00–289,70 · 53,70 dtk)

**VO:**
> Booster datang dari ketinggian sekitar 60–70 kilometer; Ship datang dari orbit. Flight 15 lepas landas 13 November 2026, membawa 26 satelit Starlink V3, dan mengelilingi Bumi sekitar 14 kali. Lebih dari 20 jam kemudian, Ship 42 menyalakan satu mesin untuk deorbit, masuk atmosfer, dan lolos pemeriksaan kesehatan di Hawaii dan Chile. Kalau ada yang tidak beres, dia bisa dialihkan ke laut. Kali ini semua sesuai rencana. Tiga mesin Raptor menyalakan landing burn, Ship membalik dan turun perlahan ke lengan Mechazilla. Dalam 18 detik, mesin dikurangi tiga, dua, satu, lalu mati tepat saat lengan menangkapnya. Di luar, ribuan ubin keramik heksagonal melindunginya dari panas reentry; di bawah, empat flap membantunya bermanuver. Semua harus bekerja nyaris sempurna.

**Teks layar:** "13 Nov 2026 · 26 Starlink V3" · "±14 orbit · 22 jam 32 menit" · "Pemeriksaan Hawaii & Chile" · "Landing burn → catch: 18 detik" · "3 → 2 → 1 mesin"

**Visual:** animasi orbit Bumi; garis deorbit masuk atmosfer dengan efek panas ungu/oranye tipis; ikon centang "return check" di Hawaii dan Chile; animasi 18 detik: tiga nyala mesin, ship membalik, lengan menutup; close-up heat shield dan flap.

**SFX/BGM:** radio check/beep pendek; whoosh reentry; hitung mundur visual 3-2-1; sub-drop saat lengan menutup; musik naik tipis lalu mereda.

---

### S8 — Kenapa tidak pakai kaki pendaratan? (289,70–335,20 · 45,50 dtk)

**VO:**
> Kenapa nggak pakai kaki pendaratan seperti Falcon 9? Jawabannya: berat. Kaki itu massa tambahan yang harus dibawa ke atas, belum lagi mekanismenya. Dengan ditangkap menara, Super Heavy dan Ship nggak perlu membawa kaki. Menara sekaligus jadi tempat mendarat, derek, dan landasan peluncur. Untuk Ship, ini berarti dia nggak harus masuk air laut. Bandingkan dengan Flight 14, saat Ship mendarat di Pasifik; kali ini Ship 42 tetap kering dan bisa diperiksa langsung di pad. Tapi ini belum berarti bisa langsung terbang lagi. Inspeksi tetap diperlukan. SpaceX mengejar reuse cepat, tapi Flight 15 baru membuktikan penangkapannya, bukan seluruh siklus reuse-nya.

**Teks layar:** "Tanpa kaki pendaratan = massa lebih ringan" · "Menara = landasan + derek" · "Ship tetap kering, tidak masuk laut" · "Belum berarti langsung terbang lagi"

**Visual:** perbandingan animasi Falcon 9 dengan kaki vs Super Heavy tanpa kaki (siluet); neraca massa sederhana; split screen "air laut" vs "di lengan menara"; label "inspeksi tetap perlu".

**SFX/BGM:** tick perbandingan; suara "air" singkat saat split screen; pulse kembali tenang.

---

### S9 — Kerumitan dan keputusan membatalkan (335,20–385,30 · 50,10 dtk)

**VO:**
> Di sinilah kerumitannya terasa. SpaceX bilang ada ribuan kriteria kendaraan dan landasan yang harus terpenuhi sebelum penangkapan. Sistem booster dan menara harus sehat, plus ada perintah manual flight director. Kalau ada yang melanggar batas, sistem otomatis membatalkan dan mengalihkan roket ke zona aman. Flight 15 menunjukkan itu. Booster 22 cuma menyalakan 32 dari 33 mesin rencana untuk boostback, dan pembakaran berakhir lebih cepat karena bahan bakar rendah. Penyebab pastinya masih diselidiki. Sistem panduan otomatis membatalkan penangkapan, mengalihkan booster ke Teluk Meksiko, melakukan landing burn, lalu menghancurkannya dengan flight termination system setelah mesin mati. Booster hilang, tapi menara aman dan Ship 42 pulang. Itu keputusan tepat.

**Teks layar:** "Ribuan kriteria" · "Flight Director harus memberi GO" · "Gagal kriteria → otomatis divert" · "Flight 15: 32 dari 33 mesin boostback" · "Booster hilang, menara aman"

**Visual:** checklist kriteria yang berkedip hijau lalu satu berubah kuning/oranye; tampilan "ABORT → DIVERT" di peta Teluk Meksiko; animasi booster landing burn di laut lalu ikon FTS; kontras dengan Ship 42 yang tetap mendarat di menara.

**SFX/BGM:** alarm halus, lalu hening singkat saat "abort"; sub-drop saat FTS; musik kembali pelan.

---

### S10 — Pencapaian 2026 dan artinya (385,30–432,00 · 46,70 dtk)

**VO:**
> Jadi, apa arti 2026 sejauh ini? Flight 12 membawa Block 3 dan Raptor 3 terbang perdana, walau boosternya gagal mendarat. Flight 13 mulai menerbangkan Starlink V3, walau boosternya juga jatuh. Flight 14 pertama kali mencapai orbit dan melepas 26 Starlink V3. Lalu Flight 15 mencatat dua hal besar: penerbangan terlama Starship, sekitar 22 jam 32 menit, dan penangkapan tahap atas dari orbit pertama. Tapi pemulihan penuh belum tercapai karena Booster 22 hilang. Analis industri menyebut penangkapan Ship ini langkah besar yang mengurangi risiko reusability; tapi reusability penuh tetap harus dibuktikan.

**Teks layar:** "2026: Block 3 → orbit → ship catch" · "Flight 14: orbit pertama + 26 Starlink" · "Flight 15: ship catch pertama dari orbit" · "Pemulihan penuh: belum"

**Visual:** timeline 2026 dengan ikon hasil tiap flight; grafik batang sederhana "booster" vs "ship" (centang/silang); kutipan singkat "langkah besar" tanpa menampilkan wajah; skor "full recovery: belum".

**SFX/BGM:** chord ungu lembut saat "ship catch"; tick untuk centang; pulse rendah.

---

### S11 — Flight 16 dan penutup (432,00–481,00 · 49,00 dtk)

**VO:**
> Flight 16, dijadwalkan 21 Desember 2026 pukul 21.00 UTC, akan mencoba menangkap keduanya: Booster 23 dan Ship 43. SpaceX menyiapkan cadangan propelan lebih banyak dan memajukan MECO sekitar satu detik. Kalau berhasil, ini jadi pemulihan penuh pertama sistem peluncuran orbit. Ini bukan cerita satu keajaiban, tapi proses: gagal, baca data, perbaiki, coba lagi. Roket yang bisa pulang dan ditangkap menara mengubah cara kita memandang akses ke angkasa. Tapi di balik dua lengan baja itu, ada ribuan keputusan kecil yang harus benar. Itulah teknologi: bukan sihir, tapi keberanian untuk terus memperbaiki. Sampai jumpa di video berikutnya.

**Teks layar:** "Flight 16 · 21 Des 2026 · 21.00 UTC" · "Booster 23 + Ship 43" · "Target: tangkap keduanya" · "Gagal → data → perbaiki → coba lagi"

**Visual:** animasi dua roket menuju menara dari dua arah (booster dari samping, ship dari orbit) dengan garis ungu; peta Starbase dan jadwal; penutup: kamera pull-back memperlihatkan menara dan langit gelap; watermark RFL tetap; tanpa CTA tetap.

**SFX/BGM:** pulse naik perlahan; chord penutup; ekor musik pendek (≤1,5 dtk), tanpa hening panjang.

---

## Arah audio (global, timing mengikuti VO 480,81 dtk)

- **VO:** direkam user; file `assets/audio/vo/starship-catch-2026-vo.wav` (480,81 dtk).
- **BGM:** `assets/audio/bgm/starship-catch-bgm.mp3` — synth lokal numpy, ambient gelap minimalis 72 BPM, 481 dtk, dinormalisasi ke -29 LUFS.
- **SFX:** 13 file `assets/audio/sfx/ss-{tick,tick-hi,whoosh,sub,chord,shimmer,hydraulic,clamp,beep,alarm,abort,ignite,scan}.wav`; 179 cue di komposisi (rata-rata tiap ±2,7 dtk, volume rendah di bawah VO); sintesis lokal numpy di `scripts/synth-starship-audio.py`.
- **Aturan:** tidak ada TTS/VO sintetis; tidak ada penggunaan Earshot untuk membuat audio (hanya QA di CI setelah render).

---

## Catatan akurasi

- **Batas waktu riset:** 21 Desember 2026, ±11.50 UTC. **Flight 16 belum diluncurkan** saat naskah ini ditulis; target SpaceX 21 Desember 2026, 21.00 UTC, setelah percobaan 20 Desember ditunda sekitar 20 menit sebelum jadwal karena kebocoran pada sistem propelan sisi darat. Bila Flight 16 sudah berlangsung sebelum user merekam VO, perbarui kalimat S11 dengan hasil aktual atau ubah menjadi bentuk lampau yang netral.
- **Flight 15 (13–14 Nov 2026):** lepas landas 13 Nov 2026 22.47.36 UTC; Ship 42 ditangkap 14 Nov 2026 pukul 15.20 CST (21.20.08 UTC), durasi misi ±22 jam 32 menit. Ship membawa 26 satelit Starlink V3 dan mengelilingi Bumi ±14 kali. Ini penangkapan tahap atas Starship dari orbit yang pertama.
- **Booster 22 (Flight 15):** 32 dari 33 mesin rencana menyala untuk boostback; boostback berakhir lebih cepat karena massa bahan bakar rendah; akar masalah masih diselidiki. GNC/otomatis membatalkan penangkapan saat coast, mengalihkan ke Teluk Meksiko; landing burn dengan 13 mesin, shutdown saat hover, lalu flight termination system diaktifkan. Jangan menyebut penyebabnya "GNC rusak" — SpaceX sempat menyebut isu GNC, lalu menyatakan GNC bekerja baik; sumber resmi menekankan low fuel mass.
- **Ship 42:** deorbit dengan satu mesin Raptor; entry T+22:10:46; transonic T+22:29:34; subsonic T+22:30:13; landing burn T+22:32:16; landing flip T+22:32:18; 3→2 mesin T+22:32:26; 2→1 mesin T+22:32:33; shutdown dan catch T+22:32:34. Selisih landing burn ke catch = 18 detik.
- **Flight 14 (28 Sep 2026):** penerbangan orbital pertama Starship; 26 Starlink V3 dilepas; misi diperpendek setelah satu mesin RVac mati saat ascent; Ship 41 deorbit lebih awal dan mendarat di Pasifik utara; booster B21 mendarat terkendali di Teluk. Jangan menyebut Flight 14 sebagai "pemulihan penuh".
- **Flight 12 (22 Mei 2026):** debut Block 3, Raptor 3, dan Pad 2; booster hard splashdown di Teluk; Ship mendarat di Samudra Hindia. **Flight 13 (24 Jul 2026):** pertama kali menerbangkan Starlink V3 (20 satelit, lintasan transatmosfer, hangus ±20 menit setelah deployment); booster hard splashdown; Ship mendarat lunak dan utuh di Samudra Hindia. Jangan menyebut Flight 13 sebagai "deployment operasional" — yang operasional adalah Flight 14.
- **Spesifikasi:** Super Heavy Block 3: panjang 72,3 m, diameter 9 m, 33 Raptor 3, dorongan 80,8 MN, propelan 3.650 ton. Raptor 3: ±250 tf di permukaan laut, ±275 tf untuk RVac; pertama terbang Mei 2026. Ship: enam mesin (3 sea-level + 3 RVac); tinggi tumpukan ±124 m. Menara Starbase ±146 m. Mechazilla: carriage di rel, winch + kabel + katrol, aktuator hidraulik linier, track di atas lengan; tiga grid fin pada Block 3, dua punya hardpoint tangkap; posisi grid fin diturunkan untuk mengurangi panas hot staging.
- **Klaim "reuse cepat":** belum dibuktikan sebagai operasi rutin. Flight 15 membuktikan penangkapan Ship, bukan turnaround cepat. Flight 16 menargetkan penangkapan booster dan ship sekaligus; jika berhasil, itu pemulihan penuh pertama sistem peluncuran orbit, tetapi bukan berarti langsung terbang ulang dalam hitungan menit.
- **Sumber utama:**
  - SpaceX — [Flight 15](https://www.spacex.com/launches/starship-flight-15), [Flight 16](https://www.spacex.com/launches/starship-flight-16), [Flight 14](https://www.spacex.com/launches/starship-flight-14), [Flight 13](https://www.spacex.com/launches/starship-flight-13), [Flight 12](https://www.spacex.com/launches/starship-flight-12), [Flight 5](https://www.spacex.com/launches/starship-flight-5)
  - Wikipedia — [Starship flight 15](https://en.wikipedia.org/wiki/Starship_flight_15), [Starship flight 16](https://en.wikipedia.org/wiki/Starship_flight_16), [Starship flight 14](https://en.wikipedia.org/wiki/Starship_flight_14), [Super Heavy](https://en.wikipedia.org/wiki/SpaceX_Super_Heavy), [SpaceX Starship](https://en.wikipedia.org/wiki/SpaceX_Starship), [SpaceX Raptor](https://en.wikipedia.org/wiki/SpaceX_Raptor), [SpaceX Starbase](https://en.wikipedia.org/wiki/SpaceX_Starbase), [List of Starship launches](https://en.wikipedia.org/wiki/List_of_Starship_launches)
  - NASASpaceFlight — [Major elements of Starship Orbital Launch Pad (2021)](https://www.nasaspaceflight.com/2021/10/starship-orbital-launch-pad/), [Starship Flight 15](https://www.nasaspaceflight.com/2026/11/starship-flight-15-spacex-history/)
  - CNBC — [Analysts are awed by SpaceX's Starship catch](https://www.cnbc.com/2026/11/16/analysts-are-awed-by-spacexs-starship-catch-heres-why-.html)
  - CBS News — [SpaceX pulls off dramatic midair catch of Starship rocket](https://www.cbsnews.com/news/spacex-catch-starship-rocket/)

---

## Naskah polosan (siap tempel)

Bayangkan roket sebesar gedung kembali dari orbit setelah dua puluh dua jam di angkasa. Dia masuk atmosfer dengan kecepatan ribuan kilometer per jam, terbakar panas, lalu... bukan mendarat di laut, bukan di landasan, tapi ditangkap dua lengan baja raksasa di atas menara. Itu terjadi 14 November 2026. Namanya Ship 42: untuk pertama kalinya, tahap atas Starship pulang dari orbit dan ditangkap menara. Tapi cerita Flight 15 nggak sesederhana itu: kapalnya berhasil, boosternya hilang. Di situ kita mulai melihat betapa rumitnya teknologi ini.

Sepanjang 2026, Starship berubah cepat. Mei, Block 3 dan Raptor 3 terbang perdana dari Pad 2. Juli, Starship mulai membawa Starlink V3. September, Flight 14 jadi penerbangan orbital pertama: 26 satelit dilepas, lalu Ship 41 mendarat di Pasifik karena misi diperpendek setelah masalah mesin. Jadi sebelum November, tahap atas Starship selalu berakhir di air. Flight 15 mengubah itu. Kenapa menangkap tahap atas lebih sulit daripada booster? Karena dia datang dari orbit.

Biar jelas, kita bedah kendaraannya. Starship terdiri dari dua tahap. Di bawah ada Super Heavy: tinggi 72,3 meter, diameter 9 meter, 33 mesin Raptor 3, total dorongan sekitar 80 meganewton saat lepas landas. Di atasnya Ship, sekitar 50 meter, dengan enam mesin: tiga Raptor untuk atmosfer dan tiga Raptor Vacuum untuk ruang hampa. Total tingginya sekitar 124 meter. Untuk menangkapnya, SpaceX pakai menara setinggi sekitar 146 meter di Starbase, Texas. Itulah Mechazilla, dan dua lengannya adalah "capit" raksasa yang kita lihat di video.

Tapi Mechazilla bukan cuma menara dengan dua lengan. Di sisi menara ada carriage yang naik-turun di rel. Di dasar, winch dan kabel baja menariknya lewat katrol di puncak. Dua lengan baja itu dibuka dan ditutup aktuator hidraulik linier. Di atas lengan ada track untuk menggeser dan memosisikan roket. Jadi menara ini merangkap tiga pekerjaan: derek raksasa, penyangga saat roket di landasan, dan penangkap saat roket pulang. Semua harus bekerja dengan timing yang tepat.

Jantung teknologinya ada di mesin Raptor 3. Mesin ini pakai metana cair dan oksigen cair yang didinginkan di bawah titik didihnya supaya lebih padat. Siklusnya disebut full-flow staged combustion. Seluruh bahan bakar dan oksigen lewat dua preburner terpisah, berubah jadi gas panas, memutar turbin pompa, lalu dibakar di ruang utama. Nggak ada propelan yang dibuang sia-sia seperti di mesin gas generator. Hasilnya lebih efisien dan bersih untuk dipakai berulang. Tapi konsekuensinya? Tekanan dan panasnya ekstrem, dan turbin oksigen harus tahan lingkungan yang sangat korosif. Raptor 3 dianggap salah satu mesin roket paling sulit di dunia.

Sekarang ikuti booster-nya. Dua menit setelah lepas landas, sebagian besar mesin Super Heavy mati, lalu hot staging: Ship menyalakan mesinnya dan lepas dari booster. Booster membalik, menyalakan lagi mesinnya untuk boostback, membalikkan arah pulang. Setelah itu dia meluncur tanpa mesin, diarahkan sirip kisi atau grid fin. Di Block 3, grid fin-nya tiga, dan dua di antaranya punya titik penahan untuk ditangkap. Posisinya sengaja lebih rendah supaya tidak terlalu panas saat hot staging. Sekitar enam menit setelah lepas landas, mesin inti dinyalakan untuk landing burn, memperlambat roket sampai hampir menggantung, lalu bergeser ke tengah menara. Lengan menutup, mesin dimatikan, dan beban roket pindah ke lengan. Kalau mulus, booster diturunkan ke landasan peluncur.

Booster datang dari ketinggian sekitar 60–70 kilometer; Ship datang dari orbit. Flight 15 lepas landas 13 November 2026, membawa 26 satelit Starlink V3, dan mengelilingi Bumi sekitar 14 kali. Lebih dari 20 jam kemudian, Ship 42 menyalakan satu mesin untuk deorbit, masuk atmosfer, dan lolos pemeriksaan kesehatan di Hawaii dan Chile. Kalau ada yang tidak beres, dia bisa dialihkan ke laut. Kali ini semua sesuai rencana. Tiga mesin Raptor menyalakan landing burn, Ship membalik dan turun perlahan ke lengan Mechazilla. Dalam 18 detik, mesin dikurangi tiga, dua, satu, lalu mati tepat saat lengan menangkapnya. Di luar, ribuan ubin keramik heksagonal melindunginya dari panas reentry; di bawah, empat flap membantunya bermanuver. Semua harus bekerja nyaris sempurna.

Kenapa nggak pakai kaki pendaratan seperti Falcon 9? Jawabannya: berat. Kaki itu massa tambahan yang harus dibawa ke atas, belum lagi mekanismenya. Dengan ditangkap menara, Super Heavy dan Ship nggak perlu membawa kaki. Menara sekaligus jadi tempat mendarat, derek, dan landasan peluncur. Untuk Ship, ini berarti dia nggak harus masuk air laut. Bandingkan dengan Flight 14, saat Ship mendarat di Pasifik; kali ini Ship 42 tetap kering dan bisa diperiksa langsung di pad. Tapi ini belum berarti bisa langsung terbang lagi. Inspeksi tetap diperlukan. SpaceX mengejar reuse cepat, tapi Flight 15 baru membuktikan penangkapannya, bukan seluruh siklus reuse-nya.

Di sinilah kerumitannya terasa. SpaceX bilang ada ribuan kriteria kendaraan dan landasan yang harus terpenuhi sebelum penangkapan. Sistem booster dan menara harus sehat, plus ada perintah manual flight director. Kalau ada yang melanggar batas, sistem otomatis membatalkan dan mengalihkan roket ke zona aman. Flight 15 menunjukkan itu. Booster 22 cuma menyalakan 32 dari 33 mesin rencana untuk boostback, dan pembakaran berakhir lebih cepat karena bahan bakar rendah. Penyebab pastinya masih diselidiki. Sistem panduan otomatis membatalkan penangkapan, mengalihkan booster ke Teluk Meksiko, melakukan landing burn, lalu menghancurkannya dengan flight termination system setelah mesin mati. Booster hilang, tapi menara aman dan Ship 42 pulang. Itu keputusan tepat.

Jadi, apa arti 2026 sejauh ini? Flight 12 membawa Block 3 dan Raptor 3 terbang perdana, walau boosternya gagal mendarat. Flight 13 mulai menerbangkan Starlink V3, walau boosternya juga jatuh. Flight 14 pertama kali mencapai orbit dan melepas 26 Starlink V3. Lalu Flight 15 mencatat dua hal besar: penerbangan terlama Starship, sekitar 22 jam 32 menit, dan penangkapan tahap atas dari orbit pertama. Tapi pemulihan penuh belum tercapai karena Booster 22 hilang. Analis industri menyebut penangkapan Ship ini langkah besar yang mengurangi risiko reusability; tapi reusability penuh tetap harus dibuktikan.

Flight 16, dijadwalkan 21 Desember 2026 pukul 21.00 UTC, akan mencoba menangkap keduanya: Booster 23 dan Ship 43. SpaceX menyiapkan cadangan propelan lebih banyak dan memajukan MECO sekitar satu detik. Kalau berhasil, ini jadi pemulihan penuh pertama sistem peluncuran orbit. Ini bukan cerita satu keajaiban, tapi proses: gagal, baca data, perbaiki, coba lagi. Roket yang bisa pulang dan ditangkap menara mengubah cara kita memandang akses ke angkasa. Tapi di balik dua lengan baja itu, ada ribuan keputusan kecil yang harus benar. Itulah teknologi: bukan sihir, tapi keberanian untuk terus memperbaiki. Sampai jumpa di video berikutnya.
