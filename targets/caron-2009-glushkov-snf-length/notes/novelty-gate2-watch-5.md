# Gate 2 Novelty & Prior-Art Receipt — `caron-2009-glushkov-snf-length`

- **Target:** [`targets/caron-2009-glushkov-snf-length/`](../TARGET.md) — Pascal Caron and Marianne Flouret, *"Algorithms for Glushkov $\mathbb{K}$-graphs"*, `arXiv:0907.4296v2` (`Arxive.tex` `L42–45, L86–88, L114–176, L240–303, L350–358`) / *"On Glushkov $\mathbb{K}$-graphs"*, *Scientific Applications of Language Methods*, pp. 129–159 (2010), `DOI:10.1142/9781848165458_0003` (extended abstract *CIAA 2002*, *LNCS* 2608, `DOI:10.1007/3-540-44977-9_25`).
- **Watcher:** `watch-5`
- **Timestamp (UTC):** `2026-12-01T06:46Z`
- **Verdict:** **PASS — NOVEL / GENUINELY OPEN IN PRIOR ART + EXACT MODEL MATCH**

---

## 1. Sources & Exact Queries Checked

| Source | Exact Query / Identifier | Observed Result |
|---|---|---|
| Primary TeX source | `tools/.arxiv_cache/eprint/0907.4296/Arxive.tex` (`L1–190, L230–460, L1550–1660`) | Confirms exact definitions (`L114–175`, `Table 1` `L240–277`, `L280–303`, SNF `L350–353`), Caron–Flouret's non-SNF example $(2a^+ + (3b)^+)^*$ (`L356–358`), and open question (`L42–45, L87–88`). |
| Local snapshots & workspace | `.venv/bin/python tools/novelty_grep.py "0907.4296" "Caron" "Flouret" "Glushkov" "Star Normal Form" "litteral" --max-total 20` | `5` lines across `4/2276` files (`emberian__ochevidnost` on Glushkov's Evidence Algorithm in mathematical logic, unrelated `mylesparslow`). `0` target overlaps. |
| `isitsolved.com` | `.venv/bin/python tools/isitsolved_watch.py query "0907.4296" "Glushkov" "Star Normal Form"` | `{}` on `0907.4296` and `Glushkov`; `25` unrelated hits on `"Star Normal Form"` (`Tate's rational leading-term Stark conjecture`, `Shuffle-Exchange`, etc.). `0` automata/WFA matches. |
| Crossref | `10.1142/9781848165458_0003`; `10.3233/FI-2011-427`; `10.1007/3-540-44977-9_25` | Chapter `10.1142/9781848165458_0003` (*On Glushkov $\mathbb{K}$-graphs*, `cited: 1`), *CIAA 2002* (`cited: 1`), *Fund. Inf.* 2011 (`cited: 7`). |
| OpenAlex | `W4239891284` (`cited_by: 2`), `W161017821` (`cited_by: 8`), `W4229706798` (`cited_by: 2`) | Confirms low citation footprint across 2002–2026. |
| Semantic Scholar | Citations of `ARXIV:0907.4296` (`1`), `10.3233/FI-2011-427` (`8`), `10.1007/3-540-45007-6_14` (`5`) | Covers Caron–Flouret *FI* 2011, Brzozowski `1207.1982` / `conf/wia/Brzozowski12`, Fischer–Huch–Wilke 2010, Monmege 2013/2014, Attou–Mignot–Miklarz `2301.13054`, Simon–Flouret 2005, plus neural/evolutionary papers. |
| arXiv API & Eprints | `au:Caron AND au:Flouret` (`1406.3214v2`, `0907.4296v2`); `au:Mignot AND (ti:Glushkov OR ti:expression OR ti:SNF)`; `"Star Normal Form"` (`1009.3599v1`, `0907.4296v2`); TeX grep across `2301.13054` & `1406.3214` | **`0` occurrences** of `SNF`, `star normal form`, `alphabetic width`, or `0907.4296` in `2301.13054` or `1406.3214`; `1009.3599v1` is experimental Boolean regex-to-NFA conversion in FAdo. |
| GitHub & Web search | `gh search repos '0907.4296 OR "Star Normal Form" "semiring" OR "Glushkov" "K-expressions"'`; `search_web` on `"Star Normal Form" "semiring" ...` & `"From Glushkov WFAs to" ...` | `0` competing repos; `0` prior refutations or proofs found. |
| Verifier & AST audit | `.venv/bin/python -u targets/caron-2009-glushkov-snf-length/verify.py` + AST check | `ALL VERIFICATION SUITES PASS` (Suites 0–3, `exit 0`); `1001` lines, `floats=[], divs=[], rands=[]`. |

---

## 2. Near-Misses & Scope / Not Covered

- **Near-misses:**
  - **Brüggemann-Klein (1993)** (`\cite{Bru93}`) and **Gouveia–Moreira–Reis (`1009.3599v1`)** treat only the **Boolean** semiring $\mathbb{B}$, where literal-length-preserving SNF always exists in linear time.
  - **Caron & Flouret (*Fund. Inf.* 109(1), 2011, `10.3233/FI-2011-427`)** and **Attou–Mignot–Miklarz (`2301.13054`, *RAIRO-TIA* 2024)** study conversion from Glushkov WFAs / derivatives back to $\mathbb{K}$-expressions / monadic expressions (`0` mentions of SNF or literal-length preservation in `2301.13054`).
  - **Caron & Flouret (`Arxive.tex` `L356–358`)** exhibit $E = (2a^+ + (3b)^+)^*$ solely as a single syntactic example of a non-SNF $\mathbb{K}$-expression, without investigating whether an equivalent SNF expression of literal length $\le 2$ exists.
- **Not covered / disclosures:** Paywalled PDFs for *Scientific Applications of Language Methods* (`10.1142/9781848165458_0003`, titled *"On Glushkov $\mathbb{K}$-graphs"* vs arXiv *"Algorithms for Glushkov $\mathbb{K}$-graphs"*), *Fundamenta Informaticae* 109(1) (`10.3233/FI-2011-427`), and *LNCS* 2608 / 2759 (*CIAA 2002* / *CIAA 2003*) were not opened directly; `S2` returned HTTP 404 on direct DOI queries for the two book chapters (`10.1142/9781848165458_0003`, `10.1007/3-540-44977-9_25`).
