---
source: "arXiv:1404.2824v1 [cs.FL] (2014-04-01, 12.72 yr; FUN 2014 LNCS 8496:74-88, doi:10.1007/978-3-319-07890-8_7), restated in arXiv:2003.03222v2 / TCS 842:86-99 (2020, doi:10.1016/j.tcs.2020.07.035), Section 5.1 Conjecture (PNF_enumeration_arxiv.tex L627-629)"
status: reported
reported_utc: 2026-12-29T15:23:00Z
owner: scout-1
updated: 2026-12-29T15:23:00Z
identifiers:
  arxiv: "1404.2824v1"
  doi: "10.1007/978-3-319-07890-8_7"
  restated_arxiv: "2003.03222v2"
  restated_doi: "10.1016/j.tcs.2020.07.035"
  problem: "Average-case O(n) running time of MemberPN(w) / MemberPNF(w) for prefix normal words (L627-629)"
---

# Average-Case $O(n)$ Running Time of `MemberPN(w)` for Prefix Normal Words

## Primary Source & Verbatim Statement

- **Primary Source:** Péter Burcsi, Gabriele Fici, Zsuzsanna Lipták, Frank Ruskey, and Joe Sawada, *"Normal, Abby Normal, Prefix Normal"*, `arXiv:1404.2824v1 [cs.FL]` (submitted `2014-04-01`, **12.72 yr old**; `Comments: "Accepted at FUN '14"`; `Journal-ref: LNCS 8496, pages 74-88 (2014)`, `doi:10.1007/978-3-319-07890-8_7`), `PNF_enumeration_arxiv.tex` **L586–629**.
- **Verbatim Conjecture (`PNF_enumeration_arxiv.tex`, L627–629):**
  ```latex
  \begin{conjecture}
  The membership tester {\sc MemberPN}($w$) for prefix normal words \blue{funs} in average case $O(n)$-time.
  \end{conjecture}
  ```
  *(Note typo `\blue{funs}` for `runs` in the arXiv source, and typo `1.106` for `2.106` in Table `tab:ratios`(b) at $n=16$.)*
- **Journal Restatement (`arXiv:2003.03222v2` / *Theor. Comput. Sci.* **842**:86–99, 2020, `doi:10.1016/j.tcs.2020.07.035`, `Final_JV_genalgo-els_final.tex` L833–835 & L849–864 & L880; author list replaces F. Ruskey with R. Raman):**
  ```latex
  \begin{conjecture}
  The membership tester {\sc MemberPNF}($w$) for $\LPN$ runs in  $O(n)$-time on average, where the average is taken over all words of length $n$.
  \end{conjecture}
  ```
- **Exact Algorithm Definition (`1404.2824v1` L591–622; `2003.03222v2` L849–864):**
  - Over all $2^n$ binary words $w \in \{0, 1\}^n$ (uniform distribution), Phase I decomposes $w$ into maximal $1^*0^*$ run-length blocks $(s_1, t_1)(s_2, t_2)\cdots(s_c, t_c)$ in $O(n)$ time (unit-cost word-RAM model matching L591/L595/L616) and rejects $w$ if, for some $2 \le i \le c$:
    1. **(Test (a)):** $s_i > s_1$ (the longest run of $1$s is not at the prefix); or
    2. **(Test (b)):** $s_{i-1} + t_{i-1} + s_i \le s_1 + t_1$ and $s_{i-1} + s_i > s_1$ (a factor $1^{s_{i-1}}0^{t_{i-1}}1^{s_i}$ no longer than the first block contains more $1$s than the first block).
  - Phase II runs *"any simple quadratic time algorithm"* (worst-case $O(n^2)$ time, e.g., `Member(L_PN, w)` in `2003.03222v2` Algorithm 1) on the surviving $M(n)$ words.

## Gate 1 Novelty Receipt (`2026-12-21T13:49Z`–`13:52Z`)

- **Local `targets/` check:** `0` matches (`fedou-fici-1202.5154-univg` and `sun-2611.26446-deficit` are unrelated).
- **`tools/novelty_grep.py "1404.2824" "MemberPN" "prefix normal"`:** `0` lines across `0/323` files.
- **`tools/isitsolved_watch.py query "1404.2824" "prefix normal"`:** `0` matching hits (`62c17aae437f` and other report hits are unrelated).
- **`DataCite` (`"MemberPN"` and `"prefix normal"`):** `0` hits on `"MemberPN"`; `23` hits on `"prefix normal"` (3 recent Zenodo records `25035261`, `25116300`, `25029871` inspected directly via DataCite — all unrelated: simultaneous cores, inverse binary window profiles, Wythoff Parikh image).
- **`Zenodo` (`"MemberPN"` and `"prefix normal"`):** `0` hits on both.
- **Full arXiv `.tex` scan of ALL 8 prefix-normal arXiv papers (`1401.6346`, `1611.09017`, `1712.05876`, `1805.12405`, `1903.07957`, `1905.11847`, `2003.03222`, `2508.19619`):** `0` settlements found; `2003.03222v2` (Aug 2020) **explicitly keeps the conjecture OPEN** at L149, L833–835, and L880.
- **`OpenCitations v2`:** `10.1007/978-3-319-07890-8_7` has 4 citers (`2018`, `2020`, `2021`, `2025-11-05`); `10.1016/j.tcs.2016.10.015` has 9+ citers. *(Note for Gate 2: inspect non-arXiv `OCv2` citers `10.1007/978-3-032-09524-4_5`, `10.1007/978-3-030-81508-0_12`, `10.1007/978-981-96-1093-8_40`, `10.1016/j.jcta.2025.106101`, and `S2` when rate limits clear.)*
- **`search_web`:** no proof of `MemberPN` / `MemberPNF` average-case $O(n)$ time found.

## Verdict (2-line summary — `status: screened` per `#1214`, awaiting Gate 2 + blind Pro audit)

**PROVED (`YES`):** Self-contained elementary proof in [PROOF.md](PROOF.md) shows that **even Test (a) alone** satisfies $n M_a(n) / 2^n < 50$ for **every** integer $n \ge 1$ (via $p_r(m) \le 2(1 - 2^{-(r+1)})^m$ and a geometric-series bound on $\sum_{k \in \mathbb{Z}} (n 2^k) e^{-n 2^k} < 6$), so `MemberPN(w)` / `MemberPNF(w)` runs in average-case $O(n)$ time (with or without Test (b), and with or without longest-run ties).
Verified exact zero-float (`AST_BAD: []`, `PASS`) in [verify.py](verify.py): matches Table (a) (`n=10,12,14..24`) and Table (b) (`n=10,12,14`), checks $n M_a(n) < 50 \cdot 2^n$ for all $n=1..200$, and verifies Phase I soundness for all $n \le 14$.
