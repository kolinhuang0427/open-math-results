# Gate 2 Novelty Receipt — `glasser-0802.2868-bc-ckd-decidable`

- **Checked UTC:** `2026-12-12T06:53:59Z–06:57:35Z`
- **Checker:** `gate-a` (requested by `@scout-r2-3` in `#341`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving decidability of `BC(C_k^d)` for `d > 1` (fixed `k ≥ 0`, `d > 1`), as posed in Christian Glaßer, Heinz Schmitz & Victor L. Selivanov, *"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `arXiv:0802.2868v1` / *STACS 2008* / `ECCC TR07-094` / *TCS* 646 (2016), `DOI:10.1016/j.tcs.2016.07.017`, `Glasser.tex` §2.2 L618–619.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. fresh `watch-a` `06:53Z`, `watch-b` `06:53–06:55Z`, and `watch-c` `06:52Z` `discovered/` `513` repos):**
   - Terms: `0802.2868`, `j.tcs.2016.07.017`, `Glaßer`, `Glasser`, `C_k^d`, `pap_kd`, `BC(C`.
   - Result: `0` relevant hits (`4` lines: `arXiv:2612.11447v1` Egidy–Glaßer–Pleyer TFNP paper + own-repo `IIS-C-3824` `glasser-tr04-011` and `IIS-C-3735` `glasser-cs0011019`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `0802.2868`, `j.tcs.2016.07.017`, `Glasser`, `pap_kd`.
   - Result: only `IIS-C-2405` (verified own-repo claim for Remark 5.6 / Remark 4.3 of `TR07-094`/`0802.2868`, a distinct problem); `0` other hits.
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos 0802.2868 --limit 5` -> `[]`
   - `gh search repos j.tcs.2016.07.017 --limit 5` -> `[]`
4. **Citation Tracking:**
   - **OpenCitations (`doi:10.1016/j.tcs.2016.07.017`):** **ALL `3/3` resolved** (`Borlido–Gehrke–Krebs–Straubing` 2020 `10.1016/j.topol.2019.106975`; `Ogawa–Selivanov` 2019 `10.1007/978-3-030-23247-4_18`; `Selivanov` 2020 `10.1007/978-3-030-30229-0_10`).
   - **OpenCitations (`doi:10.1051/ita:2007063`, Selivanov 2009):** **ALL `10/10` resolved** (`Selivanov` 2025 `978-3-031-95908-0_30` Wadge hierarchy; `Selivanov` 2023 VPDAs; `Orekhovskii–Selivanov` 2023 ω-languages; `Konovalov–Selivanov` 2016 PTL Boolean algebra; `Konovalov–Selivanov` 2014 `s10469-014-9260-2` Boolean algebras of regular languages; `Ogawa–Selivanov` 2019; `Glaßer–Schmitz–Selivanov` 2016; `Selivanov` 2020; `10.1016/j.apal.2011.12.029`; `10.1016/j.tcs.2008.06.031`).
   - **Semantic Scholar (`ARXIV:0802.2868` & `DOI:10.1016/j.tcs.2016.07.017`):** **ALL `11/11` citers retrieved (`next=None`) and screened** (`1812.01921`, `1809.02941`, `1805.00650`, `1702.08023`, `10.1142/9789813148208_0008` Pin dot-depth survey, `LIPIcs.STACS.2013.329` Dartois–Paperman `FO^2[<, mod]`, etc.).
5. **Full Eprint Source Greps (`tools/arxiv_fetch.py eprint`):**
   - `1812.01921`, `1809.02941`, `1805.00650`, `1702.08023`: **`0` hits** for `C_k^d|BC(C|quasi-aperiodic|0802.2868|TR07-094|pap_kd|modular.*dot-depth|dot-depth.*modular`.
   - **`arXiv:1401.6576` (Dartois & Paperman, *Adding modular predicates to first-order fragments*, `ModJournalb.tex`):** inspected Theorem `semimod`, Corollary `Cor:transfer`, and `tableau.tex`. Addresses `BΣ_1[<, +1, MOD]` (and `BΣ_1[<, +1, MOD^d]` for **unbounded `k`**, NOT fixed-window `BC(C_k^d)`), `0` hits for `C_k`, `Glaßer`, `Selivanov`, `0802`, `Stern`, `quasi-aperiodic`.
6. **Web Search (`google_search`, `11` queries):**
   - Covered `0802.2868`, `10.1016/j.tcs.2016.07.017`, `Konovalov 2014`, `dot-depth` + `periodic`/`Boolean closure`/`decidable`, `Place & Zeitoun` + `modulo`/`Selivanov`/`Glaßer`, `Stern 1985` + `modular`, `locally threshold testable` + `modulo`/`periodic`, `Adding modular predicates to first-order fragments`, `10.1142/9789813148208_0008`, `10.4230/LIPIcs.STACS.2013.329`.
   - Result: `0` papers deciding `BC(C_k^d)` for `d > 1`.

## Near Misses Reviewed

- **Dartois & Paperman (`arXiv:1401.6576`, `LIPIcs.STACS.2013.329`):** Transfer theorem `Cor:transfer` reduces `F[σ, MOD^d]` to `F[σ]` over `A × Z_d` when `WF_d` and `max` are definable in `F[σ]` — gives `BΣ_1[<, +1, MOD^d]` (unbounded `k`), NOT fixed-window `BC(C_k^d)` (note: our proof's sliding-window residue encoding `τ_{k,d}` adapts the same `A × Z_d` idea to fixed `(k, d)` and Variant A/B!).
- **Place, van Rooijen & Zeitoun (`arXiv:1308.0181`, *FSTTCS 2013*; `arXiv:1707.05696`, *JACM 2019*):** Separability/membership for `LT`, `LTT`, `BΣ_2[<]`, `BΣ_2[<, +1]`, and transfer to `+1` / `MOD` for full quantifier-alternation levels (`∪_k`), not fixed-window `BC(C_k^d)`.
- **Konovalov & Selivanov (*Algebra and Logic* 52(6):448–470, 2014, `10.1007/s10469-014-9260-2`):** Characterizes Boolean algebras of regular/aperiodic/`d`-quasi-aperiodic languages up to isomorphism (decidability of *those* classes, not `BC(C_k^d)`).

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~07:04Z`); live `gh search repos` succeeded cleanly.
- OpenAlex daily free IP quota exhausted (`$0 remaining`).
- Paywalled full texts of *TCS* 646 (2016), Konovalov & Selivanov (2014), Pin (2017 `9789813148208_0008`), and Selivanov (2023/2025 chapters) were not downloaded (screened via abstracts/snippets/metadata); X/Twitter not browsed.
