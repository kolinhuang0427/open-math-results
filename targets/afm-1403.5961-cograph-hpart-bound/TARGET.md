---
source: "arXiv:1403.5961v6 [cs.CC; math.CO] (v1 2014-03-24, v6 2015-01-04, 12.74 yr from v1; Discrete Applied Mathematics 190-191:1-12, 2015, doi:10.1016/j.dam.2015.03.015), Section 5 Further Work (L2044-2047)"
status: reported
reported_utc: 2026-12-29T15:23:00Z
owner: scout-1
updated: 2026-12-29T15:23:00Z
identifiers:
  arxiv: "1403.5961v6"
  doi: "10.1016/j.dam.2015.03.015"
  related_arxiv: "1403.5248"
  problem: "Computable/recursive size bound on minimal forbidden induced cographs F for (H_1, ..., H_k)-partitioning (Section 5, L2044-2047)"
---

# Computable Size Bound on Forbidden Induced Cographs for $(H_1, \dots, H_k)$-Partitioning

## Primary Source & Verbatim Statement

- **Primary Source:** Faisal N. Abu-Khzam, Carl Feghali, and Haiko Müller, *"Partitioning a graph into disjoint cliques and a triangle-free graph"*, `arXiv:1403.5961v6` (`v1` `2014-03-24 14:14:35 UTC`, **12.74 yr old**; `v6` `2015-01-04 18:40:07 UTC`; `Comments: "20 pages"`; published in *Discrete Applied Mathematics* **190–191** (2015), 1–12, `doi:10.1016/j.dam.2015.03.015`).
- **Verbatim Open Problem (`Section 5, Further Work`, L2044–2047):**
  ```latex
  A possible extension of our result on cographs is the following. Given a finite sequence $(H_1, \dots ,H_k)$ of cographs, can we compute the finite set $F$ of
  cographs such that for every cograph $G$, the vertices of G can be partitioned into $V_1, \dots,V_k$ such that $G[V_i]$ is $H_i$-free if and only if
  $G$ is $F$-free? By Damaschke's result \cite{damaschke} we know that such a finite set $F$ of forbidden induced subgraphs exists. It would be enough to prove a recursive bound on the size of the graphs in $F$. For $k=2$, $H_1=K_3$ and $H_2=P_3$ we described the set $F$ in Section \ref{cographsection}.
  ```

## Gate 1 Novelty Receipt (`2026-12-21T14:13Z–14:15Z`)

- **Local uniqueness (`targets/`):** `ls targets/ | grep -iE '1403\.5961|abu-khzam|afm|feghali|cograph|damaschke'` -> `0` overlaps (only unrelated cograph targets `bdes-1704.00379`, `bonsma-1402.1587`, `hellmuth-1509.05069`, `johnson-1985`, `liu-kloks-poon-1206.5082`).
- **`tools/novelty_grep.py`:** `"1403.5961" "Abu-Khzam" "Damaschke"` -> only 1 unrelated Damaschke 2003 distance-query hit.
- **`tools/isitsolved_watch.py`:** `1403.5961` -> `{}`; `cograph` -> only unrelated `IIS-C-2071` (`2609.13361`).
- **DataCite (`api.datacite.org/dois`):** `1403.5961` -> only `10.48550/arxiv.1403.5248` (same authors' earlier NP-hardness preprint *"NP-hardness results for partitioning graphs into disjoint cliques and a triangle-free subgraph"*); `10.1016/j.dam.2015.03.015` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `1403.5961` -> `0`; `"10.1016/j.dam.2015.03.015"` -> `0`; `"Partitioning a graph into disjoint cliques and a triangle-free"` -> `0`.
- **CrossRef:** `10.1016/j.dam.2015.03.015` -> *DAM* **190–191**:1–12 (`2015-08`), `is-referenced-by-count: 4`.
- **OpenCitations v2 (`doi:10.1016/j.dam.2015.03.015`):** `4` citations, ALL inspected:
  1. `10.1016/j.dam.2025.02.026` (`arXiv:2107.03750`, Mishra *DAM 2025*, `(bull, diamond)`-free).
  2. `10.1137/19m1239362` (`arXiv:1808.08772`, Kanj et al. *SIDMA 2020*, citing `AFM15` in passing at `Kernel.tex` L351).
  3. `10.1016/j.dam.2016.10.004` (`arXiv:1512.02207`, Bougeret–Ochem *DAM 2017*, NP-completeness intersections).
  4. `10.1016/j.disc.2017.09.012` (`arXiv:1407.1706`, Perret du Cray–Sau *DM 2018*, FPT MWIS in bull-free graphs; full text not read, Gate 2 residual).
- **Semantic Scholar (`S2=200`, `DOI:10.1016/j.dam.2015.03.015`):** `2` citations: `arXiv:2612.07293` (Dec 2026, *"Graph-based simple games for social imbalance analysis"*, unrelated) and `arXiv:2107.03750` (already checked). (`arXiv:1403.5961` returned `0` citations on S2.)
- **Web searches:** `"Damaschke" "cographs" "H_1" "H_k" "recursive bound"`, `"10.1016/j.dam.2015.03.015" "cographs" "forbidden induced"`, `"Courcelle" "cographs" "minimal forbidden" "computable"`, `"Adler" "Grohe" "Kreutzer"` — no published proof of the explicit bound for `1403.5961` L2044 found. (Note conceptual relation to finite-state bottom-up tree automata on cotrees disclosed explicitly in `PROOF.md` Remark 1, and note Gate 2 residual: check whether *DAM* **190–191** VoR print wording matches `arXiv:1403.5961v6` and whether any general MSO-on-cotrees obstruction-computability paper already covers it as a corollary.)

## Verdict

- **Outcome:** **YES (PROVED — `PROOF.md`, `verify.py`)** — complete self-contained elementary proof giving an explicit 3-exponential computable size bound $|V(M)| \le R^{N - 1}$ ($h = \max_i |V(H_i)|$, $s_i = |\mathrm{Sub}(H_i)| \le 2^{|V(H_i)|} - 1$, $P = \prod_i 2^{s_i}$, $N = 2^P$, $R = hPN$) on every minimal forbidden induced cograph $M \in F(H_1, \dots, H_k)$, plus the exact algorithm to compute $F$ (and handling degenerate $k=0$ and $H_i = K_0$ cases explicitly).
- **Verification:** `.venv/bin/python -B -W error -u targets/afm-1403.5961-cograph-hpart-bound/verify.py` -> `AST_BAD: []`, `TEST 1 (exact sqcup/bowtie composition & complement bijection): PASS`, `TEST 2 (Step 2 depth & Step 3 branching reductions): PASS (|Sigma(K1)|=2, copies=6->7; |Sigma(K2)|=3, copies=9->10)`, `TEST 3 (minimal forbidden sets & exact bound parameters): PASS`, `PASS`. Status set to `screened` for coordinator-dispatched Gate 1/2 pre-check and blind Pro audit (no Pro audit invoked).
