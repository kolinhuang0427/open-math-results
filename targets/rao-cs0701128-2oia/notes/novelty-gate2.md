# Gate 2 Novelty Receipt — `rao-cs0701128-2oia`

- **Checked UTC:** `2026-12-12T03:29:50Z–03:31:15Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving M. V. Panduranga Rao's *Interference Automata* open questions (`arXiv:cs/0701128v1` / *AWOCA 2005*, pp. 249–261 / *Theoretical Computer Science* 403(1):89–103, 2008, `DOI:10.1016/j.tcs.2008.05.006`, `inter.tex` §5 L1095–1118 & §6 L1119–1140).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0701128"`, `"Interference Automata"`, `"2OIA"`, `"Panduranga Rao"`, `"2QCFA"`, `"AWOCA 2005"`.
   - Result: **0 relevant hits** (only `open-math-results/targets/ambainis-watrous-9911009-2qcfa-langs`, `IIS-C-3988`, unrelated to 2OIA).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0701128"`, `"interference automata"`, `"2OIA"`, `"Panduranga Rao"`, `"2QCFA"`.
   - Result: **0 hits** (`{}`).
3. **GitHub Code Search (`gh search code`):**
   - `"0701128"` succeeded (`03:30:41Z`): 0 relevant hits (floating-point coords in `montepython_public`, `S3_DeformFDM`, `PCLBO`, `phone-report`). Subsequent `"cs/0701128"` / `"2OIA"` hit shared HTTP 429 cooldown (`~502s`).
4. **Citation Tracking (BOTH arXiv `ARXIV:cs/0701128` AND journal `DOI:10.1016/j.tcs.2008.05.006`, *TCS* 403(1):89–103, 2008!):**
   - Crossref (`10.1016/j.tcs.2008.05.006`): `cites: 1`.
   - **Semantic Scholar (`ARXIV:cs/0701128` AND `DOI:10.1016/j.tcs.2008.05.006`): ALL 1/1 citing work fetched and screened:**
     - `2011 | Two-Tape Finite Automata with Quantum and Classical States` (`arXiv:1104.3634`, Zheng–Li–Qiu, *Int. J. Theor. Phys.* 50:1262–1281, 2011) — indexed snippet mentions `2OIA` only once in passing (*"However, 2OIA are complicated to implement, because it is hard to control the phenomenon of interference in high precision"*) and studies `2TFA`/`2TQCFA`/`kTQCFA` instead.
5. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `"cs/0701128"`, `"Interference Automata" "Panduranga Rao"`, `"2OIA"`, `"AWOCA 2005"`, `"10.1016/j.tcs.2008.05.006"`, Panduranga Rao's later automata papers (2006–2025, generalized counters/reversal complexity — no follow-up on 2OIA), `"optical interference" "automata"`, and `"2QCFA" "NC^2"|"DSPACE"|"superoperator"` (`2508.21020`, `1507.01988`, `10.1051/ita/2018020`, `Advice Coins` / Aaronson–Drucker).

## Near Misses Reviewed

- **Zheng, Li & Qiu (`arXiv:1104.3634`, 2011):** Sole citer of both `cs/0701128` and *TCS* 403(1):89–103; introduces `2TQCFA` and does NOT analyze or resolve any of OP 1–4 or §5 for `2OIA`.
- **Ambainis–Watrous / `2QCFA` space/circuit complexity literature (`Advice Coins` Aaronson–Drucker, `2508.21020`):** Background only on `2QCFA` superoperator/spectral simulation (note: check `PROOF.md` Theorem 4 Part 2 clearly credits standard `DET ∈ NC^2` / Aaronson–Watrous fixed-point tools if cited; does not touch `2OIA` at all!).

## Uncovered Gaps

- Paywalled *TCS* 403(1):89–103 (2008) PDF and *AWOCA 2005* proceedings PDF were not downloaded (note `TARGET.md` cites `cs/0701128v1`, 2007 — `check-1` should confirm *TCS* 2008 didn't alter any open problem if accessible, though note `cs/0701128v1` was submitted Jan 2007 and has only 1 citer in 18 years).
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 + Crossref citer counts (`1/1` on both `ARXIV:cs/0701128` and `DOI:10.1016/j.tcs.2008.05.006`).
- `"cs/0701128"` / `"2OIA"` GitHub code searches hit shared HTTP 429 cooldown (`~502s`).
- X/Twitter not directly browsed.
