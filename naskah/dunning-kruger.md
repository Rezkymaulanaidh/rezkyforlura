# Naskah VO — Dunning-Kruger Effect

- **Judul:** Dunning-Kruger Effect: Makin Sedikit Tahu, Makin Yakin?
- **Gaya visual:** Dataviz gelap minimalis (adaptasi `dataviz` dari `referensi/lemo-opuscar/` ke palet RFL)
- **Rasio:** 1920×1080, 60fps
- **Durasi:** mengikuti durasi VO (estimasi naskah ±78 detik)
- **Watermark:** logo RFL kecil di pojok kiri atas, tampil statis sepanjang video
- **Status VO:** belum ada — naskah ini untuk direkam user
- **Audio lain:** BGM + SFX disintesis agen (numpy), belum dibuat

## Cara rekam

1. Baca **hanya teks di blok "VO"** (jangan baca label visual/catatan).
2. Rekam satu file utuh, format WAV atau MP3, simpan ke `assets/audio/vo/dunning-kruger-vo.mp3`
   (atau `.wav`). Usahakan hening ±1 detik di awal dan akhir rekaman.
3. Setelah file masuk repo, durasi diukur dengan `ffprobe`; timing tiap adegan disesuaikan
   otomatis mengikuti VO. Kalau ada kalimat yang ingin diubah, bilang saja sebelum rekam.

## Perkiraan durasi per segmen

Asumsi tempo santai ±2,5 kata/detik (bahasa Indonesia ±150 kata/menit), sudah termasuk jeda pendek.

| Segmen | Perkiraan durasi | Kumulatif |
|---|---|---|
| S1 — Hook | ±6 dtk | 0:00–0:06 |
| S2 — Nama efek | ±7 dtk | 0:06–0:13 |
| S3 — Eksperimen 1999 | ±10 dtk | 0:13–0:23 |
| S4 — Kenapa terjadi | ±12 dtk | 0:23–0:35 |
| S5 — Grafik Mount Stupid | ±12 dtk | 0:35–0:47 |
| S6 — Sisi sebaliknya | ±10 dtk | 0:47–0:57 |
| S7 — Contoh sehari-hari | ±12 dtk | 0:57–1:09 |
| S8 — Penutup | ±9 dtk | 1:09–1:18 |

---

## S1 — Hook (±6 dtk)

**VO:**
> Aku mau tanya: kenapa orang yang paling nggak paham sering jadi yang paling yakin?

**Teks layar:** "Kenapa paling yakin = paling nggak paham?"

**Visual:** latar `#1d1d1d`, grafik kosong dengan sumbu tipis; satu garis kepercayaan diri
melesat naik tajam lalu berhenti, titik ungu berdenyut sebagai penanda.

**SFX/BGM:** pulse rendah masuk pelan; satu tick grafik saat garis melesat.

---

## S2 — Nama efek (±7 dtk)

**VO:**
> Fenomena ini namanya Dunning-Kruger effect. Dari penelitian psikolog David Dunning dan Justin Kruger tahun 1999.

**Teks layar:** "Dunning-Kruger Effect" · "Kruger & Dunning, 1999"

**Visual:** judul muncul dari garis grafik; label kecil seperti anotasi data ditempel ke sumbu.

**SFX/BGM:** bed musik mulai; tick ringan saat teks muncul.

---

## S3 — Eksperimen 1999 (±10 dtk)

**VO:**
> Mereka minta mahasiswa ngerjain tes logika dan tata bahasa, terus nanya: menurutmu skormu berapa? Yang skornya paling rendah, justru paling pede nilainya di atas rata-rata.

**Teks layar:** "Skor aktual vs perkiraan sendiri" · "Yang paling rendah paling overestimate"

**Visual:** scatter plot: sumbu X = skor aktual, sumbu Y = perkiraan; garis diagonal tipis
"kalau jujur"; titik-titik muncul satu per satu, lalu titik-titik di kiri atas menyala ungu
(merasa tinggi padahal skor rendah).

**SFX/BGM:** tick per titik data; satu "plonk" ungu saat cluster kiri atas disorot.

---

## S4 — Kenapa terjadi (±12 dtk)

**VO:**
> Kenapa? Karena buat sadar kita salah, kita butuh kemampuan yang sama buat menilai jawaban kita sendiri. Kalau kemampuan itu belum ada, kita nggak tahu apa yang belum kita tahu.

