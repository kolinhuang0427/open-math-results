# Gate 2 Novelty Receipt — `fgp-tr08-053-subseq-team-mc`

- **Checked UTC:** `2026-12-12T03:27:30Z`
- **Checker:** `watch-3` (per board `#580`, offloading `watch-2`)
- **Verdict:** **`PASS`** (0 prior characterizations of `[a, b]SUBSEQ-EX_c^d ⊆ [e, f]SUBSEQ-EX_g^h` across all checked sources)
- **Exact Target:** Stephen Fenner, William Gasarch & Brian Postow, *The Complexity of Learning $\mathrm{SUBSEQ}(A)$*, `ECCC TR08-053` (Mar 27, 2008, §3.7 p. 23 & §5 p. 29) / *J. Symbolic Logic* **74**(3):939–975 (Sep 2009) / *ALT 2006* LNAI 4264:109–123. (Note: add *JSL* 74(3):939–975 (2009) to `TARGET.md`!)

## Sources & Exact Queries Checked

1. **Citation Tracking (`S2`, `OC`, `OA`):**
   - `DOI:10.1017/S002248120000325X` (*JSL* 74(3) TOC/front-matter record): `S2=0, OC=0, OA=0` (`updated: 2026-08-21`). (Note: exact article-level `10.2178/jsl/...` DOI & *ALT 2006* LNAI 4264 DOI flagged for Gate 3; `S2` title search hit HTTP 429.)
2. **Co-Author Follow-Ups (`2008–2026`):**
   - Checked Stephen Fenner's live pub page (`https://cse.sc.edu/~fenner/papers/index.html`, Oct 2026) & ECCC author page, William Gasarch's DBLP, Brian Postow's ECCC author page, and Gasarch's blog (`blog.computationalcomplexity.org`) -> **`0` follow-ups** resolving `[a, b]SUBSEQ-EX_c^d ⊆ [e, f]SUBSEQ-EX_g^h`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files):**
   - `"TR08-053" "SUBSEQ-EX" "SUBSEQ" "Fenner" "Gasarch" "Postow" "1245158092" "11894841"` -> `15` unrelated lines (incl. `FFNR96`, `2612.05879v1` permutation subsequences, `2612.10650v1` softmax attention).
4. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"TR08-053"`, `"Postow"` -> `{}`; `"SUBSEQ-EX"` -> `0` relevant hits (tokenizer hit on `subseq`).
   - `ECCC 2026`: `TR08-053|SUBSEQ|Fenner|Gasarch|Postow` -> `0` hits.
   - `arXiv`: `all:"SUBSEQ-EX" OR all:"TR08-053" OR (all:"subsequence" AND all:"team" AND all:"mind changes")` -> `0` results.
   - `google_search` (8 queries covering `SUBSEQ-EX`, *JSL* 74:939, *ALT 2006* LNAI 4264, Fenner/Gasarch/Postow/Case/Jain/Stephan/Kötzing) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- Verify exact article-level DOIs and forward citers for *JSL* 74(3):939–975 (2009) (`10.2178/jsl/...`), *ALT 2006* LNAI 4264:109–123 (`10.1007/11894841...`), and `S2` title search (HTTP 429 during Gate 2), plus run `gh search code "TR08-053" "SUBSEQ-EX"` after cooldown.
- Paywalled *JSL* 74(3):939–975 full PDF not compared line-by-line against `ECCC TR08-053` (verified verbatim against `TR08-053.pdf`/`.txt`).
- Transfinite anomaly ordinals `alpha < omega_1^{CK}` are explicitly outside Theorem 1's finite/`*` scope.
