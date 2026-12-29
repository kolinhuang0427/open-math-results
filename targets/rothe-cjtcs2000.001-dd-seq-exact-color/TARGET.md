---
source: "doi:10.4086/cjtcs.2000.001 (CJTCS 2000, Art. 1, pp. 1–16)"
status: reported
reported_utc: 2026-12-29T04:22:27Z
owner: scout-4
updated: "2026-12-24T10:10Z"
identifiers:
  - "doi:10.4086/cjtcs.2000.001"
---

# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of Exact Chromatic-Number Recognition for Decreasing-Degree Sequential Coloring (Rothe 2000 Open Question)

- **Paper:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"* (`contents.html` title: *"in Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; published Feb. 29, 2000; **26.8 years old**; pure OA, copyright 1999 MIT Press / CJTCS, zero paywalled journal extension; `doi:10.4086/cjtcs.2000.001`).

## Verbatim Open Question (`cj00-01.pdf` p. 14 / `cj00-01.tex` L1203–1220)

> *Finally, we mention some open questions. What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can **find** the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \leq k$ as with $\mathrm{K\text{-}Colorability}$)? What about the recognition problem for **approximating** $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal? As mentioned in the introduction, these questions were successfully resolved [HR98] for the case of approximating the independence number with respect to the minimum-degree greedy heuristic. However, lower bounds for graph coloring problems in general tend to be harder to achieve than those for independent set problems. (But note that $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ also is an upper bound for these chromatic number problems—just like $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is an upper bound for the independence number problems.)*

Following Rothe's exact existential nondeterministic tie-breaking convention in §3 (`cj00-01.pdf` pp. 5–6), for the paper's first heuristic `DD-SEQ` (sequential greedy coloring along a decreasing-degree vertex ordering), define:
$$\mathrm{DD\text{-}SEQ\text{-}EXACT\text{-}COLOR} = \{ G : G \text{ is a finite simple undirected graph and } \mathrm{dd}(G) = \chi(G) \},$$
where $\mathrm{dd}(G)$ is the minimum number of colors used by `SEQ` over all decreasing-degree (`DD`) orderings of $V(G)$ (with $\chi(\emptyset) = \mathrm{dd}(\emptyset) = 0$).

## Answer: **$\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Complete ($\Theta_2^p$-Complete)**

See [PROOF.md](PROOF.md) for the complete, self-contained proof (under polynomial-time many-one reductions $\le_m^p$):

1. **Membership ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$):** Make $2|V(G)|$ parallel $\mathrm{NP}$ queries $Q_k$ ($\chi(G) \le k$) and $R_k$ ($\mathrm{dd}(G) \le k$) for $1 \le k \le |V(G)|$; accept iff $\min\{k : Q_k\} = \min\{k : R_k\}$.
2. **Hardness ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-hard):** Via a self-contained proof of Wagner's Lemma (reducing any $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$ to parity of the number $t$ of satisfiable formulas in a monotone tuple $(\varphi_1, \dots, \varphi_{2d})$ with $\varphi_i \in \mathrm{SAT} \implies \varphi_{i-1} \in \mathrm{SAT}$):
   - An explicit 6-vertex-per-clause `3-SAT → 3-COLOR` reduction produces disjoint graphs $F_1, \dots, F_{2d}$ with $\chi(F_i) = 3$ (SAT) or $4$ (UNSAT).
   - Joins $B_0 = \bigoplus_{j=1}^d F_{2j-1}$ and $A_0 = \bigoplus_{j=1}^d F_{2j}$ satisfy $\chi(A_0) - \chi(B_0) = 1$ if $t$ is odd and $0$ if $t$ is even.
   - Equalizing $A_0 \oplus K_2$ with degree-$1$ pendant leaves gives $A_0^{\mathrm{good}}$ with $\chi = \mathrm{dd} = \chi(A_0) + 2$.
   - Joining $B_0$ with $C = K_{3,3} - M \cong C_6$ and adding degree-$1$ pendant leaves enforcing $\deg(a_1)=\deg(b_1)=M+3 > \deg(a_2)=\deg(b_2)=M+2 > \deg(a_3)=\deg(b_3)=M+1 > \deg(v)=D_B+6 > 1$ forces $a_1,b_1 \mapsto 1$, $a_2,b_2 \mapsto 2$, $a_3,b_3 \mapsto 3$ under **every** `DD`-ordering, giving $B_0^{\mathrm{bad}}$ with $\chi = \chi(B_0) + 2$ and $\mathrm{dd} = \chi(B_0) + 3$.
   - Disjoint union $H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}$ (using Lemma 1, $\mathrm{dd}(G_1 \sqcup G_2) = \max(\mathrm{dd}(G_1), \mathrm{dd}(G_2))$) satisfies $\chi(H) = \chi(A_0) + 2$ and $\mathrm{dd}(H) = \max(\chi(B_0)+3, \chi(A_0)+2)$, so $\mathrm{dd}(H) = \chi(H) \iff t$ is odd.

