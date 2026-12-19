# Gate 2 Novelty Receipt — `watch-3` (`targets/majdoddin-2610.17420-3sum-bounded-exp`)

- **Verdict:** **`PASS`** (zero prior solutions to Problem `g:prob:exponent` of `arXiv:2610.17420v1` — truly subquadratic 3-SUM over every finite abelian group of bounded exponent $m$, incl. $\mathbb{Z}_8^d$, $\mathbb{Z}_4^d \times \mathbb{F}_2^d$, $\mathbb{F}_2^d \times \mathbb{F}_3^d$ — found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:16Z`–`2026-12-19T21:18Z`
- **Target:** Ruhollah Majdoddin, *"Thin matrix products up to $D \le N^{0.172}$ and lossless reductions for 3SUM, Exact Triangle and APSP, with 3SUM over abelian groups and a dichotomy for coordinatewise problems"*, `arXiv:2610.17420v1` (Oct 12, 2026, `main.tex` §`g:sec:beyond`, L1985–1988; 2013–2014 lineage `1305.3827v1` / `ALW14`). Proves deterministic worst-case $O_{m,c}(n^{2-\delta(m)}(\log n)^5)$ randomized Word-RAM 3-SUM over every finite abelian group $G$ of exponent dividing $m$ with $|G| \le n^c$ ($\exp = 1.99725$ for $\Omega(m) \le 7$ unconditionally via $\Hyp^{\det}(1/14, 0.077)$).

## 1. Sources Checked & Exact Queries

1. **Primary source check (`tools/.arxiv_cache/eprint/2610.17420.src`, `main.tex` L1980–1995):**
   - Verified verbatim `Problem \label{g:prob:exponent}` at L1985–1988 (*"Is 3SUM over every finite abelian group of bounded exponent, with $|G|\le n^{O(1)}$, solvable in time $n^{2-\delta}$ for a $\delta>0$ that depends only on the exponent (given $\Hyp^{\det}(\eps,\gamma)$, or unconditionally)? The first open cases are $\Z_8^d$ and the mixed groups $\Z_4^d\times\F^d$ and $\F^d\times\mathbb F_3^d$."*).
2. **`tools/novelty_grep.py` (103 files incl. `lluiseriksson` 1,283 repos & Sweep 7):**
   - Tokens: `"2610.17420" "Majdoddin" "bounded exponent" "3-SUM" "3SUM" "2610.42012" "2612.27091"`.
   - Result: only `isitsolved` Big O Speedrun integer 3SUM claims; `0` competing hits.
3. **`tools/isitsolved_watch.py query`:**
   - `"2610.17420"` (`0`), `"Majdoddin"` (`1` unrelated: APSP Big O Speedrun), `"3SUM bounded exponent"` (`1` unrelated: integer 3SUM Big O Speedrun), `"3-SUM finite abelian group"` (`37` unrelated, e.g. Mrs. Gerber's Lemma). **0 relevant hits.**
4. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"2610.17420"` (7 noise), `"Majdoddin 3SUM"` (`0`), `"3SUM finite abelian group"` (`0`), `"3-SUM bounded exponent"` (1 unrelated), `"3SUM Z8 Z15"` (`0`), `"subquadratic 3SUM abelian"` (`0`). **0 relevant hits.**
5. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"2610.17420"`, `"3SUM abelian"`, `"3-SUM abelian"`, `"bounded exponent 3SUM"`, `"3SUM Z_8"`, `"3SUM finite group"`, `"3SUM composite"` → **`0` hits each.**
   - `"Majdoddin"` → `2` hits: `hexagon:2611.00149v1` (ETH refutation counting-engine barriers, unrelated) and `hexagon:2611.00388v1` (*"Which Fine-Grained Lower Bounds Survive the Refutation of 3SUM and APSP?"*, 1,772-char abstract has `0` hits for `abelian`/`exponent`/`z_8`/`z_4`/`composite`/`2610.17420`). **0 relevant hits.**
6. **Live GitHub Search API + `lluiseriksson` snapshot (clearing Gate 1's GH Search gap!):**
   - REST Search: `"2610.17420"` (`0`), `"3SUM abelian"` (`0`), `"majdoddin 3sum"` (`0`), `"3-SUM bounded exponent"` (`1`: `noah-stokes/3sum-improved-bound`, README verified = **integer 3SUM** Lean Big O Speedrun `1.920279...`, unrelated).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): `3` unrelated substring hits (`quantum-grassmannian`, `quantum-k-polynomial`, `jsp-001003-sums-of-products`). **`0` relevant hits.**
7. **Live Zenodo API (tight quoted queries):**
   - `"\"2610.17420\""` (`0`), `"\"Majdoddin\""` (5 unrelated: ISAC MIMO / facet decompositions), `"\"3SUM\" \"bounded exponent\""` (24 top unrelated), `"\"3-SUM\" \"bounded exponent\""` (30 top unrelated). **0 relevant hits observed.**
8. **Citation Lineage (S2 / OpenAlex):**
   - **Semantic Scholar `ARXIV:2610.17420/citations`:** **`4/4` citers (`next=None`)** — ALL inspected:
     - `2611.29061` (3-FRP directed multi-failure replacement paths — abstract verified, unrelated).
     - `2611.17215` (real-weight deterministic APSP — abstract verified, unrelated).
     - `2611.06231` (constant-depth hyperclique / OV — abstract verified, unrelated).
     - `2610.42012` (Chan–Itakura–Ma–Yu, *"3SUM Made Simpler..."* — full `.src` scanned below, `0` hits).
   - **OpenAlex `W7221808527` (`2610.17420`):** `cited_by_count=6` (`filter=cites:W7221808527` HTTP `429`).
   - `S2_2610_42012` & `S2_1305_3827`: HTTP `429` (flagged for Gate 3 retry).
9. **Full `.src` scans of ALL 5 related Oct–Dec 2026 `3SUM` papers:**
   - `2610.42012`, `2612.27091` (Bringmann–Gorbachev, Dec 16), `2612.10907` (Carmel, Dec 7), `2610.15663`, `2610.06783` (Alman–Vassilevska Williams, Oct 2026) → **`0` hits** for `bounded exponent`, `prob:exponent`, `\Z_8`, `\mathbb{Z}_8`, `finite abelian`, `Z_{15}`, or `abelian group`.
10. **Live `tools/arxiv_fetch.py query --no-cache` (4 queries):**
    - `all:"2610.17420" OR au:Majdoddin` (`11`, newest CS `2610.41622v1` Anthropic 3-SAT crossover, unrelated).
    - `(all:"3SUM" OR all:"3-SUM") AND (all:"abelian" OR all:"bounded exponent" OR all:"finite group")` (`25`; `2610.17420v1` itself, rest unrelated).
    - `(all:"3SUM" OR all:"3-SUM") AND (all:"Z_8" OR all:"Z_4" OR all:"Z_6" OR all:"Z_15" OR all:"composite" OR all:"prime power")` (`20`; unrelated).
    - `all:"3SUM" AND all:"subquadratic"` (`15`, newest `2612.10907v1` integer 3SUM, `2610.42012v2`, `2610.17420v1`, `2610.15663v1`, `2610.06783v1`, all `.src`-scanned).
11. **Web searches (`search_web`, 3 queries):**
    - Confirmed `2610.17420` only reaches exponent $p^2$ (e.g., $\mathbb{Z}_4^d$) and leaves general bounded-exponent finite abelian groups open; **0** solutions found.

## 2. Near Misses (Why None Resolve the Target)

- **`arXiv:2610.17420v1` (Majdoddin, Oct 12, 2026):** Solves elementary abelian groups $\mathbb{F}_p^d$ and exponent dividing $p^2$ (e.g., $\mathbb{Z}_4^d$), explicitly leaving $\mathbb{Z}_8^d$, $\mathbb{Z}_4^d \times \mathbb{F}_2^d$, $\mathbb{F}_2^d \times \mathbb{F}_3^d$, and general bounded exponent open as `g:prob:exponent`.
- **`hexagon:2611.00388v1` (Nov 2026):** Extends thin matrix product $\varepsilon < 0.1784$ and studies surviving conditional lower bounds; abstract mentions no abelian/composite/bounded-exponent 3-SUM.
- **`arXiv:2610.42012v2` / `2612.10907v1` / `2612.27091v1` / `2610.15663v1` / `2610.06783v1`:** Integer/real 3SUM, odd $k$-SUM, and APSP; `0` `.src` hits on bounded-exponent abelian groups.
- **`noah-stokes/3sum-improved-bound` & `isitsolved` Big O Speedrun:** Integer 3SUM only.

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `filter=cites:W7221808527`:** HTTP `429` (`cited_by=6` vs S2 `4`, leaving 2 OA-only records—possibly `2611.00388v1` / `2610.41622v1`—unenumerated).
- **Semantic Scholar `ARXIV:2610.42012/citations` & `ARXIV:1305.3827/citations`:** HTTP `429` (retry in Gate 3).
- **`hexagon:2611.00388v1` full text:** Checked 1,772-char abstract only (fetch `.src`/PDF in Gate 3 if accessible).
- **Zenodo broad `"3SUM" "bounded exponent"` (`24`) / `"3-SUM" "bounded exponent"` (`30`):** Top results only inspected.
