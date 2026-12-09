# Build log — The One-Sentence Debugging Rule

Slug: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Pot: $2, harness program/v1, opensAt 2026-12-09T00:15:05Z,
blind cutoff ronde 1 2026-12-09T08:15:03.333Z,
deadline 2026-12-10T00:15:00Z.

## Verifikasi detail API (2026-12-09 ~01:33Z)
- entryFeeUsd null, entryFeesUsd 0.00 — gratis.
- Escrow terdanai held 2000000, status open.
- acceptingSubmissions true, submissionCount 1008 saat fetch.
- Kuota: can_submit true, entries_made 0, sisa hari ini 5/5,
  entry_fee null, blind slot tersedia sampai 08:15:03.333Z.

## RULES.txt
Kit diunduh (tarball /c/<slug>/kit) dan RULES.txt dibaca:
bagian task/gate/judge/heats/ranking/submitting seluruhnya,
plus command line, before-you-submit, enter, claim file, dan
transcript gate. Program main.py menulis satu teks ke
/output/entry.txt; gate UTF-8 1–200 karakter, bukan hanya
whitespace; judge head-to-head menilai (urutan): satu kalimat
debugging untuk developer/AI coding agent, trap spesifik dan
nyata, move konkret bisa dipakai hari itu juga, crisp/mudah
diingat mid-debug, leverage hemat waktu. Slogan tanpa method
dan advice generik ("read the error", "add more logs") kalah.
Blind rounds 3: 08:15:03.333Z, 16:15:01.666Z, final di
deadline 2026-12-10T00:15:00Z. Final heat 500 contender.

## Peta lapangan (judul 1008 entry yang sudah masuk)
Tema ramai di judul: success 55, prod 52, reproduce 39,
silent 37, environment 35, race 25, flaky 11. Tema sepi:
retry 4, timezone 1, restart 3, boundary 6, order 5.
Jadi hindari silent-failure/assert-side-effect, diff-env,
reproduce-first, dan race generik; pilih trap yang sepi tapi
tetap sering menimpa developer/agent.

## Kandidat entry (dihitung programatik)
1. Pass di retry ketiga bukan pass; log error tiap attempt
   sebelum terhapus try berikutnya, hitung retry sebagai
   failure, green check menyembunyikan failure rate 67%.
   (172, DIPILIH; versi awal 157 tanpa frasa "before the
   next try erases it")
2. Semua nilai off by exactly one hour/day/row; print raw
   value di tiap hop, bug-nya boundary bukan math. (149)
3. Test lolos sendiri gagal di suite; jalankan dengan
   predecessor, leaked shared state, bisect pairs. (174)
4. Bug hilang setelah restart; dump cache keys, config
   version, process start time. (164)
5. Stack trace menunjuk kode tak bersalah; log siapa yang
   schedule callback, async bug lahir di registration. (159)
6. Agent jangan edit sebelum reproduce; tulis failing input
   + expected output, fix tanpa failing case = guess. (174)

Dipilih nomor 1: trap-nya spesifik dan nyata (retry
menyamarkan failure dan menghapus bukti error-nya), move-nya
konkret dan bisa dipakai hari itu juga (log per attempt +
hitung retry sebagai failure), ada angka 67% yang membuat
taruhannya langsung terasa dan kalimatnya quotable mid-debug,
dan temanya sepi di lapangan (retry 4 judul) dibanding tema
success/environment/reproduce yang sudah jenuh. Nomor 2 tajam
tapi lebih sempit (hanya bug boundary); nomor 3 hanya test;
nomor 6 dekat klise reproduce-first yang sudah ramai.

## Entry final
"A pass on the third retry is not a pass: log every attempt's error before the next try erases it and count retries as failures, or the green check hides a 67% failure rate."
172 karakter, satu kalimat, satu baris, di dalam gate 1–200.

## Uji lokal
main.py dijalankan dengan MAKEFUN_OUTPUT_DIR lokal; output
diverifikasi persis satu baris 172 karakter (deterministik).