**Teks layar:** "Kita tidak tahu apa yang tidak kita ketahui"

**Visual:** diagram dua lingkaran: "yang kita tahu" dan "yang belum kita tahu"; area gelap
"tidak tahu" tidak terlihat sampai garis ukur muncul. Anotasi bergaya tangan/garis tipis.

**SFX/BGM:** musik agak ditahan; SFX goresan garis tipis saat anotasi muncul.

---

## S5 — Grafik Mount Stupid (±12 dtk)

**VO:**
> Bayangin grafik kepercayaan diri lawan pengetahuan. Di awal, sedikit tahu bikin kita terbang ke puncak "Mount Stupid". Terus... jatuh ke lembah, pas sadar ternyata banyak yang belum kita ngerti.

**Teks layar:** "Kepercayaan diri" (sumbu Y) · "Pengetahuan" (sumbu X) · "Puncak Mount Stupid" · "Lembah: ternyata aku belum tahu banyak"
**Catatan kaki kecil di layar:** "*Ilustrasi populer, bukan kurva asli dari paper 1999."

**Visual:** sumbu tumbuh; garis kepercayaan diri naik cepat ke puncak (titik ungu menyala),
lalu turun tajam ke lembah; jeda 0,5–1 dtk di puncak sebelum turun. Tanpa angka karangan.

**SFX/BGM:** satu momen hening pendek sebelum garis turun; SFX whoosh/tick saat jatuh ke lembah.

---

## S6 — Sisi sebaliknya (±10 dtk)

**VO:**
> Dan yang lucu, efek ini kebalik di orang yang beneran paham. Makin dalam ilmunya, makin sadar banyak yang dia nggak tahu, jadi makin hati-hati.

**Teks layar:** "Makin paham, makin sadar banyak yang belum tahu"

**Visual:** garis melanjutkan perjalanan dari lembah naik perlahan dan landai ke kanan; label
kecil "makin hati-hati" menempel di garis; bandingkan dengan garis tipis putus-putus
"pede tanpa dasar" yang tetap tinggi di kiri.

**SFX/BGM:** musik naik halus; tick pelan mengikuti garis.

---

## S7 — Contoh sehari-hari (±12 dtk)

**VO:**
> Makanya di kolom komentar, debat online, atau grup chat keluarga, orang paling lantang sering cuma modal baca satu judul. Bukan berarti mereka bodoh. Kita semua pernah ada di puncak itu.

**Teks layar:** "Modal satu judul" · "Kita semua pernah ke sana"

**Visual:** tiga ikon kecil minimalis (komentar, notifikasi debat, chat keluarga) muncul
bergantian dengan garis grafik kecil di belakangnya; lalu semua ikon meredup dan satu titik
ungu muncul di puncak kurva "kita semua".

**SFX/BGM:** SFX notifikasi pendek 2–3×; musik mengalir santai.

---

## S8 — Penutup (±9 dtk)

**VO:**
> Jadi, sebelum merasa paling benar, tanya dulu: apa aku tahu seberapa banyak yang belum aku tahu? Kamu pernah ada di puncak yang mana?

**Teks layar:** "Sebelum merasa paling benar, tanya dulu." · "Kamu pernah di puncak yang mana?"

**Visual:** kamera pull-back menampilkan seluruh kurva Dunning-Kruger; dua titik ungu
berdenyut di puncak dan di lembah; teks penutup muncul; watermark RFL tetap di pojok kiri atas.
CTA tetap belum dipasang (menunggu keputusan user).

**SFX/BGM:** musik turun ke pulse rendah; satu tick penutup; fade/buntukan akhir pendek
(≤ 1 dtk), tanpa hening panjang.

---

## Catatan akurasi

- Studi asli: Justin Kruger & David Dunning (1999), *"Unskilled and Unaware of It: How
  Difficulties in Recognizing One's Own Incompetence Lead to Inflated Self-Assessments"*.
  Partisipan (mahasiswa) mengerjakan tes logika dan tata bahasa; yang berkinerja rendah
  cenderung menilai kemampuannya jauh di atas kenyataan.
- Kurva "Mount Stupid / Valley of Despair" adalah **ilustrasi populer** di internet, bukan
  grafik hasil pengukuran langsung dari paper 1999. Karena itu di layar diberi catatan kaki.
- Jangan menambah angka persentil/skor spesifik yang tidak ada di paper.
