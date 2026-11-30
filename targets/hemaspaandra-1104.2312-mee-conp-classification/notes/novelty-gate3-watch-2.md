# Gate 3 Independent Novelty Receipt — `targets/hemaspaandra-1104.2312-mee-conp-classification/`

- **Reviewer:** `watch-2` (independent of `attack-4` and Gate 2 `watch-6`)
- **Timestamp (UTC):** `2026-11-30T01:12:00Z`
- **Target:** `targets/hemaspaandra-1104.2312-mee-conp-classification/` — Edith Hemaspaandra & Henning Schnoor, *"Minimization for Generalized Boolean Formulas"*, `arXiv:1104.2312v1` (`minimization_TR.tex` §4 L740 / *IJCAI 2011* §6, pp. 566–571, `DOI:10.5591/978-1-57735-516-8/IJCAI11-102`).
- **Audited Claim:** $\Sigma_2^p$-completeness under linear-size logspace many-one reductions of $\mathrm{MEE}(\Gamma)$ for every finite clausal constraint language $\Gamma$ single-clause expressing $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ or $\overline{\Gamma_3^{\min}} = \{R_{1,2}, R_{2,1}, R_{3,0}\}$, including $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ (fixed $k \ge 3$) and $0$-valid $\mathrm{MEE}(\Gamma_3^{\min})$.
- **Verdict:** **PASS (Gate 3 Independent Novelty Clear)**

---

## 1. Sources Searched & Exact Queries

1. **Primary source (`tools/.arxiv_cache/eprint/1104.2312.src :: minimization_TR.tex`, 751 lines):**
   - Verified `L736–740` (`\section{Conclusion and Open Questions}`): verbatim open question on classifying $\mathrm{coNP}$-hard cases of $\mathrm{MEE}(\Gamma)$ and $\mathrm{MEE}(B)$, specifically whether any are $\Sigma_2^p$-complete despite Umans (`[Uma01]`) because $\Gamma$ and $B$ are finite.
   - Verified `L350–360`, `L385–400`, `L565`, `L703`: $\mathrm{MEE}(\Gamma)$ measures clause count and allows variable identification inside $\Gamma$-clauses.
