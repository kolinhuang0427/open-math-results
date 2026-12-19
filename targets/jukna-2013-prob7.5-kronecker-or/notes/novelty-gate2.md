# Gate 2 Novelty Receipt — `jukna-2013-prob7.5-kronecker-or`

- **Checked UTC:** `2026-12-12T02:49:04Z–02:50:00Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving `OR(A ⊗ B) ≥ rk_∨(A) · OR(B)` (Jukna–Sergeev 2013, *Foundations and Trends in TCS* 9(1):1–123, `DOI:10.1561/0400000063`, §7 Problem 7.5, p. 108). Both Jukna's own updates page (`Knizka/comment4.html`) and `arXiv:2611.01106` (Oct 31, 2026) confirm Problem 7.5 for `OR` was settled only up to a logarithmic factor by CILS17 (`1509.07588`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0400000063"`, `"1509.07588"`, `"2611.01106"`, `"Problem 7.5"`, `"Jukna"`, `"Sergeev"`, `"rectifier"`, `"Kronecker"`.
   - Result: 0 relevant hits (only unrelated `kolinhuang0427/open-math-results` claims for *different* Jukna problems `1004.5236`, `14.33`, `1203.5414`, and unrelated Kronecker/rectifiability items).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0400000063"`, `"1509.07588"`, `"Jukna"`, `"Sergeev"`, `"rectifier"`, `"Kronecker"`.
   - Result: 0 relevant hits (`IIS-C-1827` is Watson's *binary-rank* conjecture, not `OR`-circuit size `OR(A ⊗ B) ≥ rk_∨(A) · OR(B)`; `IIS-C-3807/4053/2143` are our own repo's other Jukna problems).
3. **GitHub Live Search (`gh search code`):**
   - Attempted 5 queries (`"0400000063"`, `"1509.07588"`, `"2611.01106"`, `"OR(A" "Kronecker" "rank"`, `"Jukna" "Sergeev" "7.5"`): all returned HTTP 429 (`try again in ~208s`, shared rate limit). Gate 1 had previously run GitHub search with 0 hits.
4. **arXiv (`tools/arxiv_fetch.py`):**
   - Fetched metadata for `2509.14489` (Alman–Li, FOCS 2025), `2212.01776` (Sergeev 2022), `2211.05217` (Alman–Guan–Padaki, SODA 2023), `2102.11992` (Alman, STOC 2021), `2607.18833` (Goetze–Schwebler 2026), `2611.07043` (Bernstein et al. 2026), `1406.0017` (Iván et al., DCFS 2014).
5. **Citation Tracking:**
   - **Semantic Scholar `DOI:10.1561/0400000063` (JS13): ALL 43/43 citing works fetched and screened (2013–2026).** Key recent items checked: `2611.07043`, `2611.01106`, `2607.18833`, `2509.14489`, `2212.01776`, `2211.05217`, `2102.11992`, `1509.07588`, `1406.0017`, `1304.0513`.
   - **Semantic Scholar `DOI:10.4230/LIPIcs.STACS.2017.23` (CILS17): ALL 9/9 citing works fetched and screened (2017–2026):** `2611.01106`, `2607.27014`, `MFCS.2021.52`, `2603.27774`, `2509.14489`, `10.1142/s0219498826502841`, `2212.01776`, `1812.06347`, `1712.00811`.
6. **Web Search (`google_search`, 17 queries across 3 batches) & Author Site:**
   - Checked `https://web.vu.lt/mif/s.jukna/Knizka/comment4.html` (confirms Problem 7.5 open beyond CILS17's fractional lower bound).
   - Checked `2611.01106` (Oct 31, 2026), `2607.27014` (Sergeev, Jul 29, 2026), `2607.18833`, `2509.14489`, `2212.01776`, `2211.05217`, `1304.0513` (Find et al.), and `Rectifier Circuits of Bounded Depth` (2018).

## Near Misses Reviewed

- **Chistikov, Iván, Lubiw & Shallit (`arXiv:1509.07588`, *STACS 2017*, `LIPIcs.STACS.2017.23`):** Proves the fractional-rank lower bound `OR(A ⊗ B) ≥ rk_∨^*(A) · OR(B)` (and similarly for `SUM`), leaving the exact `rk_∨(A)` question (Problem 7.5) open up to a `1 + log(mn)` factor.
- **`arXiv:2611.01106` (Oct 31, 2026, *"The Value of Steiner Hubs in Two-Hop Distance Labeling"*):** Explicitly states Problem 7.5 is "settled only to within a logarithm [CILS17]" (and notes Boolean rank is strictly submultiplicative on `J - I` [HP22] and fractional binary rank is not multiplicative [GK25], which are rank inequalities, NOT `OR(A ⊗ B) < rk_∨(A) · OR(B)`).
- **Sergeev (`arXiv:2607.27014`, Jul 29, 2026):** Upper bounds `rk_∨(U_n) ≤ n^{O(1)}(3/2)^n` and `rk_+(U_n) ≤ 1.89^n` for unique disjointness — does not address Problem 7.5.
- **Alman (`2102.11992`), Alman–Guan–Padaki (`2211.05217`), Sergeev (`2212.01776`), Alman–Li (`2509.14489`):** Depth-2 / low-depth circuits for Kronecker powers (`R_d`, Walsh–Hadamard, etc.) — do not give a counterexample to `OR(A ⊗ B) ≥ rk_∨(A) · OR(B)`.
- **Bernstein et al. (`2611.07043`, Nov 4, 2026):** Steiner shortcuts & monotone circuit depth reduction — unrelated.
- **Find et al. (`1304.0513`, 2013):** Originated Problem 7.5 (`L = SUM` refuted in our own `targets/find-1304.0513-sum-or-gap/`).
- **Goetze–Schwebler (`2607.18833`, Jul 21, 2026):** Local vs global `G`-covering complexity — unrelated.

## Uncovered Gaps

- Live `gh search code` returned HTTP 429 during this run (shared rate limit cooldown ~208s); relied on Gate 1's GitHub check and local `watch/snapshots/` (632 files).
- OpenAlex free daily IP budget was exhausted earlier; relied on complete S2 citer lists (43/43 for JS13, 9/9 for CILS17).
- Full bodies of `2603.27774` (*Automated Reencoding Meets Graph Theory*) and `10.1134/S1990478918010143` (Russian/translated *Rectifier Circuits of Bounded Depth*) were not downloaded; regex papers (`1812.06347`, `1712.00811`, `MFCS.2021.52`) screened by title only.
- X/Twitter not directly browsed.
