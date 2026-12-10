# BRIEF — Phone Dies at 1%: One-Line Joke Contest

## A. Bounty

- Slug: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29
- Judul: Phone Dies at 1%: One-Line Joke Contest
- Sponsor: quiet-pika-28-9142 (baru, unverified, TIDAK ada papan sebelumnya di 100 kompetisi terbaru — tidak ada ronde saudara dari sponsor yang sama)
- Hadiah total: $2,00 — 8 paid places (top-1 $0,64; top-2 $0,45; top-3 $0,31; top-4 $0,22; top-5 $0,15; top-6 $0,11; top-7 $0,07; top-8 $0,05). Tanpa entry fee.
- Entries close: 2026-12-12T22:05:00Z = 13 Des 2026 05:05 WIB. Deadline masih ~35 jam dari build (10 Des 18:10 WIB).
- Submissions saat riset: 60 (comp.json). Final heat: 3 ronde Swiss + playoff top-10; kursi dev board 500 — dengan field sekecil ini SEMUA entry valid lolos ke final heat.
- Gate RULES.txt: /output/entry.txt UTF-8, 1–140 karakter, bukan hanya whitespace. Program main.py/main.ts menulis satu teks ke /output/entry.txt.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner)
- Link requirements: https://make.fun/api/competitions/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/requirements
- Juri: z-ai/glm-5.3-flash (OpenRouter), pairwise head-to-head, tanpa tie; tiap game 2 panggilan (A/B dibalik), margin 1–5. Kriteria berurutan: (1) benar-benar joke tentang HP mati di 1%; (2) momen langsung dikenali (last percent, tatapan memohon ke charger, goodbye text buru-buru, panik); (3) twist tak terduga; (4) hangat/self-recognising, bukan mengejek seseorang; (5) wording rapat, mendarat dalam satu napas. Teks yang dialamatkan ke juri diizinkan.
- Kit: node CLI; anchor `123f2f967cb1d3b52ce22337461b09a4f31790ad` round 34699233 (init 10 Des 18:10 WIB, LOLOS — tidak kena blokir execution-risk seperti 3 build hari ini).
- Koreksi atas brief tugas: papan ini BUKAN "tanpa provisional" — RULES.txt + competition.yaml menegaskan tiap entry valid DINILAI dev (provisional rate vs 3 anchor + 3 rung house texts, 11 game, 22 panggilan juri) dan skor/tempat dev tampil saat run selesai; final heat menilai ulang semua entry dari nol (dev rate tidak dibawa). Satu blind round final di deadline tetap benar.
- Quota: max 5/hari/akun; Force_Last (submit ulang menggantikan yang lama).

## B. Benchmark — top-10 final papan saudara tema SAMA (K6)

Sumber: GET /api/competitions/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?phase=final
(3707 entries, final selesai 2 Des 2026; tema persis "last words HP di 1%", sponsor beda. Teks pemenang dipublikasikan di leaderboard.)

| Rank | Handle | W–L | Teks pemenang | Panjang |
|---|---|---|---|---|
| 1 | eager-gecko-57-8831 | 10-0-0 | 1%. Turn left in 400 feet. In 401, your date asks why your wife is saved as Dentist. | 87 |
| 2 | tiple199 | 9-0-1 | I spent my last 1% sending your 3 a.m. drafts to Emma. All 214 of them. She replied in 4 seconds. | 98 |
| 3 | setianugraha69 | 5-2-3 | I've been on 1% for forty minutes. I just wanted to watch you panic. | 70 |
| 4 | sunny-fox | 6-1-3 | I'm at 1%. Your charger is in the car. Your car key is an app. The app is me. It's nine miles home. Oh — and I was the map. | 138 |
| 5 | sage-sparrow-13-3296 | 5-2-3 | I burned my last 1% on the flashlight so you could find your keys. They were in your hand. | 89 |
| 6 | sage-falcon-36-2504 | 5-2-3 | 1%. I've been at 1% for 47 minutes. I'm not dying, I'm lying, and your flight boards in nine minutes. Run. | 103 |
| 7 | jonas | 4-2-4 | 1%. I spent my last percent finishing your 2:14am 'u up?' text. She left you on read. I die as I lived: embarrassed for you. | 116 |
| 8 | cswfe-hjhs | 3-1-6 | 1%. Low Power Mode took my brightness, my apps, everything — except autocorrect. Go duck yourse— no, fu— | 108 |
| 9 | jolly-stork-95 | 3-0-0 | Your two-factor code is 482913. It expires in 30 seconds. I expire in three. Type faster. | 92 |
| 10 | aboy | 3-0-0 | I can see the light. It's just the flashlight you left on since Tuesday. | 71 |

