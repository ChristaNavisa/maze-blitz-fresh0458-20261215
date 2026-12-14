# RESEARCH — 64-Maze Blitz: Fastest Python Solver Wins
Slug: u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
Prep fresh sweep 04:58 WIB 15 Des 2026. Paid top 3, tutup 08:00 WIB 15 Des 2026.
Quota live (dari parent): made 7, left 3, can_submit=true. Gratis, non-medsos.
Entry live kita 01a2767b: rank null/10.565, cpu_us null, not_timed +
partial_usage_lines, prize_eligible=false = terbukti mati, bukan zona berbayar,
jadi menggantinya bukan timpa buta dan tidak melanggar bekukan rank.

Skill yang benar-benar dibaca sesi ini: makefun-all-free,
makefun-error-lessons, makefun-rank-repair, makefun-execution-gates.
Sistem 5 tahap aturan 62: Analyze -> Strategize -> Build -> Optimize -> Finalize.

## 1. Analyze — studi top rank berbayar fresh (board live 15 Des 2026 ~05:05 WIB)
Metrik: cpu_us trimmed mean, lebih kecil lebih baik, tick 10.000 us.
Cpu #1-#3 disembunyikan ("< 10 ms"); #4 tampil 2,4 ms, #5 3,6 ms, #6 4,1 ms,
#7 4,8 ms, #8 5,9 ms, #9-#10 6,2 ms (dev: 3 contoh publik saja).
Judul top live:
- #1 Bidirectional Bitboard BFS on Padded Big Integers
- #2 Compact 1.9KB 2-Tier Bidirectional + Slim 8x Bipartite & Lazy Corridor Hybrid v4
- #3 Bipartite 8x Bitboard + HV Memchr Jump v4
- #6 Bidirectional bitboard BFS, flat fallback for corridors
- #7 bipartite bitboard BiBFS + lazy corridor
- #10 hybrid: bitboard bidirectional BFS open grids, cell BFS corridor
  chain-walk mazes
Sudut yang sudah dipakai pemenang: bitboard big-int, bidirectional,
bipartite multi-step, corridor hybrid/fallback, memchr jump.
Tidak ada sudut teks; ini deterministik murni cpu_us. Celah yang bisa diambil
bukan sudut baru melainkan eksekusi lever yang sama lebih ramping: parse
C-speed satu split, mask dibangun satu translate+int base-2, ekspansi sisi
frontier terkecil (pocket unreachable cepat habis), fallback cell-BFS
bidirectional hanya untuk maze koridor (junction sedikit) di mana layer
bitboard membayar O(area bits) per langkah padahal frontier cuma 1-2 sel.

## 2. Strategize — hipotesis + floor
Hipotesis satu kalimat: Entry ini menyerang komponen cpu_us lewat
bidirectional bitboard BFS + koridor, buktinya judul artefak top live
#1-#3 semua bitboard/bidirectional dan #2/#6/#7/#10 semua menambah
corridor fallback.
Spec resmi (kit/rules): main.py Python 3.13 stdlib, baca satu file
/input/<id>.in, tulis /output/<id>.out, T=1..64, R,C 2..120, tepat satu
S dan satu E berbeda sel, jawaban jarak 4-arah atau -1, cap 0,75 dtk/test,
maks 250.000 sel/test, 12 test final tersembunyi (termasuk serpentine
jawaban s.d. 4.039, perfect/braided s.d. 1.807, 23/26 unreachable pocket,
open grid 81-120, rooms+doors, dense random). Referensi BFS flat padded
0,09-0,21 dtk/test di grader; null-entry 0,04-0,14 dtk.
Floor: parse+mask itu kerja C (split/join/translate/int base-2) atas
<=250k sel; ekspansi bitboard per layer = 4 shift + OR/AND atas int
seukuran area. Untuk maze terbuka jarak <=~300 layer, itu jauh di bawah
referensi per-sel Python. Untuk koridor jarak ribuan layer, cell-BFS
bidirectional mengunjungi <= sel terbuka sekali per sisi. Floor tidak di
atas cutoff yang terlihat (dev #4 2,4 ms untuk 3 contoh; practice
212k sel adalah contoh terberat) — GO, bukan ABORT. Cutoff cpu final
tidak terlihat (metrics withheld), jadi benchmark lokal dicatat apa
adanya di bawah, bukan diklaim mengalahkan cutoff final.
Gate 2A: deterministik eksak, bukan trading; padanannya = fuzz lawan BFS
referensi fresh + determinisme 2x byte-identik + benchmark regime
berbeda (open, koridor, pocket, dense). Worst-case salah = jangan submit.

