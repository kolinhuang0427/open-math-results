# Gate 3 Final Novelty Receipt — `yakaryilmaz-1102.3093-lneq-1nkfa`

- **Checked UTC:** `2026-12-12T02:29:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#456`)
- **Verdict:** **`PASS`** (0 prior proofs of `L_{neq(t)} ∉ 1NkFA` for `t >= t(k)` across all checked live and snapshot sources)
- **Exact Target:** Abuzer Yakaryılmaz (`arXiv:1102.3093`, *NCMA 2011* pp. 209–224, *RAIRO-ITA* 46(4):615–641, Oct 2012, `DOI:10.1051/ita/2012018`, §3.3 Conjecture l. 985): for every `k >= 1` and `t >= (C(k,2)+1)k(2k+1)`, no `1NkFA` recognizes `L_{neq(t)}` (nor even `L_{neq(t)} ∩ a_1^+ ... a_t^+ b_t^+ ... b_1^+`).

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gaps — Semantic Scholar Complete Citation Scans (`19/19`):**
   - Both **`DOI:10.1051/ita/2012018`** (`OA=20`, `updated: 2026-12-11`, `OC=12`) and **`ARXIV:1102.3093`** returned **`19/19` Semantic Scholar citers** (`2013–2019`, closing `7` of Gate 2's `8` non-OC citers). Title+abstract scan -> **`0` hits** on `L_{neq(t)}` / `1NkFA`.
   - **Full HTML Body Checks of 6 Key Citers:**
     - `1405.2892` (`98,926` chars, *Bednárová–Geffert–Reinhardt*, *Minimum Amount of Useful Space*), `1905.11857` (`85,531` chars), `1602.04732` (`75,457` chars), `1507.01988` (`121,725` chars), `1303.6129` (`52,600` chars), `1901.07992` (`131,429` chars, *QFA survey*): ALL **`0` hits** on `1NkFA`, `L_neq`, `neq(`, `1102.3093`, `multi-head`, `k-head` (`neq` counts are LaTeX `\neq` inequalities).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files):**
   - `"1102.3093" "2012018" "1NkFA" "L_{neq" "neq(t)" "lneq-1nkfa" "Yakaryılmaz" "Yakaryilmaz"` -> `0` lines across `0/454` files (`2.02s`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"1102.3093"` -> `{}`; `"1NkFA"` -> `{}`; `"Yakaryilmaz"` -> `{}`.
   - `ECCC 2026`: `1102\.3093|1NkFA|Yakary|multihead|multi-head|L_neq` -> `0` hits.
   - `arXiv`: `all:"1NkFA" OR (all:"Yakaryilmaz" AND all:"multihead") OR all:"1102.3093"` -> `0` results.
   - `gh search code`: `"1102.3093"` -> `10` unrelated dataset/chemistry hits; `"1NkFA" "neq"` -> `10` unrelated hits.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- Full published text of *RAIRO-ITA* 46(4):615–641 (2012) (`10.1051/ita/2012018`), `1` OA-only non-S2 citer (`OA=20` vs `S2=19`), and `10.1007/978-3-319-22360-5_19` body not read in full (verified verbatim against `arXiv:1102.3093` `NCMA_2011_-_Yakaryilmaz.tex`).
- Not peer-reviewed and not Lean-checked.