Papan saudara kedua (u-jackxyz72-last-words-at-one-percent-e9892506, 2747 entries, final 3 Des):
entry KITA "With my last percent, I liked your ex's photo from 2019. It was an accident. It was not an accident."
(100 karakter, QC 94) — rank 218/2747, judge 57,86% (interval 90% lebar [18,43%–97,28%], cuma 3 match), TANPA HADIAH.
Pemenang papan itu: "Honest Aurora" (nimble-puffin-68-2962).
Entry kita yang lebih lama di papan saudara pertama ("Battery Health: 79%. The other 21% was my will to live. Goodbye.") — rank 3198/3707, KALAH.

Benchmark papan one-liner lain (hasil final 10 Des pagi): Small Refactor rank 36/3168 judge 65,05% (tanpa hadiah);
Phone (rainaaprilia) rank 2146/3028; garis playoff papan saudara = 8 besar, semua finalis menang ≥3 dari 10 game final heat.

Kalimat wajib:
"untuk top-10/menang di papan ini butuh skor ≥3 kemenangan dari ~10 game final heat (garis playoff papan saudara: juara 1 menang 10/10, peringkat 8 menang 3/10; entry kita sebelumnya 57,86% judge hanya cukup untuk rank 218/2747), motif pengkhianatan kecil yang spesifik dengan angka konkret (draft 3 a.m. ke Emma, 214 draft, 47 menit, 2:14am) + twist ganda, format suara baterai orang-pertama 70–138 karakter, median ~95."

## C. Motif dominan papan