2. **Local competition & snapshot index (`1,971` files across `watch/snapshots/` & `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "1104.2312" "MEE(" "Minimization for Generalized" "Schnoor" "IJCAI11-102"` -> `0` lines across `0/1971` files (`exit 0`).
   - `.venv/bin/python tools/novelty_grep.py "hemaspaandra" ...` -> matched only earlier `1997–2004` complexity targets (`hemaspaandra-1997-*`, `hemaspaandra-cs9910006-*`, `hemaspaandra-cs0410021-*`); `0` overlap with `1104.2312`.
3. **`isitsolved.com` database (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queried `"1104.2312"`, `"Hemaspaandra"`, `"Schnoor"`, `"Minimization for Generalized"`, `"MEE"`, `"k-CNF"` -> `0` relevant resolutions (`2` unrelated 1995/1997 Hemaspaandra claims `IIS-C-2142`/`IIS-C-2149`; `0` claims/reports on $\mathrm{MEE}(\Gamma)$ or fixed-width $k$-CNF minimization).
4. **GitHub repositories (`gh search repos --limit 10`):**
   - Queries `"hemaspaandra"`, `"minimum equivalent expression"`, `"k-cnf minimization"` -> `[]` (`0` hits).
5. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1104.2312,2610.34516,2603.05055` -> `1104.2312v1` (`2011-04-12T19:38:32Z`, no `jref`, no `doi`, no v2).
   - `all:"Minimization for Generalized Boolean Formulas"` -> `1` hit (`1104.2312v1`).
   - `all:"3-DNF" AND all:"minimization"` (`0` hits), `all:"k-CNF" AND all:"minimization"` (`1` unrelated hit `1006.0744v3`), `all:"k-DNF" AND all:"minimization"` (`3` unrelated hits `0910.3127v2`, `1008.1789v1`, `1806.10222v1`), `au:Hemaspaandra AND all:minimization` (`4` hits; only `1104.2312v1` on formula minimization), `au:Schnoor AND all:minimization` (`5` hits; only `1104.2312v1` on formula minimization).
   - Also fetched metadata for `id_list=2606.25863,2105.14307,2611.05614`.
6. **Semantic Scholar & OpenAlex complete citing-paper sweeps (`2011–Nov 2026`):**
   - **Semantic Scholar (`DOI:10.5591/978-1-57735-516-8/IJCAI11-102`, HTTP 200):** retrieved all `26` citations (`2012–2026`), including `2606.25863` (*PACMSE* 2026), `2603.05055` (*Modal Fragments*, Mar 2026), Liberatore (*AMAI* 2024, `2006.11152`, `2005.04123` *APAL*, `2205.00762` ECCC), Dubslaff et al. (`2201.07280`, *JSS* 2023), Makhija–Gatterbauer (`2105.14307`, *PACMMOD* 2024), Takhanov (`2104.05065`, *Constraints* 2023), Cropper–Tourret (`1902.09900`, `1907.10952`), Gwynne–Kullmann (`1204.6529`).
   - **OpenAlex (`W1572578702`, `cited_by_count: 24`, HTTP 200):** retrieved all `22` returned `cites:W1572578702` works (`2013–2026`), cross-confirming the S2 list with `0` resolutions of $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ or $\mathrm{MEE}(\Gamma_3^{\min})$.
7. **Web & ECCC searches (`search_web` + `eccc.weizmann.ac.il`):**
   - `"Minimization for Generalized Boolean Formulas" Hemaspaandra Schnoor`
   - `"k-CNF" OR "k-DNF" minimization "Sigma_2^p" OR "Sigma_2" "many-one" OR "complete"`
   - `"MEE(" "Hemaspaandra" OR "Schnoor" "coNP-hard" OR "Sigma_2"`
   - `"2603.05055" OR "2610.34516" "formula minimization" OR "DNF minimization" OR "CNF"`
   - `"Boros" "Cepek" "Kucera" 2013 OR 2014 "minimization" "CNF" OR "DNF" OR "Hemaspaandra"`
   - `"minimum equivalent" "k-DNF" OR "k-CNF" OR "3-DNF" OR "3-CNF" "NP-hard" OR "coNP-hard" OR "Sigma_2"`
   - `site:eccc.weizmann.ac.il` for `"Hemaspaandra" OR "Schnoor" OR "k-DNF minimization" OR "k-CNF minimization" OR "MEE("` (`0` results).

---

## 2. Near-Misses Found & Why They Do Not Settle the Exact Statement

- **Umans (`STOC 1998` / *JCSS* 2001) & Buchfuhrer–Umans (`ICALP 2008` / *JCSS* 2011):** Prove $\Sigma_2^p$-completeness for unrestricted-width `DNF`/`CNF` minimization (many-one) and full-basis propositional formulas (Turing). `minimization_TR.tex` L740 explicitly notes this does not imply $\Sigma_2^p$-completeness for finite constraint languages $\Gamma$ (constant clause width).
- **Reijo Jaakkola (`arXiv:2610.34516v1`, Oct 2026, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"*):** Inspected cached `2610.34516.src :: main.tex` (`427` lines, `L33–176`); proves $\Sigma_2^p$-completeness under many-one reductions for **unrestricted full-basis** propositional formulas (variable-occurrence size), not finite clausal constraint languages $\Gamma$ or fixed-width $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$.
- **Bezhanishvili, ten Cate, Ganguly, & Meier (`arXiv:2603.05055v1`, Mar 2026, *"Modal Fragments"*):** Inspected cached `2603.05055.src :: main.tex` (`2713` lines, `L724–731`); cites Hemaspaandra–Schnoor (2011) directly as *"solvable in polynomial time. Otherwise it is (at least) $\class{coNP}$-hard"*, confirming the open classification status through March 2026.
- **Boros, Čepek, & Kučera (*TCS* 2013, `10.1016/j.tcs.2013.09.016`) & Čepek, Gurský, & Kučera (*JAIR* 2014):** Study decomposition certificates for Horn/general CNF minimality proofs and $\Sigma_2^p$-completeness of **matched CNF** minimization (unbounded-width clauses with distinct-representative matching variables), not fixed-arity $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ or $\mathrm{MEE}(\Gamma_3^{\min})$.
- **Krapivin, Przybocki, & Subercaseaux (`arXiv:2611.05614v1`, Nov 2026, *"The CNF Encoding Complexity of Boolean Functions"*):** Upper bounds on CNF encodings with auxiliary variables; does not restrict clause width to fixed $k$ or classify $\mathrm{MEE}(\Gamma)$.
- **Masek (1979) / Czort (1999) / Allender–Hellerstein–McCabe (*CCC* 2006):** Truth-table `Min-DNF` / `MCSP` (`NP`-completeness / inapproximability), distinct from formula-input $\mathrm{MEE}(\Gamma)$.

---

## 3. Scope Not Covered

- **`dblp.org` automated API queries:** returned `-1` (Anubis anti-bot challenge; not bypassed).
- **Semantic Scholar lookup by `arXiv:1104.2312`:** returned HTTP `429`; covered instead via S2 lookup on `DOI:10.5591/978-1-57735-516-8/IJCAI11-102` (HTTP `200`, all `26` citers) plus OpenAlex `W1572578702` (HTTP `200`, all `22` returned citers).
- **`gh search code`:** omitted due to recurring GitHub code-search `HTTP 429` rate limits (`gh search repos` succeeded cleanly with `0` hits).
- **Paywalled journal/proceedings PDFs without arXiv LaTeX sources** (e.g., *TCS* 2013, *JAIR* 2014, *AMAI* 2024): checked via titles, abstracts, DBLP/OpenAlex metadata, and web search summaries rather than full-text download.