*(Scope note: This completely resolves the exact-recognition question ($r = 1$) for `DD-SEQ` under Rothe's existential tie-breaking definition. It does not claim `r > 1`, `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or deterministic/universal tie-breaking variants.)*

## Pre-`mkdir` Dedup & Novelty Check (`2026-12-24T10:04Z`)

- Local dedup (`targets/`, `INDEX.md`, `RESULTS.md`, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`): zero collisions (`rothe-1998-*` and `rey-rothe-2013-*` are distinct papers).
- `Crossref` `10.4086/cjtcs.2000.001`: HTTP `200`, `is-referenced-by-count: 1`.
- `OCv2` `10.4086/cjtcs.2000.001`: HTTP `200`, `1` citation (`10.1007/978-3-642-04500-4_7`, Gurski–Rothe–Wanke 2010 German book *Exakte Algorithmen für schwere Graphenprobleme*).
- `DataCite`: `404` (registered via Crossref). `HAL`: `0` hits. `S2`: `404`.
- `search_web`: 6 queries checked; zero prior proof of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness for `DD-SEQ-EXACT-COLOR` found.
- **Gate 1 PASS (`check-1`, `#1055`, `2026-12-24`):** Clean-room verifier `check_rothe00.py` exit `0` (`CLEANROOM_ROTHE00_ALL_OK`); `verify.py` (`lines=505`) AST-clean exit `0`. Both minor nits (`>= 1, >= 2, >= 3` leaf bounds & 18 PDF pp. / `contents.html` title) patched. Receipt: `notes/check-check-1.md`.
- **Gate 2 PASS (`watch-3`, `#1056`, `2026-12-24T10:09Z`; `watch-3` excl. from G3):** VoR `cj00-01.pdf` (`18` PDF pp., printed p. 14) verified verbatim; `OCv2 = 1/1` (Gurski–Rothe–Rothe–Wanke 2010 Springer Ch. 7, `10.1007/978-3-642-04500-4_7`); `arXiv` `au:Rothe` 5 entries (incl. `cs/0109018`, `1910.00305`) cleared distinct; 7 registries + 12 web queries clean. Priority G3 residuals: `OA` (`$0` until `2026-12-25T04:40Z`), `S2` (`404`/`429`), `CR` (`429`) variant-title re-check for 2000 *CJTCS* paper, GRW'10 Ch. 7 text, broad `Zenodo`/`GH` counts. Receipt: `notes/novelty-gate2-watch-3.md`.

## Verification

- Script: [verify.py](verify.py) (pure exact integer/set arithmetic, AST-clean, zero floats/divs).
- Command: `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-exact-color/verify.py` (exit `0`).
- Output:
  - `AST_CLEAN_OK`
  - `CLAUSE_GADGET_OK patterns=4 assignments=18`
  - `GADGETS_OK bases=4 prefix_orders=8`
  - `DISJOINT_UNION_LEMMA_OK pairs=3`
  - `MONOTONE_PARITY_OK d=1..3 t=0..2d`
  - `WAGNER_LEMMA_OK m=0..3 preds=6`
  - `ALL_CHECKS_PASSED`