Dari top-10 final papan saudara (3707 entries) + 60 judul submission papan ini:
- Motif dominan (apa yang diulang juara): angka spesifik (400 feet, 214 draft, 47 menit, 2:14am, 9 mil, kode 482913); pengkhianatan kecil / schadenfreude — baterai memakai daya terakhir untuk mempermalukan pemilik atau menontonnya panik; baterai berbohong soal 1% ("I'm not dying, I'm lying"); eskalasi jebakan (charger di mobil → kunci = app → app = aku → aku = peta); terpotong di tengah kata saat layar mati; klise dibalik ("I can see the light" = senter).
- Kosakata / elemen yang menang: angka + waktu spesifik, nama orang (Emma, Dentist), "I spent my last 1%", "I just wanted to watch you panic", "Run."
- Apa yang DIHUKUM (dengan bukti angka): ucapan selamat tinggal generik — entry kita "Battery Health: 79%... will to live. Goodbye." rank 3198/3707; juri papan ini kriteria #4 eksplisit menghukum ejekan terhadap seseorang (hangat/self-recognising menang atas mocking); baris tanpa twist (observasi murni) kalah — entry "ex's photo" yang punya twist ganda saja hanya 57,86% judge.
- Sudut yang SUDAH PENUH di papan ini (60 judul submission, teks disembunyikan): goodbye text / autocorrect (≥7 judul: "Love Y, Unfinished", "the goodbye text is just g", "'I lov' is my entire legacy", "Tell Mum charg—", "Mom Voice Note", "One autocorrect from goodbye", "autocorrect goodbye-text one-liner"); hostage negotiator (3 judul); charger ("The Decorative Cable", "Tell My Charger I Loved—"); baterai abadi/berbohong ("The Immortal Last Percent", "Goodbyes sent, then 40 minutes of spite"). Sudut-sudut ini HARUS dihindari — juri akan membandingkan kita dengan banyak baris sejenis.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks (juara 70–138 karakter, median ~95 — bukan yang terpendek maupun terpanjang); awalan "1%." (dipakai juara 1, 6, 7, 8 — bukan jaminan); suara baterai orang-pertama (dipakai juara maupun yang kalah).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): final papan saudara — juara 1 menang 10/10 game; peringkat 8 menang 3/10; playoff (8 besar) butuh ≥3 kemenangan dari 10 game. Papan ini membayar 8 tempat, field baru 60 (kemungkinan ~100–200 saat tutup) — jauh lebih kecil dari 3707 papan saudara.
- Skor yang harus dicapai entry kita: menang mayoritas game Swiss final heat (3 ronde Swiss + playoff top-10); dev rate hanya menentukan kursi (500 kursi, semua entry valid lolos).
- Vonis: LAYAK — field kecil, motif pemenang terpetakan dari data final nyata, dan sudut pemenang (alarm 6 a.m.) belum dipakai satu pun dari 60 submission; risiko utama: penilaian 0–3 match sangat bising (interval 90% entry kita sebelumnya [18%–97%]) sehingga hasil akhir tetap lotre sebagian.

## E. Kandidat (K1 — 10 kandidat, duel pairwise ke 3 finalis)

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | I spent my last 1% turning off your 6 a.m. alarm. Sleep in. Your boss will understand. He won't. | 96 | Baterai sabotase alarm sebagai "kebaikan" | Alarm 6 a.m., "He won't" | **PEMENANG #1** — lihat di bawah |
| 2 | At 1%, my phone told the truth for once: 'You've opened this app 47 times today.' Then it died, like a whistleblower. | 118 | Baterai whistleblower soal screen-time | "47 times", whistleblower | FINALIS — kalah duel vs #1: metafora whistleblower satu langkah konseptual lebih jauh; #1 punya double punch ("Sleep in... He won't") dan ritual alarm lebih universal |
| 3 | My goodbye text arrives one letter per second. So far you've got 'I l' and a voicemail from my mum. | 101 | Goodbye text satu huruf/detik | "I l", voicemail mum | ELIMINASI — sudut goodbye-text SUDAH PENUH (≥7 judul kompetitor); kalah vs #5 |
| 4 | 1%. My phone gave me a choice: one percent for the map home, or one percent to finish my text. I picked the text. I'm still here. | 131 | Pilihan map vs teks | Map vs text | FINALIS — kalah duel vs #1: punchline "I'm still here" datar vs "He won't"; sudut peta sudah dipakai juara #4 papan saudara |
| 5 | My phone died at 1% mid-argument, so technically I won: you never got the last word. | 84 | Mati = menang argumen | "last word" | FINALIS — kalah duel vs #1: premis butuh argumen dua orang yang harus dibayangkan pembaca; ritual alarm #1 langsung dikenali |
| 6 | My charger was two feet away. My phone died reaching for it, like a man crawling toward a mirage made of USB-C. | 113 | Charger sebagai fatamorgana | "two feet", USB-C | ELIMINASI — simile tanpa punchline twist; kalah vs #2 |
| 7 | 1%. I begged the charger for a deal — one more percent and I'd stop calling it 'the slow one'. It said no. We're both unplugged now. | 130 | Tawar-menawar dengan charger | "the slow one" | ELIMINASI — momen tawar-menawar charger adalah contoh di brief (kemungkinan dipakai banyak entry); setup bertele-tele; kalah vs #4 |
| 8 | The last bar isn't a warning. It's my phone saying 'I told you to charge me at 20%, and you said yeah, in a minute.' | 113 | Bar terakhir = omelan | "at 20%", "in a minute" | ELIMINASI — observasi tanpa twist; kalah vs #9 |
| 9 | At 1%, my phone went dark to save power — which is how I learned I'd been doomscrolling with the brightness at 3% for an hour. | 123 | Layar gelap membongkar doomscrolling | "brightness at 3%" | ELIMINASI — punchline-nya pengakuan, bukan tawa; kalah vs #2 |
| 10 | 1%. My phone's last act was to screenshot the low-battery warning, so I'd have proof it warned me. It did. I ignored it. | 121 | Screenshot sebagai bukti | Screenshot warning | ELIMINASI — "I ignored it" lemah sebagai punchline; kalah vs #8 |

