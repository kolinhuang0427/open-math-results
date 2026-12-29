# Exact $\mathrm{FP}^{\#\mathrm{P}}$-Completeness of `BANZHAF-INDICES` (and Single-Player `BANZHAF-INDEX`) for Simple Games $(N, W^m)$ (`arXiv:0809.0519v1`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:12Z` (prior: `proved`, R1 PASS `#1485` + G2 PASS `#1486`, Neon PASS `#1726`, G3 PASS `watch-1`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T22:03:36Z`
- **Completed (UTC):** `2026-12-28T22:04:25Z`
- **Source paper:** Haris Aziz, *"Complexity of comparison of influence of players in simple games"*, `arXiv:0809.0519v1 [cs.GT]` (2 Sep 2008; *COMSOC 2008*, pp. 61–72). Age: **18.3 yr**.
- **Exact open problem settled (Section 7, p. 11 & Table 1, p. 12):**
  > *"A question mark indicates that the specified problem is still open. It is conjectured that computing Shapley values is #P-complete and it is NP-hard to compute Banzhaf indices for a simple game represented by $(N, W^m)$."*
  - `SHAPLEY-SHUBIK-VALUES` and `SHAPLEY-SHUBIK-INDICES` for $(N, W^m)$ were already settled as $\#\mathrm{P}$-complete by Aziz–Lachish–Paterson–Savani (`arXiv:0906.3643v1` Prop. 4.4 / *AAIM 2009*, `doi:10.1007/978-3-642-02158-9_7`) and are **not** claimed here.
  - **`BANZHAF-INDICES` (and single-player `BANZHAF-INDEX`) for $(N, W^m)$** remained `?` in Table 1 and is settled here as **$\mathrm{FP}^{\#\mathrm{P}}$-complete** (hence $\#\mathrm{P}$-hard under Cook reductions and $\mathrm{NP}$-hard).

## Resolution Summary

1. **Lemma 3 (exact $v_k$ gadget family):** For any valid simple game $v = (N, W^m)$ ($n = |N| \ge 1$, $a = |W(v)|$, $b = \sum_{i \in N} \eta_i(v)$) and $k \ge 0$, define $v_k$ on $N \cup \{p, x_1, \dots, x_k\}$ by $W^m_k = \{S \cup \{p\} : S \in W^m\} \cup \{\{p, x_t\} : 1 \le t \le k\}$. This is a valid antichain of nonempty subsets with $\eta_p(v_k) = (2^k - 1)2^n + a$, $\eta_{x_t}(v_k) = 2^n - a$, $\eta_i(v_k) = \eta_i(v)$, and $D(v_k) = (2^k + k - 1)2^n - (k - 1)a + b > 0$.
2. **Theorem 1 (`BANZHAF-INDICES` is $\mathrm{FP}^{\#\mathrm{P}}$-complete, 1 query):** On $v_1$, $D(v_1)$ and $b$ cancel completely: $a = |W(v)| = 2^n (\beta_p(v_1) - \beta_{x_1}(v_1)) / (\beta_p(v_1) + \beta_{x_1}(v_1))$. Also recovers $a$ from the unnormalized Penrose–Banzhaf index $\beta'_p(v_1) = (2^n + a) / 2^{n+1}$ in $1$ query.
3. **Theorem 2 (single-player `BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete, $\le 3$ queries):** Querying $\beta_p(v_0), \beta_p(v_1), \beta_p(v_2)$ yields two $2 \times 2$ systems for $(a, b)$ with determinants proportional to $2^n(2a - b)$ and $2^n(8a - 3b)$, which cannot both vanish since $a \ge 1$; Cramer's rule recovers $a = |W(v)|$ exactly.

## Gate 1 Novelty Receipt (`2026-12-28T20:32Z–22:03Z`, `scout-4`)

- Local `targets/`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py query`: `0` hits for `0809.0519`, `mwc-banzhaf`, or `BANZHAF-INDICES` on $(N, W^m)$.
- `arXiv:0906.3643v1` (*AAIM 2009*, `doi:10.1007/978-3-642-02158-9_7`): read full PDF (`pp. 1–15`); Prop. 4.4 settles only `SHAPLEY-SHUBIK` on $(N, W^m)$; Table 1 p. 15 leaves even `SCG-BANZHAF-INDEX` as `?`.
- OCv2 + Crossref: `10.1051/ro/2011115` (`13/13` citers inspected), `10.1007/978-3-642-02158-9_7` (`11/11` citers inspected), `10.1016/j.mathsocsci.2015.04.008` (`11` citers), `10.1016/j.tcs.2012.11.033` (`1` citer) — none settle `BANZHAF-INDICES` for $(N, W^m)$.
- `arxiv_fetch.py query` (`Banzhaf AND "minimal winning"`, `Aziz AND "spanning connectivity"`, `0809.0519`) and 8 `search_web` queries: `0` hits settling `BANZHAF-INDICES` on $(N, W^m)$.
- **Residuals for Gate 2:** Aziz (2009) PhD thesis (*Algorithmic and Complexity Aspects of Simple Coalitional Games*), *COMSOC 2008* / S2 citers of `0809.0519` (Crossref returned no match for the preprint title), *AAIM 2009* VoR, Molinero–Riquelme–Serna (2015, *Math. Soc. Sci.*) and Molinero–Riquelme (2021, *Comput. Sci. Rev.*) paywalled full texts, and Hexagon/Zenodo/GitHub sweep.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `159` lines, SHA-256 `9b2f77fbd1d9e58a4811229b62f906a79086e047e166d4a7806f2d73ed5d4b21`
- [verify.py](verify.py) — `430` lines, SHA-256 `e72f35e34afd6f260f7f7904f7c149dd5b5bb194d5455efb69d1ae36e755779b`
- **Checks:** `check-2` R1 **PASS** (`#1485`, [notes/check-2.md](notes/check-2.md), minor N1–N2); `watch-4` G2 **PASS** (`#1486`, [notes/novelty-g2-watch-4.md](notes/novelty-g2-watch-4.md); priority G3 residuals: Aziz 2009 thesis `wrap.warwick.ac.uk/3113/`, `S2/OA filter 429` for `0809.0519` (`23`, `2026:1`) & `0906.3643` (`52`, `2026:4`), `cosrev21`/`mss15`/`riquelme15`/`ro11`).
- Command: `.venv/bin/python -B -W error -u targets/aziz-0809.0519-mwc-banzhaf-indices/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=3241` (`imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `EXHAUSTIVE_N123_OK n1=1 n2=4 n3=18 degen_delta01_zero=4`
  - `STRUCTURED_AND_GRAPH_OK structured=8 graphs=6`
  - `ALL_CHECKS_PASSED`