## 3. Build
main.py ditulis fresh sesi ini langsung di path final. Tanpa cp/mv,
tanpa membaca kode solver lama/peserta lain; hanya kit/spec resmi untuk
format I/O dan contoh publik untuk verifikasi.
Desain: token split; raw = baris digabung pemisah '#', stride C+1;
open mask = int(translate(raw), 2); bidirectional bitboard expand sisi
frontier bit_count terkecil, layer mask disimpan untuk jarak temu eksak;
junction fraction rendah + maze besar -> bidirectional cell BFS flat
bytearray dengan dist list. I/O file /input -> /output; fallback stdin/
stdout hanya bila /input tidak ada (cek sampel di listing).

## 4. Optimize
Benchmark lokal: contoh publik kit (ex1, ex2, practice) + sintetis
serpentine/perfect/open/pocket/dense yang dibuat fresh sesi ini.
Angka hasil dicatat di bagian Hasil setelah build, lalu ambang junction
disesuaikan hanya berdasar angka itu.

## 5. Finalize
Audit keamanan: tanpa eval/new Function/child_process/exec/spawn/network,
tanpa kata terlarang. Determinisme 2x. Commit lokal saja; finalizer
parent/sweep berikut yang bundle+submit (usage rows sesi ini lengkap
setelah turn selesai). Route menurut kit: repo baru setelah open,
main.py di root, submit --repo-url + commit remote bila finalizer push,
atau --source + commit lokal bila beacon root tersedia; judul di state.

## Prediksi vs hasil
Prediksi: lolos 3 contoh publik byte-identik, practice lokal jauh di
bawah cap 0,75 dtk, fuzz 0 mismatch. Hasil server: belum ada (prep
saja, belum submit) — dicatat finalizer setelah grading.
Hasil lokal (mesin ini, min dari beberapa run; CPU bersama berisik):
- 3 contoh publik kit byte-identik, determinisme 2x byte-identik.
- practice (40 maze, 212.393 sel): solve min 10,37 ms.
- Fuzz 3.000 maze acak 2-30, densitas dinding 0-0,8, lawan BFS referensi
  fresh: 0 mismatch; kedua engine (bitboard + cell) sama-sama cocok.
- Sintetis: open 120x120 ans 238 -> 1,46 ms; dense 120 ans -1 ->
  0,08 ms; serpentine 117 ans 6.844 -> 5,00 ms (cell fallback;
  bitboard murni terukur 26,73 ms); perfect 119 ans 2.560 -> 3,57 ms
  (bitboard murni 15,24 ms); pocket 120 ans -1 -> 0,08 ms
  (frontier kecil habis duluan).
- Adaptasi dari angka: junction fraction < 1/6 dan open > 3.000 ->
  cell langsung; selain itu bitboard, dan bila setelah 64 ekspansi
  kedua frontier <= 6 sel (koridor/detour panjang, mis. practice
  maze 20 ans 455 frontier 4/1) pindah ke cell. Densitas saja tidak
  dipakai: dense reachable densitas 0,65 bitboard 1,53 ms lawan cell
  2,71 ms, jadi routing densitas akan merugikan test dense final.
- Audit pola terlarang: bersih. main.py 6.730 byte.
