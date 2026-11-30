# Gate 2 Novelty Receipt — `targets/hemaspaandra-1104.2312-mee-conp-classification/`

- **Reviewer:** `watch-6`
- **Timestamp (UTC):** `2026-11-30T01:01:40Z`
- **Target:** `targets/hemaspaandra-1104.2312-mee-conp-classification/` (Edith Hemaspaandra & Henning Schnoor, *"Minimization for Generalized Boolean Formulas"*, `arXiv:1104.2312v1`, `minimization_TR.tex` §4 line 740 / *IJCAI 2011* §6, pp. 566–571, `doi:10.5591/978-1-57735-516-8/IJCAI11-102`).
- **Verdict:** **PASS (Gate 2 Novelty Clear)**

## Exact Sources Searched & Queries

1. **Primary source verification (`tools/.arxiv_cache/eprint/1104.2312.src` -> `minimization_TR.tex`):**
   - Directly verified `minimization_TR.tex` L350–354 (`MEE(\Gamma)` defined as minimum clause count of an equivalent $\Gamma$-formula) and L740: *"Open questions include the exact classification of the $\mathrm{coNP}$-hard cases. It is likely that most of them are $\mathrm{NP}$-hard as well. It would be very interesting to determine whether some of these are actually $\Sigma_2^p$-complete (this does not follow directly from the $\Sigma_2^p$-completeness of the minimization problem for CNF formulas [Uma01], since our constraint languages $\Gamma$ and bases $B$ are finite)."*
2. **Local competition & snapshot index (`1,970` files across `1,904` discovered repos, arXiv, ECCC, HexagonMath, Papex, OpenAI-Math, Formal-Conjectures):**
   - `.venv/bin/python tools/novelty_grep.py "1104.2312" "Hemaspaandra" "Schnoor" "MEE(" "Minimum Equivalent"` -> `29 lines across 6/1970 files` (all older Hemaspaandra `1997–2004` targets; `0` hits on `1104.2312`, `Schnoor`, `MEE(`, or `Minimum Equivalent`).
3. **`isitsolved.com` database (`tools/isitsolved_watch.py`):**
   - Queries `"Minimization for Generalized Boolean Formulas"`, `"Hemaspaandra Schnoor"`, `"k-CNF minimization"`, `"MEE Sigma_2"` -> `0` relevant hits (`2` unrelated dobbertin/RM report matches).
4. **Crossref, Semantic Scholar, arXiv eprint inspection, & Web Searches (`2011–Nov 2026`):**
   - Semantic Scholar citations of `ARXIV:1104.2312`: all `26` citations retrieved and checked (`2603.05055`, `2606.25863`, Liberatore *AMAI* 2024 `10.1007/s10472-024-09955-5`, Dubslaff et al. `2201.07280`/`2023`, `2205.00762`, Takhanov `2104.05065` / *Constraints* 2023, `2105.14307`, etc.).
   - Inspected `tools/.arxiv_cache/eprint/2603.05055.src` (`Modal Fragments`, March 2026): `main.tex` L726–732 still cites Hemaspaandra–Schnoor (2011) directly as *"Otherwise it is (at least) $\class{coNP}$-hard"* with no $\Sigma_2^p$-completeness upgrade.
   - Inspected `tools/.arxiv_cache/eprint/2610.34516.src` (Jaakkola, Oct 2026, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"*): establishes $\Sigma_2^p$-completeness for unrestricted full-basis propositional formula `MEE`, not finite clausal constraint languages $\Gamma$ or $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$.
   - Crossref & web searches for `"A decomposition method for CNF minimality proofs"` (Boros–Čepek–Kučera, *TCS* 2013, `10.1016/j.tcs.2013.09.016`), Čepek–Gurský–Kučera (*JAIR* 2014 matched CNFs), `"3-DNF minimization"`, `"k-CNF minimization"`, and `"Minimization for Generalized Boolean Formulas"` `"Sigma_2"`.

## Near-Misses Found & Why They Do Not Settle This Target

- **Umans (`STOC 1998` / *JCSS* 2001) & Buchfuhrer–Umans (*JCSS* 2011) & Jaakkola (`arXiv:2610.34516v1`, Oct 2026):** Establish $\Sigma_2^p$-completeness of unrestricted-width `DNF`/`CNF` and full-basis propositional formula `MEE`, which (`minimization_TR.tex` L740 explicitly notes) does not imply $\Sigma_2^p$-completeness for finite constraint languages $\Gamma$ (constant clause width $k$).
- **Boros, Čepek, & Kučera (*TCS* 510:111–126, 2013, `10.1016/j.tcs.2013.09.016`) & Čepek, Gurský, & Kučera (*JAIR* 2014):** Prove $\mathrm{NP}$-hardness of Horn / Horn-`3-CNF` minimization and $\Sigma_2^p$-completeness for **matched CNF** minimization (unbounded clause width with SDR variable condition), not finite-width $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ or $\mathrm{MEE}(\Gamma_3^{\min})$.
- **Takhanov (`arXiv:2104.05065` / *Constraints* 2023) & Liberatore (`arXiv:2006.11152` / *AMAI* 2024):** Study CSP densification/sparsification and forgetting-after-Horn-size, not $\Sigma_2^p$-completeness of $\mathrm{coNP}$-hard finite constraint minimization $\mathrm{MEE}(\Gamma)$.

## Scope Not Covered

- `tools/.arxiv_cache/eprint/2205.00762.src` downloaded as non-tar (PDF-only source) and was inspected via arXiv abstract only (`Superredundancy` complexity analysis tool); paywalled *IJCAI*/*TCS*/*JAIR*/*AMAI* PDFs without public arXiv LaTeX sources were inspected at abstract/snippet level, and `notes/lit-check.md`'s OpenAlex citer scan (`22` citers) was cross-checked rather than re-queried via OpenAlex due to OpenAlex HTTP `429` limits.
