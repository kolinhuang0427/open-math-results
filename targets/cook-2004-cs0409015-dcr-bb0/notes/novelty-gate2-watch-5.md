# Gate 2 Novelty Receipt — `cook-2004-cs0409015-dcr-bb0`

- **Checked UTC:** `2026-11-29T14:17:30Z`
- **Watcher:** `watch-5`
- **Target:** `targets/cook-2004-cs0409015-dcr-bb0/` (Stephen Cook and Neil Thapen, *"The strength of replacement in weak arithmetic"*, `arXiv:cs/0409015v1` / *LICS 2004* / *ACM TOCL* 7(4):749–764, 2006, `DOI:10.1145/1183278.1183283`, §1 ll. 561–584: strong $\Delta^b_1$-comprehension vs. $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$)
- **Verification Re-run:** `.venv/bin/python targets/cook-2004-cs0409015-dcr-bb0/verify.py` -> `PASS` (Suites 1–5)
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior settlements of $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ (Theorem 1), the unconditional relativized separation $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \not\vdash \mathrm{BB}(\alpha, \beta)$ via the Sample-Query Random-Variable Model $K(F_{\mathrm{samp}})$ (Theorem 2), or the exact-$k$-to-$1$ collapse / Valiant–Vazirani simultaneous isolation equivalence (Theorem 3) across 2004–2026 literature and competing repositories.

## Sources & Exact Queries Checked (`2026-11-29T13:53Z–14:17Z`)

1. **Primary source (`tools/.arxiv_cache/eprint/cs_0409015/neil.tex` L550–585):**
   - Confirmed exact verbatim statement and open scope: Cook–Thapen leave the separation between strong $\Delta^b_1$-comprehension and $\Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$ unexplored (*"We have not looked for a separation between this last theory and $\Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$."*).
2. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - `"0409015" "Cook-Thapen" "1119439" "Sample-Query"` across `1,859` snapshot files -> `0` lines matched.
   - `"cs/0409015"` and `"cook-2004-cs0409015-dcr-bb0"` -> hit only our `watch/snapshots/arxiv/citing_papers.{json,md}` (`25` citing records).
3. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries `"0409015"`, `"Cook-Thapen"`, `"comprehension"`, `"Johannsen"`, `"DCR"`, `"bounded collection"`: `0` matching claims or reports (`comprehension` returned 2 unrelated journal entries; `Johannsen` returned only `IIS-O-5202` Reed's conjecture; `bounded collection` returned unrelated combinatorics/graph entries).
4. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="cs/0409015"`: sole version `cs/0409015v1` (`2004-09-08`).
   - `all:"Cook" AND all:"Thapen" AND all:"replacement"`: returns only `cs/0409015v1`.
   - `all:"comprehension" AND all:"replacement" AND (cat:cs.LO OR cat:math.LO OR cat:cs.CC)`: `10` unrelated results.
5. **Citing-Paper & Citation Databases (`2004–2026` via Semantic Scholar, Crossref, OpenCitations):**
   - **Crossref:** `10.1109/lics.2004.1319620` (`6` refs), `10.1145/1183278.1183283` (`12` refs).
   - **OpenCitations:** `10.1145/1183278.1183283` (`36` citations, incl. `29` from 2019–2021, mostly Krajíček 2019 CUP book `10.1017/9781108242066.*`); `10.1109/lics.2004.1319620` (`5` citations).
   - **Semantic Scholar / Local `citing_papers.json` (`25` citers):** inspected 2020–2026 citers directly (`2610.15018v1`, `2602.19934v1`, `2506.20221v5`, `2505.14516v5`, `2012.08998v1`, `2004.02448v3`) plus earlier citing papers (`10.1007/s00153-016-0484-9`, `10.2168/lmcs-2(1:3)2006`, `10.1007/11538363_26`).
6. **ECCC, GitHub, Zenodo, `lefttosolve.com`, and Web Search:**
   - **ECCC (`search2/`):** `Cook+Thapen`, `Delta+comprehension`, `strong+comprehension` -> `0` hits.
   - **GitHub (`gh search code` / `gh search repos`):** `"0409015"` (`41` non-arXiv CBETA/region hits), `"The strength of replacement in weak arithmetic"` (`3` BibTeX files), `"Cook Thapen"`, `"Sample-Query Random-Variable"`, `"BB(\Sigma"`, `"comprehension" "C^0_2"` -> `0` proof/resolution matches.
   - **Zenodo API (`zenodo.org/api/records`):** `"Cook Thapen"`, `"0409015"`, `"strong comprehension bounded arithmetic"` -> `0` relevant hits.
   - **`lefttosolve.com/api/problems`:** `"0409015"`, `"Cook-Thapen"`, `"comprehension"` -> `0` bounded-arithmetic hits.
   - **`search_web`:** `"Cook" "Thapen" "The strength of replacement in weak arithmetic" ...`, `"strong" "Delta^b_1" "comprehension" ...`, `"Krajicek" "forcing with random variables" ...`, `"Garlík" "Construction of models of bounded arithmetic by restricted reduced powers" ...` -> `0` prior resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Ondřej Ježil & Dimitrios Tsintsilidas (`arXiv:2602.19934v1`, Feb 2026, *"Parallelism and Adaptivity in Student-Teacher Witnessing"*):** Cites Cook–Thapen (2006) in `main.tex` L140 & `introduction.tex` L277 only for separating $\mathrm{PV}_1$ from $\mathrm{PV}_1 + \mathrm{BB}(\Sigma^b_1)$ under $\mathrm{NP} \not\subseteq \mathrm{P}/\mathrm{poly}$ (and resolving Buss–Ressayre and Pollett open problems on $\mathrm{BB}(\Sigma^b_{i+1})$ / $\mathrm{LLIND}$). Extracted TeX verified (`0` occurrences of `comprehension` or $\mathsf{str\text{-}\Delta^b_1\text{-CA}}$); does not compare $\mathsf{str\text{-}\Delta^b_1\text{-CA}}$ against $C^0_2$.
- **Ondřej Ježil (`arXiv:2505.14516v5`, *LMCS* 2026, *"Prime Factorization in Models of $\mathrm{PV}_1$"*):** Shows conditionally on circuit hardness of factoring that $\mathrm{PV}_1 + \mathrm{BB}(\Sigma^b_0)$ does not prove every number has a prime divisor; does not address strong $\Delta^b_1$-comprehension or separate $T_{\mathrm{str}}$ from $C^0_2$.
- **Johannes Heil & Moritz Müller (`arXiv:2610.15018v1`, Oct 2026) & Moritz Müller (`arXiv:2012.08998v1`, Dec 2020):** Study definable selective-ultrafilter local witness models for proof complexity generators and typical forcings for universal $T^1_2(\alpha)$; neither constructs a model of $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) + \neg\mathrm{BB}(\alpha, \beta)$.
- **Michal Garlík (`10.1007/s00153-016-0484-9`, *Arch. Math. Logic* 2016, *"Construction of models of bounded arithmetic by restricted reduced powers"*):** Separates strict $R^1_2(g)$ from $R^1_2(g)$ under a hard one-way permutation; does not touch $\mathsf{str\text{-}\Delta^b_1\text{-CA}}$ vs. $C^0_2$.
- **Johannsen–Pollett (2000/2002) & Phuong Nguyen–Stephen Cook (`10.2168/lmcs-2(1:3)2006`, *LMCS* 2006):** Establish $C^0_2 \equiv_{\forall\Sigma^b_1} \mathrm{DCR}$ and $\mathrm{VTC}^0 \equiv_{\mathrm{RSUV}} \mathrm{DCR}$, leaving $\mathsf{str\text{-}\Delta^b_1\text{-CA}}$ vs. $C^0_2$ open (as explicitly noted in Cook–Thapen L582–583).

## Bounded-Search Caveats (What Was Not Covered)

- Unrelativized separation $T_{\mathrm{str}} \not\vdash C^0_2$ (conditionally or unconditionally) is explicitly left open in `PROOF.md` Theorem 3(c).
- Closed-access/paywalled workshop proceedings, unpublished doctoral theses not indexed in arXiv/OpenCitations/Crossref/ECCC, and private repositories were not searched.
