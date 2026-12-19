# Gate 3 Novelty Receipt — `glasser-0802.2868-bc-ckd-decidable`

- **Checked UTC:** `2026-12-12T07:09:14Z` (`< 1h` fresh for publication; Gate 2 passed `06:57:35Z`, `#356`; blind audit PASS `07:08:33Z`, `#379`)
- **Checker:** `gate-a`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving decidability of `BC(C_k^d)` for `d > 1` (Glaßer, Schmitz & Selivanov, `arXiv:0802.2868v1` / *STACS 2008* / `ECCC TR07-094` / *TCS* 646, 2016, `DOI:10.1016/j.tcs.2016.07.017`, §2.2 L618–619).

## Fresh `<1h` Delta Checks

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. `06:52–06:55Z` `watch-a`/`b`/`c`):**
   - Terms: `0802.2868`, `j.tcs.2016.07.017`, `C_k^d`, `pap_kd`.
   - Result: **`0` lines across `0/768` files** (`2.86s`).
2. **Live `isitsolved.com` Query (`07:09:14Z`):**
   - `j.tcs.2016.07.017`, `pap_kd` -> `{}`; `0802.2868` -> only own-repo `IIS-C-2405` (distinct Remark 5.6 / 4.3 problem).
3. **Live GitHub Repo & Code Search (`07:09:14Z` & `07:08:50Z` — cooldown cleared!):**
   - `gh search repos 0802.2868 --limit 5` -> `[]`.
   - `gh search code '"0802.2868"' --limit 5` -> only own-repo `glasser-tr07-094-sigma1-tau-modulus` (Remark 5.6 / 4.3) and `HeinrichHartmann/arxiv_meta`.
4. **Prior Gate 2 Coverage (`notes/novelty-gate2.md`, `06:57:35Z`, `12` min prior):**
   - OpenCitations `3/3` (`TCS 646`) + `10/10` (`ita:2007063`), S2 `11/11`, `5` full `.tex` eprints grepped (incl. Dartois–Paperman `1401.6576`), `11` web queries.

## Uncovered Gaps

- OpenAlex daily free IP quota exhausted (`$0 remaining`); paywalled full texts of *TCS* 646 (2016), Konovalov–Selivanov (2014), Pin (2017), and Selivanov (2023/2025 chapters) screened via abstracts/snippets/metadata; X/Twitter not browsed.