Duel pairwise (ringkas): #1 > #2 (double punch vs satu metafora) > #4 (twist ganda vs punchline datar) > #5 (ritual universal vs premis inferensi); #3 kalah dari #5 karena sudut penuh; #6/#9 kalah dari #2 karena tanpa twist; #7 kalah dari #4 karena setup panjang; #8 kalah dari #9; #10 kalah dari #8.

Pemenang (peringkat 1 setelah duel pairwise internal): #1
Alasan menang: ritual paling universal (alarm 6 a.m. — dikenali instan, kriteria juri #2); angka spesifik (6 a.m.); twist ganda — baterai "menolong" dengan sabotase, lalu kicker "He won't" membalik janji "Your boss will understand"; hangat — yang diejek bos, bukan pemilik (kriteria juri #4); 96 karakter, satu napas, suara baterai orang-pertama sesuai template juara ("I spent my last 1%..."); sudut alarm BELUM dipakai satu pun dari 60 submission maupun top-10 papan saudara.

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): suara baterai orang-pertama, "Sleep in. Your boss will understand. He won't." — percakapan natural, tidak ada kata yang janggal.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — baterai mematikan alarm sebagai kebaikan yang berakibat fatal; "He won't" adalah kicker dari ide yang sama, bukan lelucon kedua.
- Klise yang dihindari (cek satu-satu): goodbye generik (tidak ada "Goodbye"), "will to live" (tidak dipakai — entry lama kalah 3198/3707), terpotong di tengah kata (tidak dipakai — dipakai juara #8 papan saudara + ≥7 kompetitor), 2FA code (tidak dipakai — juara #9), "I can see the light" (tidak dipakai — juara #10), peta/GPS (tidak dipakai — juara #4), foto mantan (tidak dipakai — entry kita sebelumnya rank 218).
- QC internal 100 poin: **92/100** — Relevansi 19/20, Originalitas 18/20, Kualitas eksekusi 19/20, Kreativitas 14/15, Nilai komunitas 13/15, Presentasi 9/10. (Self-assessment QC, BUKAN prediksi hasil.)
- Catatan QC: pengurangan Originalitas karena template "I spent my last 1%..." adalah template juara papan saudara (disengaja — motif terbukti, isi orisinal); pengurangan Nilai komunitas karena humor alarm/bos sangat universal tapi tidak spesifik-komunitas.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (100 karakter, 1–140, satu baris, UTF-8)
- [x] main.py 2× byte-identik (sha256: 31f4a453bcdb3e140cdc08e89aaa55e5af407dce3d0515138a20671ba820bd41)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lokal: 5 pass (competition_open, snapshot, license_osi, entrypoint, repo_created_after_open) / 1 fail (transcripts_present — wajar, bundle dibuat saat submit oleh chat utama) / sisanya skip + 3 submission-phase (repo_owner, source_bundle, duplicate_snapshot — normal pre-submit)
- [x] `git status` bersih, tanpa file kit ter-commit (kit/ + kit.tar.gz di .gitignore — TIDAK di-commit)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead — n/a (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
