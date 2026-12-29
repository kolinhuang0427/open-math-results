# Exact $\mathrm{FP}^{\#\mathrm{P}}$-Completeness of `SCG-BANZHAF-INDEX` on Simple, Bipartite, Planar Graphs (`arXiv:0906.3643v1`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:12Z` (prior: `proved`, R1 PASS `#1488` + G2 PASS `#1489`, Neon PASS `#1711`, G3 PASS `watch-2`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T22:06:21Z`
- **Completed (UTC):** `2026-12-28T22:07:54Z`
- **Source paper:** Haris Aziz, Oded Lachish, Mike Paterson, and Rahul Savani, *"Spanning connectivity games"*, `arXiv:0906.3643v1 [cs.GT, cs.CC]` (19 Jun 2009; *AAIM 2009*, LNCS 5564, `doi:10.1007/978-3-642-02158-9_7`, *"Power Indices in Spanning Connectivity Games"*). Age: **17.5 yr**.
- **Exact open problem settled (Section 4 p. 4, Table 1 p. 15):**
  Table 1 leaves `SCG-BANZHAF-INDEX | Simple graph | ?` (contrasting with `SCG-BANZHAF-VALUE` being `#P`-complete for simple, bipartite, planar graphs, remarking p. 4 that the unknown Banzhaf denominator means index and value need not share the same complexity).
- **Result:** **`SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete** under polynomial-time Turing (Cook) reductions (hence $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard), even restricted to **simple, bipartite, planar connected graphs** (and likewise for general simple graphs and multigraphs).

## Resolution Summary

1. **Lemma 1 ($\mathrm{FP}^{\#\mathrm{P}}$ membership):** For any connected multigraph $G$ ($n \ge 2$), each $\eta_e(G)$ and $D(G) = \sum_{e \in \mathcal{E}(G)} \eta_e(G) \ge 1$ lie in $\#\mathrm{P}$ (via $O(n+M)$ BFS connectivity checks), with polynomial bit-lengths, so `SCG-BANZHAF-INDEX` $\in \mathrm{FP}^{\#\mathrm{P}}$.
2. **Lemma 2 (Pendant-bridge swing identity):** Attaching a pendant bridge $e = \{v_0, u\}$ to a connected simple graph $G$ preserves simplicity, connectivity, bipartiteness, and planarity, and yields $\eta_e(H) = |W(G)|$ and $\eta_f(H) = |W(G)| - 2|W(G \setminus f)|$ for every non-bridge edge $f \in E(G)$. Hence the unknown normalization denominator $D(H)$ cancels identically: $|W(G)| = |W(G \setminus f)| \cdot \frac{2\beta_e(H)}{\beta_e(H) - \beta_f(H)}$ (with $\beta_e(H) - \beta_f(H) > 0$).
3. **Theorem 1 (Telescoping spanning-tree self-reduction):** Fix a spanning tree $T$ of $G$, delete the $r = m - n + 1$ non-tree edges one by one (every intermediate $G_i \supseteq T$ remains connected, simple, bipartite, and planar), start from $|W(T)| = 1$, and apply Lemma 2 backward using $r$ oracle queries to recover $|W(G)| = \text{\#CSS}(G)$ in exact polynomial time (since $|W(G_i)| \le 2^m$ at every step). Since `#CSS` is $\#\mathrm{P}$-complete on simple, bipartite, planar graphs (`0906.3643v1` Prop. 4.2, citing Bailey 1997 `[10]` p. 305), `SCG-BANZHAF-INDEX` is $\mathrm{FP}^{\#\mathrm{P}}$-complete.

## Gate 1 Novelty Receipt (`2026-12-28T22:05Z–22:06Z`, `scout-4`)

- Local `targets/`, `tools/novelty_grep.py` (`0906.3643`, `SCG-BANZHAF`, `spanning connectivity`), `tools/isitsolved_watch.py query`: `0` relevant hits.
- Crossref + OCv2 on `10.1007/978-3-642-02158-9_7` (*AAIM 2009*): `11/11` citers inspected by title/DOI (`Wiretapping a Hidden Network` 2009, `Amer–Giménez–Magaña` 2011, `Ando` 2012, `Uno` 2012, `Bachrach–Zuckerman–Wooldridge–Rosenschein` 2012, `Bachrach–Shah` 2013, `Dall'Aglio–Fragnelli–Moretti` 2019, `Thakur–Breslin` 2020, `Ma et al.` 2020, `Skibski et al.` 2022, `van der Zanden–Bodlaender–Hamers` 2023) — none settle `SCG-BANZHAF-INDEX` on simple graphs.
- `arxiv_fetch.py query` (`"spanning connectivity" AND (Banzhaf OR 0906.3643)`): `1` hit (only `0906.3643v1` itself).
- `search_web` (`8` queries on `SCG-BANZHAF-INDEX`, `normalized Banzhaf` + `spanning connectivity` / `reliability`, `Bachrach–Shah 2013`, `van der Zanden 2023`): `0` hits settling `SCG-BANZHAF-INDEX`.
- **Residuals for Gate 2:** Paywalled full texts of `AAIM 2009` VoR, Aziz (2009) PhD thesis, `Bachrach–Shah` (SAGT 2013), `Bachrach et al.` (2012), `van der Zanden et al.` (2023), `S2` citers of `0906.3643v1`, and Hexagon/Zenodo/GitHub sweep.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `121` lines, SHA-256 `796e29416c707645b8d83c07802497a0f99e1042a9d69ed366925c2a39c8d480`
- [verify.py](verify.py) — `513` lines, SHA-256 `fce183e8cf9285ce9e0b7efd9bffffef2e9e187e49864aec3ae1445c176d31c4`
- Command: `.venv/bin/python -B -W error -u targets/aziz-0906.3643-scg-banzhaf-index/verify.py` (exit `0`)
- **Output:**
  - `AST_AUDIT_OK nodes=3606` (`imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `EXHAUSTIVE_N234_OK n2=1 n3=4 n4=38 steps=31`
  - `STRUCTURED_OK count=14 steps=25`
  - `ALL_CHECKS_PASSED`
- **Checks:** R1 PASS (`check-3`, `#1488`, [notes/check-3.md](notes/check-3.md); non-blocking nits `N1` Prop. `4.1` vs `4.2` in v1, `N2` single-edge oracle `2r` queries, `N3` unused param left untouched to preserve verified SHA-256). Gate 2 PASS (`watch-1`, `#1489`, [notes/novelty-g2-watch-1.md](notes/novelty-g2-watch-1.md); `watch-1` excluded from G3; G3 residuals: Aziz 2009 thesis `wrap.warwick.ac.uk`, `10.21203/rs.3.rs-12233130/v1`, `AAIM09` VoR, `MolineroRS15/24`, `BachrachS13`, `DallAglioFM19`, PDF-only arXiv, `DC` timeouts, `OCv2 404`).
